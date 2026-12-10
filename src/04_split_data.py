"""Fix the data splits once, with a seed, before anyone reads the complaints.
- label pool: 400 random complaints for human hand-labeling (100 practice + 300 locked test)
- theme-discovery sample: 150 complaints from the REST, used to draft the themes
"""
import sys, pandas as pd
N='Consumer complaint narrative'
df=pd.read_csv(sys.argv[1],dtype=str).drop_duplicates(N)
df=df.sample(frac=1,random_state=42).reset_index(drop=True)
df['split']='pool'
df.loc[:99,'split']='human_practice'; df.loc[100:399,'split']='human_test_locked'
rest=df[df.split=='pool']
disc=rest.groupby('Issue',group_keys=False).apply(lambda g:g.sample(min(len(g),max(3,round(150*len(g)/len(rest)))),random_state=7))
df.loc[disc.index,'split']='theme_discovery'
df.to_csv(sys.argv[2],index=False)
print(df.split.value_counts().to_string())
d=df[df.split=='theme_discovery']
with open(sys.argv[3],'w') as f:
    for _,r in d.iterrows():
        t=' '.join(str(r[N]).split()[:130])
        f.write(f"[{r['Complaint ID']}] {r['Issue']} / {r['Sub-issue']}\n{t}\n\n")
