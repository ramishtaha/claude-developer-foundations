"""Native Anthropic client SDK. Default is NO network and NO SDK import.

Optional live execution is unverified in this course build. SDK is not installed
by offline setup. Use only synthetic content, a server-side environment key and
an explicitly chosen model ID. One count request + at most one generation call;
no tools, fallback, retries, Files, caching, citation API or structured output.
"""
import argparse
import importlib.metadata
import json
import os
import sys

PROMPT='Fictional Meridian policy: unused items within 30 days may receive a return-review proposal. Ticket: unused desk lamp, delivered 12 days ago. Draft one sentence for human review; do not promise a refund.'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live',action='store_true')
    parser.add_argument('--model',help='Explicit provider model ID; no silent default')
    parser.add_argument('--max-input-tokens',type=int,default=1024)
    parser.add_argument('--max-output-tokens',type=int,default=128)
    args=parser.parse_args()
    if not args.live:
        print(json.dumps({'status':'SKIP_LIVE','sdk_executed':False,'paid_calls':0,
                          'reason':'opt in with --live, --model and server-side ANTHROPIC_API_KEY; live behavior unverified'}))
        return 0
    if not args.model or not 1<=args.max_input_tokens<=2048 or not 1<=args.max_output_tokens<=256:
        parser.error('live requires --model; input cap 1..2048, output cap 1..256')
    key=os.environ.get('ANTHROPIC_API_KEY')
    if not key:
        parser.error('ANTHROPIC_API_KEY is required in the server environment; never paste it into chat')
    try:
        import anthropic
    except ImportError:
        parser.error('optional SDK not installed: use a virtualenv and requirements-live.txt')
    # Explicit endpoint avoids accidental compatible-gateway/native confusion.
    client=anthropic.Anthropic(api_key=key,base_url='https://api.anthropic.com',max_retries=0,timeout=20.0)
    messages=[{'role':'user','content':PROMPT}]
    try:
        count=client.messages.count_tokens(model=args.model,messages=messages)
        if count.input_tokens>args.max_input_tokens:
            print(json.dumps({'status':'INPUT_BUDGET_DENIED','input_tokens':count.input_tokens,'generation_calls':0}))
            return 1
        response=client.messages.create(model=args.model,max_tokens=args.max_output_tokens,messages=messages)
        print(json.dumps({'status':'LIVE_RESULT','provider':'anthropic','model':response.model,
                          'sdk_version':importlib.metadata.version('anthropic'),
                          'usage':response.usage.model_dump(),'stop_reason':response.stop_reason,
                          'content':[block.model_dump() for block in response.content],
                          'generation_calls':1,'output_cap':args.max_output_tokens,'sdk_executed':True},ensure_ascii=False))
        return 0
    except Exception as exc:
        # Do not echo exception bodies, headers, environment values or requests.
        print(json.dumps({'status':'LIVE_ERROR','exception_type':type(exc).__name__,
                          'fabricated_fallback':False,'sdk_executed':True}),file=sys.stderr)
        return 1
    finally:
        client.close()


if __name__=='__main__':
    sys.exit(main())
