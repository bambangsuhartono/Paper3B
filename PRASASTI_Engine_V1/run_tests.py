import csv,json,sys
from pathlib import Path
from engine import *
ROOT=Path(__file__).parent
results=[]
def check(id,scenario,kind,fn,expected):
    try:
        actual=fn(); passed=actual==expected
    except Exception as e:
        actual=type(e).__name__; passed=actual==expected
    results.append(dict(test=id,scenario=scenario,kind=kind,expected=str(expected),actual=str(actual),status='PASS' if passed else 'FAIL'))
def node(i,t): return dict(id=i,type=t,evidence='synthetic',owner='test-owner')
def edge(a,b,r): return dict(source=a,target=b,relation=r,evidence='synthetic')
nodes=[node(i,t) for i,t in [('bo','BO'),('br','BR'),('it','ITR'),('app','APP'),('ea','EA'),('gov','GOV'),('risk','RSK'),('ctl','CTL'),('ini','INI'),('kpi','KPI')]]
edges=[edge(*x) for x in [('bo','br','motivates'),('br','it','derives'),('it','app','realized_by'),('it','ea','designed_in'),('it','gov','governed_by'),('gov','risk','addresses'),('risk','ctl','mitigated_by'),('app','ini','implemented_by'),('ea','ini','implemented_by'),('ctl','ini','implemented_by'),('ini','kpi','measured_by')]]
rubric=[dict(id='br',applicable=True,expected_links=[(e['source'],e['target'],e['relation']) for e in edges])]
check('T01','SC01','positive',lambda:validate_graph(nodes,edges),[])
check('T02','SC01','negative',lambda:bool(validate_graph(nodes+nodes[:1],edges)),True)
check('T03','SC02','positive',lambda:trace_coverage(nodes,edges,rubric)['coverage'],1.0)
check('T04','SC02','negative',lambda:trace_coverage(nodes,edges[:-1],rubric)['coverage'],0.0)
check('T05','SC02','negative',lambda:bool(validate_graph(nodes,edges+[edge('br','missing','derives')])),True)
check('T06','SC02','negative',lambda:bool(validate_graph(nodes,edges+[edge('br','kpi','derives')])),True)
check('T07','SC03','positive',lambda:gap(12,4),Decimal('8'))
check('T08','SC03','boundary',lambda:gap(4,4),Decimal('0'))
check('T09','SC04','positive',lambda:trace_coverage(nodes,edges,rubric)['units']['br'],True)
check('T10','SC04','negative',lambda:trace_coverage(nodes,[e for e in edges if e['target']!='ctl'],rubric)['coverage'],0.0)
projects=[dict(id=i,cost=c,value=v,mandatory=m) for i,c,v,m in [('security',200,0,True),('crm',250,90,False),('erp',300,80,False),('analytics',100,60,False)]]
check('T11','SC05','positive',lambda:portfolio(projects,450),dict(status='FEASIBLE',selected=['crm','security'],cost=450,value=90))
check('T12','SC05','boundary',lambda:portfolio(projects,199)['status'],'ESCALATE')
check('T13','SC05','boundary',lambda:portfolio(projects,200)['selected'],['security'])
check('T14','SC05','negative',lambda:portfolio(projects+[dict(id='x',cost=1,value=100,mandatory=False,depends=['missing'])],450),'ValueError')
check('T15','SC06','positive',lambda:priority_review(['crm'],[('crm','integration')]),['crm','integration'])
check('T16','SC06','boundary',lambda:priority_review(['analytics'],[('crm','integration')]),['analytics'])
check('T17','SC07','positive',lambda:arbitrate('shared',['shared'],['named']),dict(status='REJECT_AND_REVIEW_ALTERNATIVE',alternative='named'))
check('T18','SC07','negative',lambda:arbitrate('shared',['shared'],[])['status'],'ESCALATE')
tasks={'integration':dict(start=1,end=4,depends=[]),'crm':dict(start=5,end=8,depends=['integration']),'analytics':dict(start=1,end=3,depends=[])}
check('T19','SC08','positive',lambda:(replan(tasks,'integration',6)['crm']['start'],replan(tasks,'integration',6)['crm']['end']),(7,10))
check('T20','SC08','positive',lambda:replan(tasks,'integration',6)['analytics'],tasks['analytics'])
check('T21','SC08','negative',lambda:replan({'a':dict(start=1,end=2,depends=['b']),'b':dict(start=3,end=4,depends=['a'])},'a',2),'ValueError')
check('T22','METRIC','positive',lambda:score(['a','b'],[dict(id='a',status='Pass'),dict(id='b',status='Fail')])['score'],0.5)
check('T23','METRIC','boundary',lambda:score([],[])['score'],None)
check('T24','METRIC','negative',lambda:score(['a'],[])['score'],None)
check('T25','METRIC','negative',lambda:score(['a'],[dict(id='a',status='Pass')]*2),'ValueError')
check('T26','METRIC','negative',lambda:score(['a'],[dict(id='a',status='NA')]),'ValueError')
check('T27','METRIC','boundary',lambda:score(['a'],[dict(id='a',status='NA')],['a'])['score'],None)
with (ROOT/'test_results.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=results[0]);w.writeheader();w.writerows(results)
summary={'tests':len(results),'passed':sum(r['status']=='PASS' for r in results),'failed':sum(r['status']=='FAIL' for r in results),'classification':'synthetic software tests only','python':sys.version.split()[0]}
(ROOT/'test_summary.json').write_text(json.dumps(summary,indent=2));print(summary)
sys.exit(bool(summary['failed']))
