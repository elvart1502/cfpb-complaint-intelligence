"""Stream a CFPB archive zip and keep only vehicle-loan complaints. Writes a CSV."""
import sys, zipfile, io, csv
csv.field_size_limit(10**9)
src, out = sys.argv[1], sys.argv[2]
tot=veh=narr=0
with zipfile.ZipFile(src) as z:
    name=[n for n in z.namelist() if n.lower().endswith('.csv')][0]
    with z.open(name) as f, open(out,'w',newline='',encoding='utf-8') as o:
        r=csv.reader(io.TextIOWrapper(f,encoding='utf-8',errors='replace',newline=''))
        hdr=next(r); w=csv.writer(o); w.writerow(hdr)
        pi=hdr.index('Product'); ni=[i for i,h in enumerate(hdr) if 'narrative' in h.lower()][0]
        for row in r:
            tot+=1
            if len(row)!=len(hdr): continue
            if row[pi].strip().lower().startswith('vehicle loan'):
                veh+=1; w.writerow(row)
                if row[ni].strip(): narr+=1
print('header:',hdr); print(f'total rows {tot:,} | vehicle loan {veh:,} | with narrative {narr:,}')
