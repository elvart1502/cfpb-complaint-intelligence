"""Compare two sets of theme labels on the same complaints.
Usage: compare.py human.csv other.csv [merge_map_json]
Each CSV: complaint_id, theme. Prints agreement, Cohen's kappa, per-theme table, top confusions."""
import sys, json, pandas as pd
from sklearn.metrics import cohen_kappa_score, confusion_matrix
h=pd.read_csv(sys.argv[1],dtype=str); o=pd.read_csv(sys.argv[2],dtype=str)
h.columns=['complaint_id','human']+list(h.columns[2:]); o.columns=['complaint_id','other']+list(o.columns[2:])
m=h.merge(o[['complaint_id','other']],on='complaint_id')
if len(sys.argv)>3:
    mp=json.loads(sys.argv[3]); m['human']=m['human'].map(lambda x:mp.get(x,x)); m['other']=m['other'].map(lambda x:mp.get(x,x))
n=len(m); agree=(m.human==m.other).mean()
print(f'complaints compared: {n}'); print(f'agreement: {agree:.1%}'); print(f"Cohen's kappa: {cohen_kappa_score(m.human,m.other):.2f}")
rows=[]
for t in sorted(set(m.human)|set(m.other),key=lambda x:int(x)):
    hn=(m.human==t).sum(); on=(m.other==t).sum(); both=((m.human==t)&(m.other==t)).sum()
    rows.append({'theme':t,'human_n':hn,'other_n':on,'both':both,'recall':both/hn if hn else None,'precision':both/on if on else None})
print(pd.DataFrame(rows).round(2).to_string(index=False))
d=m[m.human!=m.other].groupby(['human','other']).size().sort_values(ascending=False).head(10)
print('\ntop disagreements (human, other):'); print(d.to_string() if len(d) else 'none')
