"""Reproduce archived CSVs without modifying the evidence."""
from pathlib import Path
import tempfile, shutil, subprocess, sys, csv, collections
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    for folder in ('PRASASTI_Engine_V1','PRASASTI_V2_evidence'):
        shutil.copytree(root/folder,work/folder)
    for script in ('PRASASTI_Engine_V1/run_tests.py','PRASASTI_V2_evidence/extended_tests.py'):
        subprocess.run([sys.executable,str(work/script)],cwd=work,check=True)
    results=[]
    for file in ('PRASASTI_Engine_V1/test_results.csv','PRASASTI_V2_evidence/extended_results.csv'):
        with (root/file).open(newline='') as f: archived=list(csv.DictReader(f))
        with (work/file).open(newline='') as f: regenerated=list(csv.DictReader(f))
        if archived != regenerated: raise SystemExit('Mismatch: '+file)
        results.extend(regenerated)
    count=collections.Counter(x['status'] for x in results)
    print('Reproduced:',len(results),'Pass:',count['PASS'],'Fail:',count['FAIL'])
    print('Pass rate:',round(100*count['PASS']/len(results),2),'%')
    if (len(results),count['PASS'],count['FAIL']) != (933,929,4): raise SystemExit('Unexpected totals')
    print('Archived results reproduced. Four known failures retained.')
