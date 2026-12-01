"""Bounded tester for static learner modules, never arbitrary content strings.

Each worker imports one allowlisted, repository-owned Python file. This is not a
sandbox for hostile code: learners edit trusted local code. Subprocess deadlines
prevent accidental infinite loops; no eval/exec/shell execution is used.
"""
import argparse
import copy
import importlib
import json
from pathlib import Path
import subprocess
import sys
from .core import Fault
from .exercise_cases import CASES

ROOT=Path(__file__).resolve().parent.parent


def worker(exercise, implementation):
    package='solutions' if implementation=='reference' else 'exercises'
    solve=importlib.import_module('workbench.'+package+'.'+exercise).solve
    outcomes=[]
    for name,inputs,expected in CASES[exercise]:
        try:
            actual=solve(copy.deepcopy(inputs))
            passed=type(actual) is type(expected) and actual==expected
            outcomes.append({'case':name,'passed':passed,'expected':expected,'actual':actual})
        except Exception as exc:
            outcomes.append({'case':name,'passed':False,'runtime_error':type(exc).__name__+': '+str(exc)})
    errors=sum('runtime_error' in row for row in outcomes)
    passed=sum(row['passed'] for row in outcomes)
    return {'exercise':exercise,'implementation':implementation,'case_count':len(outcomes),
            'passed':passed,'failed':len(outcomes)-passed,'runtime_errors':errors,'cases':outcomes}


def run_exercises(implementation='both', exercise='all', expect_starter_fail=False):
    if implementation not in {'both','starter','reference'} or exercise not in set(CASES)|{'all'}:
        raise Fault('unknown exercise or implementation')
    names=sorted(CASES) if exercise=='all' else [exercise]
    implementations=['starter','reference'] if implementation=='both' else [implementation]
    runs=[]
    acceptable=True
    for name in names:
        for selected in implementations:
            try:
                proc=subprocess.run([sys.executable,'-m','workbench.exercise_runner','--worker',name,selected],
                                    cwd=ROOT,text=True,capture_output=True,timeout=4)
                if proc.returncode!=0:
                    raise Fault('worker failed: '+proc.stderr[:400])
                row=json.loads(proc.stdout)
            except (subprocess.TimeoutExpired,ValueError,Fault) as exc:
                row={'exercise':name,'implementation':selected,'case_count':len(CASES[name]),'passed':0,
                     'failed':len(CASES[name]),'runtime_errors':1,'cases':[],'error':str(exc)}
            expected=(selected=='starter' and expect_starter_fail and row['failed']>0 and row['runtime_errors']==0)
            row['expected_starter_failure']=expected
            row['run_accepted']=row['runtime_errors']==0 and (row['failed']==0 or expected)
            acceptable=acceptable and row['run_accepted']
            runs.append(row)
    result={'status':'PASS' if acceptable else 'FAIL','exercise_count':len(names),'runs':runs,
            'runtime_errors':sum(r['runtime_errors'] for r in runs),
            'reference_case_passes':sum(r['passed'] for r in runs if r['implementation']=='reference'),
            'starter_assertion_misses':sum(r['failed'] for r in runs if r['implementation']=='starter'),
            'note':'Expected starter assertion misses are not a red build; crashes/timeouts always fail.'}
    return result,acceptable


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--worker',choices=sorted(CASES),required=True)
    parser.add_argument('implementation',choices=['starter','reference'])
    args=parser.parse_args()
    print(json.dumps(worker(args.worker,args.implementation),sort_keys=True))


if __name__=='__main__':
    main()
