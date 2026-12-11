import sys,csv,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'PRASASTI_Engine_V1'))
from engine import *
rows=[]
def check(group,id,expected,fn):
    try: actual=fn()
    except Exception as e: actual=type(e).__name__
    rows.append([group,id,str(expected),str(actual),'PASS' if actual==expected else 'FAIL'])
nt=[('bo','BO'),('br','BR'),('it','ITR'),('app','APP'),('ea','EA'),('gov','GOV'),('risk','RSK'),('ctl','CTL'),('ini','INI'),('kpi','KPI')]
nodes=[dict(id=i,type=t,evidence='synthetic',owner='owner') for i,t in nt]
links=[('bo','br','motivates'),('br','it','derives'),('it','app','realized_by'),('it','ea','designed_in'),('it','gov','governed_by'),('gov','risk','addresses'),('risk','ctl','mitigated_by'),('app','ini','implemented_by'),('ea','ini','implemented_by'),('ctl','ini','implemented_by'),('ini','kpi','measured_by')]
edges=[dict(source=a,target=b,relation=r,evidence='synthetic') for a,b,r in links]
rubric=[dict(id='br',applicable=True,expected_links=links)]
for i in range(len(edges)):
    check('Single-link deletion',f'L{i+1:02}',0.0,lambda i=i:trace_coverage(nodes,edges[:i]+edges[i+1:],rubric)['coverage'])
projects=[dict(id=i,cost=c,value=v,mandatory=m) for i,c,v,m in [('security',200,0,True),('crm',250,90,False),('erp',300,80,False),('analytics',100,60,False)]]
for b in range(851):
    expected='ESCALATE' if b<200 else 0 if b<300 else 60 if b<450 else 90 if b<550 else 150 if b<750 else 170 if b<850 else 230
    check('Budget sweep',f'B{b:03}',expected,lambda b=b: (lambda r:r.get('value',r['status']))(portfolio(projects,b)))
tasks={'integration':dict(start=1,end=4,depends=[]),'crm':dict(start=5,end=8,depends=['integration']),'analytics':dict(start=1,end=3,depends=[])}
for d in range(13):
    check('Roadmap delay sweep',f'D{d:02}',(5+d,8+d,1,3),lambda d=d:(lambda r:(r['crm']['start'],r['crm']['end'],r['analytics']['start'],r['analytics']['end']))(replan(tasks,'integration',4+d)))
for statuses in itertools.product(['Pass','Fail','Not assessable'],repeat=3):
    expected=None if 'Not assessable' in statuses else statuses.count('Pass')/3
    check('Metric combinations','/'.join(statuses),expected,lambda s=statuses:score(['a','b','c'],[dict(id=k,status=v) for k,v in zip('abc',s)])['score'])
check('Robustness probe','Cyclic portfolio dependencies','ValueError',lambda:portfolio([dict(id='a',cost=1,value=1,mandatory=True,depends=['b']),dict(id='b',cost=1,value=1,mandatory=True,depends=['a'])],2))
check('Robustness probe','Duplicate inapplicable requirement','ValueError',lambda:trace_coverage(nodes,edges,[dict(id='br',applicable=False,expected_links=[])]*2))
check('Robustness probe','Empty artifact identifier',True,lambda:bool(validate_graph([dict(id='',type='BO',owner='x',evidence='x')],[])))
check('Robustness probe','Blank evidence string with whitespace',True,lambda:bool(validate_graph([dict(id='x',type='BO',owner='x',evidence=' ')],[])))
with Path(__file__).with_name('extended_results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['group','id','expected','actual','status']);w.writerows(rows)
from collections import Counter
print(Counter((r[0],r[-1]) for r in rows));print(len(rows))
