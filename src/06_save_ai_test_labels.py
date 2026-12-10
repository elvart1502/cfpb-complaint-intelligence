import sys, pandas as pd
# usage: save_test.py "n:theme[u] ..."  (n = position 1..300 in page order; trailing u = unsure)
df=pd.read_csv('../data/auto_narratives_split.csv',dtype=str)
t=df[df.split=='human_test_locked'].reset_index(drop=True)
path='../data/test_labels_claude.csv'
try: cur=pd.read_csv(path,dtype=str)
except FileNotFoundError: cur=pd.DataFrame(columns=['pos','complaint_id','theme','claude_unsure'])
rows=[]
for tok in sys.argv[1].split():
    n,v=tok.split(':'); u=v.endswith('u'); v=v.rstrip('u'); assert 1<=int(v)<=13
    rows.append({'pos':n,'complaint_id':t.loc[int(n)-1,'Complaint ID'],'theme':v,'claude_unsure':'1' if u else '0'})
new=pd.DataFrame(rows); assert not new.pos.duplicated().any()
cur=pd.concat([cur[~cur.pos.isin(new.pos)],new]); cur['p']=cur.pos.astype(int); cur=cur.sort_values('p').drop(columns='p')
cur.to_csv(path,index=False); print('saved',len(new),'total',len(cur),'positions',cur.pos.astype(int).min(),'-',cur.pos.astype(int).max())
