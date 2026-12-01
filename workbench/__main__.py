"""Run from repository root: python -m workbench demo | lab 01."""
import argparse
import json
import sys
from .core import Fault


def main():
    parser=argparse.ArgumentParser(description='Credential-free Meridian support engineering')
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('demo',help='Run real local policy + MCP pipeline')
    lab=sub.add_parser('lab',help='Run a lesson-specific deterministic experiment')
    lab.add_argument('lesson',choices=[f'{n:02d}' for n in range(1,28)])
    lab.add_argument('--variant',choices=['baseline','perturbed'],default='baseline')
    repair=sub.add_parser('exercises',help='Verify learner starters and reference solutions')
    repair.add_argument('--implementation',choices=['starter','reference','both'],default='both')
    repair.add_argument('--exercise',default='all')
    repair.add_argument('--expect-starter-fail',action='store_true',help='Treat known starter assertion misses as expected, never runtime errors')
    args=parser.parse_args()
    try:
        if args.command=='exercises':
            from .exercise_runner import run_exercises
            result,passed=run_exercises(args.implementation,args.exercise,args.expect_starter_fail)
        else:
            from .labs import demo,run_lab
            result=demo() if args.command=='demo' else run_lab(args.lesson,args.variant)
            passed=True
        print(json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False))
        return 0 if passed else 1
    except (Fault,OSError) as exc:
        print(json.dumps({'status':'error','error':str(exc),'fabricated_fallback':False}),file=sys.stderr)
        return 2


if __name__=='__main__':
    sys.exit(main())
