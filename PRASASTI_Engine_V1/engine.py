"""PRASASTI prototype: deterministic synthetic verification, not empirical evaluation."""
from itertools import combinations
from collections import Counter, defaultdict, deque
from decimal import Decimal

TYPES = {'BO','BR','ITR','APP','EA','GOV','RSK','CTL','INI','KPI'}
LINKS = {('BO','BR','motivates'),('BR','ITR','derives'),('ITR','APP','realized_by'),('ITR','EA','designed_in'),('ITR','GOV','governed_by'),('GOV','RSK','addresses'),('RSK','CTL','mitigated_by'),('APP','INI','implemented_by'),('EA','INI','implemented_by'),('CTL','INI','implemented_by'),('INI','KPI','measured_by')}

def validate_graph(nodes, edges):
    errors=[]; ids=Counter(n['id'] for n in nodes); lookup={n['id']:n for n in nodes}
    for k,v in ids.items():
        if v!=1: errors.append(f'duplicate:{k}')
    for n in nodes:
        if n['type'] not in TYPES or not n.get('evidence') or not n.get('owner'): errors.append(f'invalid_node:{n["id"]}')
    seen=set()
    for e in edges:
        a,b,r=e['source'],e['target'],e['relation']; key=(a,b,r)
        if key in seen: errors.append(f'duplicate_link:{key}')
        seen.add(key)
        if a not in lookup or b not in lookup: errors.append(f'dangling:{key}'); continue
        if (lookup[a]['type'],lookup[b]['type'],r) not in LINKS or not e.get('evidence'): errors.append(f'invalid_link:{key}')
    return errors

def closure(edges, roots):
    adj=defaultdict(set)
    for a,b in edges: adj[a].add(b)
    visited=set(roots); queue=deque(roots)
    while queue:
        for b in adj[queue.popleft()]:
            if b not in visited: visited.add(b); queue.append(b)
    return visited

def trace_coverage(nodes,edges,requirements):
    """Frozen requirement-specific expected typed links, not merely reachable nodes."""
    errors=validate_graph(nodes,edges)
    if errors: raise ValueError(errors)
    actual={(e['source'],e['target'],e['relation']) for e in edges}
    lookup={n['id']:n['type'] for n in nodes}; scores={}
    for r in requirements:
        rid=r['id']
        if rid in scores: raise ValueError('duplicate requirement')
        if not r['applicable']: continue
        expected={tuple(e) for e in r['expected_links']}
        if not expected or lookup.get(rid)!='BR' or not any(rid in e[:2] for e in expected): raise ValueError('invalid reference rubric')
        scores[rid]=expected <= actual
    return {'pass':sum(scores.values()),'total':len(scores),'coverage':sum(scores.values())/len(scores) if scores else None,'units':scores}

def gap(current,target): return Decimal(str(current))-Decimal(str(target))

def portfolio(projects,budget):
    ids={p['id'] for p in projects}
    if len(ids)!=len(projects) or budget<0 or any(p['cost']<0 or not set(p.get('depends',[]))<=ids for p in projects): raise ValueError('invalid portfolio')
    mandatory={p['id'] for p in projects if p['mandatory']}; candidates=[]
    for k in range(len(projects)+1):
        for group in combinations(projects,k):
            chosen={p['id'] for p in group}; cost=sum(p['cost'] for p in group)
            if mandatory<=chosen and cost<=budget and all(set(p.get('depends',[]))<=chosen for p in group):
                candidates.append((sum(p['value'] for p in group if not p['mandatory']),cost,tuple(sorted(chosen))))
    if not candidates: return {'status':'ESCALATE','selected':[]}
    value,cost,selected=min(candidates,key=lambda x:(-x[0],x[1],x[2]))
    return {'status':'FEASIBLE','selected':list(selected),'cost':cost,'value':value}

def priority_review(changed,dependencies):
    # Dependency edges: dependent -> prerequisite. Review both directions, do not automatically overwrite scores.
    return sorted(closure(dependencies+[(b,a) for a,b in dependencies],changed))

def arbitrate(request,forbidden,alternatives):
    if request not in forbidden: return {'status':'REVIEW','alternative':request}
    permitted=sorted(set(alternatives)-set(forbidden))
    return {'status':'REJECT_AND_REVIEW_ALTERNATIVE' if permitted else 'ESCALATE','alternative':permitted[0] if permitted else None}

def replan(tasks,changed,new_end):
    result={k:dict(v) for k,v in tasks.items()}
    if changed not in result or new_end<result[changed]['start']: raise ValueError('invalid change')
    for k,t in result.items():
        if t['end']<t['start'] or not set(t['depends'])<=result.keys(): raise ValueError('invalid schedule')
    result[changed]['end']=new_end
    pending=set(result); done=set()
    while pending:
        ready=sorted(k for k in pending if set(result[k]['depends'])<=done)
        if not ready: raise ValueError('cyclic dependency')
        for k in ready:
            t=result[k]; duration=t['end']-t['start']; earliest=max([t['start']]+[result[d]['end']+1 for d in t['depends']]); t['start']=earliest; t['end']=earliest+duration
            pending.remove(k); done.add(k)
    return result

def score(expected,ratings,approved_na=()):
    expected=set(expected); na=set(approved_na)
    if not na<=expected: raise ValueError('invalid NA')
    counts=Counter(r['id'] for r in ratings)
    if any(v!=1 for v in counts.values()) or not set(counts)<=expected: raise ValueError('duplicate or unexpected rating')
    data={r['id']:r['status'] for r in ratings}
    if any(v not in {'Pass','Fail','NA','Not assessable'} for v in data.values()): raise ValueError('invalid status')
    if any(v=='NA' and k not in na or k in na and v!='NA' for k,v in data.items()): raise ValueError('NA mismatch')
    applicable=expected-na; missing=applicable-{k for k,v in data.items() if v in {'Pass','Fail'}}
    p=sum(data.get(k)=='Pass' for k in applicable)
    return {'pass':p,'total':len(applicable),'missing':sorted(missing),'score':p/len(applicable) if applicable and not missing else None}
