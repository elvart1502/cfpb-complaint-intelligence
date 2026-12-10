import sys, pandas as pd
parts=[pd.read_csv(p,dtype=str) for p in sys.argv[2:]]
df=pd.concat(parts,ignore_index=True)
N='Consumer complaint narrative'
print('vehicle-loan rows',len(df),'unique IDs',df['Complaint ID'].nunique())
df=df.drop_duplicates('Complaint ID')
n=df[df[N].fillna('').str.strip().ne('')].copy()
n['date']=pd.to_datetime(n['Date received'],errors='coerce',format='mixed')
print('with narrative',len(n),'date',n['date'].min(),n['date'].max(),'bad dates',n['date'].isna().sum())
print(n['date'].dt.to_period('M').value_counts().sort_index().to_string())
n['words']=n[N].str.split().str.len()
print(n['words'].describe().round(0).to_string())
print('exact duplicate narratives',n[N].duplicated().sum(),'| under 20 words',(n['words']<20).sum(),'| over 1000 words',(n['words']>1000).sum())
for c in ['Sub-product','Issue']:
    print('\n==',c); print(n[c].value_counts(dropna=False).to_string())
print('\n== Sub-issue'); print(n['Sub-issue'].value_counts(dropna=False).to_string())
print('\ncompanies',n['Company'].nunique()); print(n['Company'].value_counts().head(8).to_string())
print(n['Date received'].head(3).tolist())
n.drop(columns=['words']).to_csv(sys.argv[1],index=False)
