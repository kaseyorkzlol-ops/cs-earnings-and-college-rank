import csv, statistics as st
from pathlib import Path
from html import escape
from collections import Counter
rows=list(csv.DictReader(open('outputs/held-out-predictions.csv',encoding='utf-8-sig')))
x=[int(r['2014 US News rank']) for r in rows]
y=[int(r['Observed minus SAT prediction']) for r in rows]
def ranks(v):
 return [1+sum(j<i for j in v)+(v.count(i)-1)/2 for i in v]
print('rho',st.correlation(ranks(x),ranks(y)),min(y),max(y))
s=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600"><rect width="960" height="600" fill="white"/><g font-family="Arial,sans-serif" fill="#19384b">']
def label(x,y,t,size=15):s.append(f'<text x="{x}" y="{y}" font-size="{size}">{escape(t)}</text>')
label(40,47,'Do higher-ranked schools beat their SAT-based earnings prediction?',27)
label(40,81,'Four-year CS earnings gap = observed college median minus held-out SAT Math prediction',17)
def X(v):return 93+(v-1)*806/(max(x)-1)
import math
lo=math.floor(min(y)/20000)*20000
hi=math.ceil(max(y)/20000)*20000
def Y(v):return 460-330*(v-lo)/(hi-lo)
for v in range(lo,hi+1,20000):
 color='#294959' if v==0 else '#dae3e6'
 s.append(f'<path d="M90 {Y(v)} H913" stroke="{color}" stroke-width="{2 if v==0 else 1}"/>')
 label(22,Y(v)+5,('+' if v>0 else '')+str(v//1000)+'k')
for v in [1,25,50,75,100,max(x)]:label(X(v)-6,489,str(v))
for i,(a,b) in enumerate(zip(x,y)):
 s.append(f'<circle cx="{X(a)}" cy="{Y(b)}" r="5.6" fill="#007e80" opacity=".72"><title>{escape(rows[i]["College"])}: rank {a}, gap {b:+,} USD</title></circle>')
label(280,526,'2014 U.S. News National Universities rank (1 = highest)',16)
label(40,568,'Each dot is one college. Above zero means earnings exceeded the SAT prediction. Gap axis in thousands of dollars.',15)
Path('outputs/rank-gap.svg').write_text(''.join(s)+'</g></svg>',encoding='utf-8')
for g in [lambda a:a<=25,lambda a:a>25]:
 z=[b for a,b in zip(x,y) if g(a)]
 print(len(z),sum(b>0 for b in z),st.median(z))
