"""Second split, made 2026-11-20 after the locked test was scored.
From the unused pool (not practice, not test, not theme-discovery), reserve:
- fresh_eval: 100 complaints for checking the clarified rules later (never used for training)
- train_pool: everything else, in a fixed random order; Claude labels from the top down
"""
import pandas as pd
df=pd.read_csv('../data/auto_narratives_split.csv',dtype=str)
pool=df[df.split=='pool'].sample(frac=1,random_state=20261120).reset_index(drop=True)
pool['split2']='train_pool'; pool.loc[:99,'split2']='fresh_eval'
pool['train_order']=pd.NA; tp=pool.split2=='train_pool'; pool.loc[tp,'train_order']=range(1,tp.sum()+1)
pool[['Complaint ID','split2','train_order']].to_csv('../data/split2.csv',index=False)
print(pool.split2.value_counts().to_string())
N='Consumer complaint narrative'
t=pool[tp].reset_index(drop=True)
def chunk(k,size=100):
    with open(f'../data/train_batch{k:02d}.txt','w') as f:
        for i,r in t.iloc[(k-1)*size:k*size].iterrows():
            w=str(r[N]).split()
            x=' '.join(w) if len(w)<=210 else ' '.join(w[:150])+' [...] '+' '.join(w[-60:])
            f.write(f"[{i+1}]\n{x}\n\n")
for k in range(1,16): chunk(k)
