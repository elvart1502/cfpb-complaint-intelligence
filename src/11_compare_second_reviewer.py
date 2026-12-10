"""Usage: compare_reviewer2.py reviewer2.csv   (columns: complaint_id, theme; from the page's Copy button or the database)
Compares, on the same 50 complaints: classmate vs Elvina, and AI vs Elvina."""
import sys, numpy as np, pandas as pd
from sklearn.metrics import cohen_kappa_score
ids=pd.read_csv('../data/reviewer2_ids.csv',dtype=str).complaint_id
h=pd.read_csv('../data/human_test.txt',sep=' ',header=None,names=['complaint_id','elvina','s'],dtype={'complaint_id':str})
a=pd.read_csv('../data/test_labels_claude.csv',dtype={'complaint_id':str})[['complaint_id','theme']].rename(columns={'theme':'ai'})
r=pd.read_csv(sys.argv[1],dtype={'complaint_id':str}); r=r.rename(columns={r.columns[0]:'complaint_id'})
r=r[['complaint_id','theme']].rename(columns={'theme':'reviewer2'})
m=pd.DataFrame({'complaint_id':ids}).merge(h,on='complaint_id').merge(a,on='complaint_id').merge(r,on='complaint_id',how='left')
print('labeled by reviewer 2:',m.reviewer2.notna().sum(),'of',len(m)); m=m.dropna(subset=['reviewer2']); m['reviewer2']=m.reviewer2.astype(int)
rng=np.random.default_rng(0)
for col in ['reviewer2','ai']:
    ag=(m[col]==m.elvina); diffs=[]
    print(f"{col} vs Elvina: {ag.sum()}/{len(m)} = {ag.mean():.1%}, kappa {cohen_kappa_score(m.elvina,m[col]):.2f}")
idx=np.arange(len(m)); d=[]
for _ in range(5000):
    s=m.iloc[rng.choice(idx,len(m))]; d.append((s.reviewer2==s.elvina).mean()-(s.ai==s.elvina).mean())
print(f"difference (reviewer2 minus AI): {(m.reviewer2==m.elvina).mean()-(m.ai==m.elvina).mean():+.1%}, 95% CI {np.percentile(d,2.5):+.1%} to {np.percentile(d,97.5):+.1%}")
print('reviewer2 vs AI:',f"{(m.reviewer2==m.ai).mean():.1%}")
m.to_csv('../data/reviewer2_compare.csv',index=False)
