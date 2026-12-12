import csv, math, statistics as st
from pathlib import Path
def read(path):
 with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
ranks={r['Name']:int(r['2014']) for r in read('work/ranks.csv') if r['2014'].isdigit()}
aliases={'University at Buffalo':'University of Buffalo','North Carolina State University at Raleigh':'North Carolina State University','William & Mary':'College of William and Mary','University of North Carolina at Chapel Hill':'University of North Carolina-Chapel Hill','University of Maryland-College Park':'University of Maryland','Purdue University-Main Campus':'Purdue University','Columbia University in the City of New York':'Columbia University'}
schools=[]
for r in read('outputs/cs-earnings.csv'):
 name=r['Institution']; key=aliases.get(name,name)
 if key in ranks and r['Fall 2014 SAT Math midpoint'] and int(r['SAT submission percent'])>=50:
  schools.append((name,float(r['Fall 2014 SAT Math midpoint']),ranks[key],int(r['Four-year median earnings'])))
def predict(train,test,rankfn):
 x=[r[1] for r in train];y=[r[3] for r in train]
 a,b=st.linear_regression(x,y)
 base=b+a*test[1]
 if rankfn is None:return base
 z=[rankfn(r[2]) for r in train];c,d=st.linear_regression(x,z)
 slope=st.linear_regression([v-(c*s+d) for v,s in zip(z,x)],[v-(a*s+b) for v,s in zip(y,x)]).slope
 return base+slope*(rankfn(test[2])-c*test[1]-d)
pred=[[predict(schools[:i]+schools[i+1:],r,fn) for fn in [None,math.log,float]] for i,r in enumerate(schools)]
with open('outputs/held-out-predictions.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['College','2014 SAT Math midpoint','2014 US News rank','Observed earnings','SAT prediction','SAT plus log rank prediction','SAT plus raw rank prediction','Observed minus SAT prediction'])
 for r,p in zip(schools,pred):w.writerow([*r,*map(round,p),round(r[3]-p[0])])
for j in range(3):
 err=[p[j]-r[3] for p,r in zip(pred,schools)]
 print(j,st.mean(map(abs,err)),math.sqrt(st.mean(e*e for e in err)))
print(len(schools),sum(abs(p[1]-r[3])<abs(p[0]-r[3]) for p,r in zip(pred,schools)))
for r,p in zip(schools,pred):
 if r[0] in ['Boston University','University of Georgia']:print(r,p)
