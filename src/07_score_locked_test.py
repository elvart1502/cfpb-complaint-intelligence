import pandas as pd, numpy as np
from sklearn.metrics import cohen_kappa_score
h=pd.read_csv('../data/human_test.txt',sep=' ',header=None,names=['complaint_id','human','seconds'],dtype={'complaint_id':str})
h['h_unsure']=h.complaint_id.isin(['16011681','16140817','18490301','19555674']).astype(int)
c=pd.read_csv('../data/test_labels_claude.csv',dtype={'complaint_id':str})
m=c.merge(h,on='complaint_id',how='outer',indicator=True); print(m._merge.value_counts().to_string())
m=m[m._merge=='both'].copy(); m['agree']=(m.human==m.theme)
n=len(m); a=m.agree.mean(); k=cohen_kappa_score(m.human,m.theme)
# Wilson 95% CI
z=1.96; ctr=(a+z*z/(2*n))/(1+z*z/n); hw=z*np.sqrt(a*(1-a)/n+z*z/(4*n*n))/(1+z*z/n)
rng=np.random.default_rng(0); ks=[]
for _ in range(2000):
    s=m.sample(n,replace=True,random_state=int(rng.integers(1e9))); ks.append(cohen_kappa_score(s.human,s.theme))
print(f'n={n} agree={m.agree.sum()} ({a:.1%}) 95%CI {ctr-hw:.1%}-{ctr+hw:.1%}  kappa={k:.2f} CI {np.percentile(ks,2.5):.2f}-{np.percentile(ks,97.5):.2f}')
print('agree when Claude sure',round(m[m.claude_unsure==0].agree.mean(),3),'n',(m.claude_unsure==0).sum(),'| when Claude unsure',round(m[m.claude_unsure==1].agree.mean(),3),'n',(m.claude_unsure==1).sum())
print('human unsure',m.h_unsure.sum())
s=m.seconds; print(f'time: total {s.sum()/60:.0f} min, mean {s.mean():.0f}s, median {s.median():.0f}s, trimmed mean (cap 300s) {s.clip(upper=300).mean():.0f}s')
names={1:'Payment posting',2:'Credit report',3:'Repossession conduct',4:'Balance after repo',5:'Title/payoff paperwork',6:'Hardship denied',7:'Interest/fees/cost',8:'Getting the loan',9:'Not mine',10:'Collection treatment',11:'Vehicle defect',12:'Prove-the-debt',13:'Other/unclear'}
rows=[]
for t in range(1,14):
    hn=(m.human==t).sum(); cn=(m.theme==t).sum(); b=((m.human==t)&(m.theme==t)).sum()
    rows.append([t,names[t],hn,cn,b,round(b/hn,2) if hn else None,round(b/cn,2) if cn else None])
print(pd.DataFrame(rows,columns=['#','theme','human_n','claude_n','both','recall_vs_human','precision']).to_string(index=False))
print(m[~m.agree].groupby(['human','theme']).size().sort_values(ascending=False).head(12).to_string())
# CFPB issue baseline: does the consumer-picked Issue map to the human theme?
df=pd.read_csv('../data/auto_narratives_split.csv',dtype=str).set_index('Complaint ID')
m['issue']=m.complaint_id.map(df['Issue']); m['subissue']=m.complaint_id.map(df['Sub-issue'])
print(pd.crosstab(m.issue,m.human).to_string())
m.to_csv('../data/test_compare.csv',index=False)
