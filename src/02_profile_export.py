import sys, pandas as pd
df = pd.read_csv(sys.argv[1], dtype=str)
print("rows", len(df)); print("cols", list(df.columns))
nc = [c for c in df.columns if 'narrative' in c.lower()][0]
has = df[nc].fillna('').str.strip().ne('')
print("with narrative", has.sum(), f"{has.mean():.1%}")
dc = [c for c in df.columns if 'date received' in c.lower()][0]
d = pd.to_datetime(df[dc], errors='coerce')
print("dates", d.min(), d.max(), "bad", d.isna().sum())
n = df[has].copy(); n['_d']=d[has]
print("narr dates", n['_d'].min(), n['_d'].max())
print(n['_d'].dt.to_period('M').value_counts().sort_index().to_string())
for c in ['Product','Sub-product','Issue']:
    print('\n==',c); print(n[c].value_counts(dropna=False).to_string())
print('\n== Sub-issue (top 40)'); print(n['Sub-issue'].value_counts(dropna=False).head(40).to_string())
print('\nunique issue', n['Issue'].nunique(), 'sub-issue', n['Sub-issue'].nunique())
w = n[nc].str.split().str.len()
print('\nwords', w.describe().round(0).to_string())
print('dup narratives', n[nc].duplicated().sum())
print('companies', n['Company'].nunique()); print(n['Company'].value_counts().head(10).to_string())
idc=[c for c in df.columns if 'id' in c.lower()]; print(idc, df[idc[0]].is_unique)
