import sys, pandas as pd
# usage: save_train.py "n:theme[u][d] ..."  n = train_order; u = unsure; d = dealer-defect case (vehicle faulty/misdescribed at sale)
s2=pd.read_csv('../data/split2.csv',dtype=str); tp=s2[s2.split2=='train_pool'].set_index('train_order')
path='../data/train_labels_claude.csv'
try: cur=pd.read_csv(path,dtype=str)
except FileNotFoundError: cur=pd.DataFrame(columns=['train_order','complaint_id','theme','unsure','dealer_defect'])
rows=[]
for tok in sys.argv[1].split():
    n,v=tok.split(':'); u='u' in v; d='d' in v; t=v.rstrip('ud'); assert 1<=int(t)<=13, tok
    rows.append({'train_order':n,'complaint_id':tp.loc[n,'Complaint ID'],'theme':t,'unsure':int(u),'dealer_defect':int(d)})
new=pd.DataFrame(rows,dtype=str); assert not new.train_order.duplicated().any()
cur=pd.concat([cur[~cur.train_order.isin(new.train_order)],new]); cur['k']=cur.train_order.astype(int); cur=cur.sort_values('k').drop(columns='k')
cur.to_csv(path,index=False); print('saved',len(new),'total',len(cur))
