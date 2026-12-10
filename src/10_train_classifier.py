"""Train a small, free, open-source text classifier (TF-IDF + logistic regression) and test it on the locked test set.
Training labels (360, none from the test set):
  - 100 practice complaints: Elvina's labels (her final rulings for the first 20)
  - 160 theme-discovery complaints: Claude's labels
  - 100 training-pool complaints: Claude's labels
Test: the 150 locked test complaints, scored against Elvina's labels.
Dealer-defect rule applied: Option A (vehicle condition wins -> theme 11), the written definition.
"""
import json, numpy as np, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import accuracy_score, cohen_kappa_score
D='../data/'
df=pd.read_csv(D+'auto_narratives_split.csv',dtype=str)
txt=df.set_index('Complaint ID')['Consumer complaint narrative']
hp=pd.read_csv(D+'human_practice_all.txt',sep=' ',header=None,names=['id','y','s'],dtype={'id':str})
r1=pd.read_csv(D+'practice_round1_review.csv',dtype={'complaint_id':str}).set_index('complaint_id')['final']
hp['y']=[int(r1.get(i,y)) for i,y in zip(hp.id,hp.y)]
disc=pd.read_csv(D+'discovery_labels_claude.csv',dtype={'complaint_id':str}).rename(columns={'complaint_id':'id','claude_theme_v2':'y'})[['id','y']]
tr=pd.read_csv(D+'train_labels_claude.csv',dtype={'complaint_id':str}).rename(columns={'complaint_id':'id','theme':'y'})[['id','y']]
train=pd.concat([hp[['id','y']].assign(src='practice_human'),disc.assign(src='discovery_claude'),tr.assign(src='train_claude')]).drop_duplicates('id')
test=pd.read_csv(D+'test_compare.csv',dtype={'complaint_id':str})
assert not set(train.id)&set(test.complaint_id)
Xtr=txt.loc[train.id].fillna('').values; ytr=train.y.astype(int).values
Xte=txt.loc[test.complaint_id].fillna('').values
def make(C): return (TfidfVectorizer(ngram_range=(1,2),min_df=2,sublinear_tf=True,stop_words='english',token_pattern=r'(?u)\b[a-zA-Z][a-zA-Z]+\b'),LogisticRegression(C=C,max_iter=3000,class_weight='balanced'))
cv=StratifiedKFold(5,shuffle=True,random_state=0); best=None
for C in [1,3,10,30]:
    v,m=make(C); from sklearn.pipeline import make_pipeline
    p=cross_val_predict(make_pipeline(v,m),Xtr,ytr,cv=cv); a=accuracy_score(ytr,p); print(f'C={C} cross-val accuracy {a:.3f}')
    if best is None or a>best[1]: best=(C,a)
C=best[0]; v,m=make(C); Vtr=v.fit_transform(Xtr); m.fit(Vtr,ytr)
P=m.predict_proba(v.transform(Xte)); pred=m.classes_[P.argmax(1)]; conf=P.max(1)
h=test.human.values; ai=test.theme.values
n=len(h); acc=(pred==h).mean()
print(f'\nTRAINED ON {len(train)} | chosen C={C}')
print(f'classifier vs Elvina: {(pred==h).sum()}/{n} = {acc:.1%}, kappa {cohen_kappa_score(h,pred):.2f}')
print(f'classifier vs Claude labels: {(pred==ai).mean():.1%}')
print(f'Claude vs Elvina: {(ai==h).mean():.1%}')
q=np.median(conf); hi=conf>=q
print(f'classifier, most confident half: {(pred[hi]==h[hi]).mean():.1%} (n={hi.sum()}); least confident half: {(pred[~hi]==h[~hi]).mean():.1%}')
rng=np.random.default_rng(0); bs=[(lambda i:(pred[i]==h[i]).mean())(rng.integers(0,n,n)) for _ in range(4000)]
print(f'classifier 95% CI {np.percentile(bs,2.5):.1%}-{np.percentile(bs,97.5):.1%}')
# majority baseline
maj=pd.Series(ytr).mode()[0]; print(f'always-most-common-theme baseline: {(h==maj).mean():.1%}')
test.assign(clf=pred,clf_conf=conf.round(3)).to_csv(D+'test_with_classifier.csv',index=False)
# score every narrative
allp=m.predict_proba(v.transform(txt.fillna('').values))
out=pd.DataFrame({'complaint_id':txt.index,'pred':m.classes_[allp.argmax(1)],'conf':allp.max(1).round(3)})
out.to_csv(D+'all_predictions.csv',index=False)
# export compact model for the browser demo: top 4000 features by total |coef|
w=np.abs(m.coef_).sum(0); keep=np.argsort(-w)[:4000]
vocab=v.get_feature_names_out()[keep]; idf=v.idf_[keep]
json.dump({'classes':m.classes_.tolist(),'vocab':vocab.tolist(),'idf':idf.round(4).tolist(),'coef':m.coef_[:,keep].round(4).tolist(),'intercept':m.intercept_.round(4).tolist()},open(D+'model_small.json','w'))
# check small model agrees with full model on test
import re
stop=set(v.get_stop_words()); vi={t:i for i,t in enumerate(vocab)}
def small_pred(s):
    toks=[t for t in re.findall(r'\b[a-zA-Z][a-zA-Z]+\b',s.lower()) if t not in stop]
    feats=toks+[a+' '+b for a,b in zip(toks,toks[1:])]
    x=np.zeros(len(vocab))
    for f in feats:
        if f in vi: x[vi[f]]+=1
    nz=x>0; x[nz]=(1+np.log(x[nz]))*idf[nz]; nrm=np.linalg.norm(x); x=x/nrm if nrm else x
    return m.classes_[np.argmax(m.coef_[:,keep]@x+m.intercept_)]
sp=np.array([small_pred(s) for s in Xte]); print(f'small browser model matches full model on test: {(sp==pred).mean():.1%}; small model vs Elvina {(sp==h).mean():.1%}')
