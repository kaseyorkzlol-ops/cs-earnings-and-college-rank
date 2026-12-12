import zipfile,csv,io,statistics as st
from pathlib import Path
from collections import defaultdict
def rows(file,idx):
 z=zipfile.ZipFile('work/'+file+'.zip')
 return csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[idx]),encoding='cp1252'))
adm={r['UNITID']:r for r in rows('adm',1)}
groups=defaultdict(list)
for r in rows('fos',0):
 if r['CIPCODE']=='1107' and r['CREDLEV']=='3': groups[r['OPEID6']].append(r)
out=[]
for g,rs in groups.items():
 good=[r for r in rs if r['EARN_MDN_4YR'].isdigit()]
 if not good:continue
 assert len({r['EARN_MDN_4YR'] for r in good})==1
 r=good[0]; main=next((v for v in good if v['MAIN']=='1'),None)
 a=adm.get(main['UNITID'],{}) if main and len(rs)==1 else {}
 def val(k):return int(a[k]) if a.get(k,'').strip().isdigit() else None
 lo,hi,p=map(val,['SATMT25','SATMT75','SATPCT'])
 score=(lo+hi)/2 if lo and hi else None
 out.append((g,(main or r)['INSTNM'],int(r['EARN_MDN_4YR']),score,p))
out.sort(key=lambda r:r[2])
with open('outputs/cs-earnings.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['OPEID6','Institution','Four-year median earnings','Fall 2014 SAT Math midpoint','SAT submission percent']);w.writerows(out)
y=[r[2] for r in out];q=st.quantiles(y,n=10,method='inclusive');pairs=[(s,v) for _,_,v,s,p in out if s and p and p>=50]
print(len(groups),len(out),min(y),q[0],st.median(y),q[-1],max(y),len(pairs),st.correlation(*zip(*pairs)))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="600" viewBox="0 0 1080 600"><rect width="100%" height="100%" fill="white"/><g font-family="Segoe UI,Arial" fill="#173451">']
def txt(x,y,t,size=15):svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')
def line(x,y,a,b):svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="#cad5da"/>')
def dot(x,y):svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" fill="#007974" opacity=".62"/>')
txt(32,46,'How widely do computer science earnings vary across colleges?',30)
txt(32,79,'Median annual earnings four years after a bachelor’s degree in computer science',19)
txt(80,143,f'All reporting college groups · {len(out)}',21);txt(590,143,f'Colleges with historical SAT data¹ · {len(pairs)}',21)
top=((max(y)+49999)//50000)*50000
def cy(v):return 461-280*v/top
for v in range(0,top+1,50000):
 txt(12,cy(v)+5,f'${v//1000}k');line(80,cy(v),515,cy(v));line(590,cy(v),1025,cy(v))
for i,v in enumerate(y):dot(80+435*i/(len(y)-1),cy(v))
for s,v in pairs:dot(590+435*(s-200)/600,cy(v))
for i in [200,400,600,800]:txt(578+435*(i-200)/600,486,str(i))
txt(80,486,'Lowest');txt(460,486,'Highest');txt(135,517,'Colleges ordered by earnings');txt(620,517,'Entering class SAT Math midpoint (2014)')
txt(32,555,'¹ One CS campus per group, with SAT scores from at least 50% of entrants. Midpoint is halfway between the 25th and 75th percentiles.',14)
txt(32,580,'Sources: U.S. Department of Education, College Scorecard (October 2026), and NCES IPEDS Admissions (fall 2014).',14)
Path('outputs/cs-earnings.svg').write_text(''.join(svg)+'</g></svg>',encoding='utf-8')

