"""Optional ACTUAL Agent SDK worker. Default: no SDK import or API request.

Explicit live opt-in launches this file in an isolated-mode Python child with an
allowlisted environment, temporary HOME/config/runtime/cwd, strict empty MCP,
auto-memory/connectors disabled, no tools/settings sources and a deny-all hook.
This is configuration hygiene, NOT an OS sandbox or managed-policy exclusion.
Output/SDK-dollar caps depend on the CLI; neither is a pre-billing guarantee or
a bound on hidden system/context tokens. Live behavior is not verified here.
"""
import argparse
import asyncio
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

PINNED_SDK='0.2.189'
PROMPT='Fictional Meridian: unused items within 30 days may receive a return-review proposal only. Ticket: unused desk lamp, 12 days after delivery. Prepare a short proposal for human review. No tools, commands, file access, or refunds.'


def isolated_environment(root, output_cap, ambient, api_key=None):
    """Do not pass arbitrary environment through: SDK env merges its parent env.

    api_key is supplied only on explicitly authorized live mode, never printed.
    The inspection preflight deliberately receives no credential.
    """
    root=Path(root).resolve()
    paths={name:root/name for name in ('home','config','xdg-config','xdg-data','xdg-cache','runtime','tmp','work')}
    for path in paths.values():
        path.mkdir(mode=0o700,parents=True,exist_ok=True)
    env={'PATH':os.defpath,'PYTHONIOENCODING':'utf-8',
         'HOME':str(paths['home']),'USERPROFILE':str(paths['home']),
         'CLAUDE_CONFIG_DIR':str(paths['config']),
         'XDG_CONFIG_HOME':str(paths['xdg-config']),'XDG_DATA_HOME':str(paths['xdg-data']),
         'XDG_CACHE_HOME':str(paths['xdg-cache']),'XDG_RUNTIME_DIR':str(paths['runtime']),
         'APPDATA':str(paths['xdg-config']),'LOCALAPPDATA':str(paths['xdg-data']),
         'TMPDIR':str(paths['tmp']),'TMP':str(paths['tmp']),'TEMP':str(paths['tmp']),
         'ANTHROPIC_BASE_URL':'https://api.anthropic.com',
         'CLAUDE_CODE_DISABLE_AUTO_MEMORY':'1',
         'CLAUDE_CODE_MAX_OUTPUT_TOKENS':str(output_cap)}
    # Required Windows loader state only. No PATH, proxies, cloud credentials,
    # OAuth, Python injection, alternate providers or user CLI configuration.
    if os.name=='nt':
        for key in ('SYSTEMROOT','WINDIR'):
            if key in ambient:
                env[key]=ambient[key]
    if api_key is not None:
        env['ANTHROPIC_API_KEY']=api_key
    return env


def option_values(args, root):
    """Pure preflight values; names verified in pinned SDK public wheel source."""
    return {'model':args.model,'system_prompt':'Prepare fictional support proposals only.',
            'tools':[],'allowed_tools':[],
            'disallowed_tools':['Bash','Read','Write','Edit','WebFetch','WebSearch'],
            'permission_mode':'default','max_turns':1,'max_budget_usd':args.max_budget_usd,
            'cwd':str(Path(root)/'work'),'setting_sources':[],
            'mcp_servers':{},'strict_mcp_config':True,'plugins':[],'agents':{},
            'settings':json.dumps({'autoMemoryEnabled':False,'disableClaudeAiConnectors':True}),
            'thinking':{'type':'disabled'},'env':{}}


async def deny_tool(input_data,tool_use_id,context):
    return {'hookSpecificOutput':{'hookEventName':'PreToolUse','permissionDecision':'deny',
                                 'permissionDecisionReason':'Meridian worker has no executable tools'}}


def preflight(args, root):
    """Executed in the actual clean Python child; never imports the SDK."""
    root=Path(root).resolve()
    values=option_values(args,root)
    env=os.environ
    path_keys=('HOME','USERPROFILE','CLAUDE_CONFIG_DIR','XDG_CONFIG_HOME','XDG_DATA_HOME',
               'XDG_CACHE_HOME','XDG_RUNTIME_DIR','APPDATA','LOCALAPPDATA','TMPDIR','TMP','TEMP')
    checks={
        'isolated_python':bool(sys.flags.isolated),
        'cwd_is_temporary':Path.cwd()==root/'work',
        'home_config_runtime_relocated':all(Path(env.get(k,'/')).is_relative_to(root) for k in path_keys),
        'no_ambient_global_config':not (Path(env['HOME'])/'.claude.json').exists(),
        'config_directory_initially_empty':not any(Path(env['CLAUDE_CONFIG_DIR']).iterdir()),
        'auto_memory_disabled':env.get('CLAUDE_CODE_DISABLE_AUTO_MEMORY')=='1',
        'native_endpoint_only':env.get('ANTHROPIC_BASE_URL')=='https://api.anthropic.com',
        'no_credential_in_preflight':'ANTHROPIC_API_KEY' not in env,
        'no_ambient_provider_auth_proxy_or_python':not any(k.startswith(('AWS_','AZURE_','GOOGLE_','VERTEX_','OTEL_'))
            or k in {'HTTP_PROXY','HTTPS_PROXY','ALL_PROXY','PYTHONPATH','PYTHONHOME','CLAUDE_CODE_OAUTH_TOKEN',
                     'CLAUDE_CODE_USE_BEDROCK','CLAUDE_CODE_USE_VERTEX','CLAUDE_CODE_USE_FOUNDRY'} for k in env),
        'strict_empty_mcp':values['mcp_servers']=={} and values['strict_mcp_config'] is True,
        'no_settings_sources_or_plugins':values['setting_sources']==[] and values['plugins']==[],
        'no_tools':values['tools']==[],
    }
    return {'status':'ISOLATION_PREFLIGHT','checks':checks,'sdk_imported':'claude_agent_sdk' in sys.modules,
            'sdk_executed':False,'paid_calls':0,'scope':'configuration preflight, not live SDK or host sandbox proof'}


def isolated_main(args, parser):
    root=Path(args._worker_root).resolve()
    if Path(os.environ.get('CLAUDE_CONFIG_DIR','/')).parent!=root or Path.cwd()!=root/'work':
        parser.error('isolated worker layout missing; use the public launcher')
    if args.check_isolation:
        result=preflight(args,root)
        print(json.dumps(result,sort_keys=True))
        return 0 if all(result['checks'].values()) else 1
    try:
        if importlib.metadata.version('claude-agent-sdk')!=PINNED_SDK:
            parser.error('use exact requirements-live.txt SDK pin; no unverified version fallback')
        from claude_agent_sdk import query,ClaudeAgentOptions,HookMatcher,ResultMessage
    except (ImportError,importlib.metadata.PackageNotFoundError):
        parser.error('optional SDK missing; create a virtualenv and use requirements-live.txt')
    # This -I child imports only the exact repository location, never PYTHONPATH.
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
    from workbench.core import required_check
    check=required_check('draft',{'scopes':['draft:write'],'approved':True},['policy_check'])
    values=option_values(args,root)
    values['hooks']={'PreToolUse':[HookMatcher(hooks=[deny_tool])]}
    options=ClaudeAgentOptions(**values)
    async def run():
        saw_result=False
        async for message in query(prompt=PROMPT,options=options):
            if isinstance(message,ResultMessage):
                saw_result=True
                print(json.dumps({'status':'LIVE_AGENT_RESULT','sdk_executed':True,
                    'sdk_version':PINNED_SDK,'model_requested':args.model,'subtype':message.subtype,
                    'is_error':message.is_error,'total_cost_usd':message.total_cost_usd,
                    'usage':message.usage,'required_check':check,'max_turns':1,
                    'output_token_cap_requested':args.max_output_tokens,
                    'sdk_budget_usd':args.max_budget_usd,
                    'limits':'not a hard spend/context guarantee; host/managed policy still applies'}))
                if message.is_error:
                    return 1
        return 0 if saw_result else 1
    try:
        return asyncio.run(asyncio.wait_for(run(),timeout=60))
    except Exception as exc:
        print(json.dumps({'status':'LIVE_AGENT_ERROR','exception_type':type(exc).__name__,
                          'fabricated_fallback':False,'sdk_executed':True}),file=sys.stderr)
        return 1


def launch(args, api_key=None):
    # Parent does not import the SDK. Its environment is never the SDK parent.
    cache=Path(os.environ.get('TMPDIR',str(Path.home()/'.cache'/'meridian')))
    cache.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(prefix='meridian-agent-',dir=cache) as directory:
            root=Path(directory).resolve()
            env=isolated_environment(root,args.max_output_tokens,os.environ,api_key)
            command=[sys.executable,'-I',str(Path(__file__).resolve()),'--_isolated-worker',
                     '--_worker-root',str(root),'--model',args.model or 'unexecuted-preflight-model',
                     '--max-output-tokens',str(args.max_output_tokens),'--max-budget-usd',str(args.max_budget_usd)]
            command.append('--check-isolation' if args.check_isolation else '--live')
            proc=subprocess.run(command,cwd=root/'work',env=env,text=True,encoding='utf-8',capture_output=True,timeout=75)
            # Don't relay raw CLI/SDK stdout, exception bodies or environment.
            if proc.returncode==0:
                result=json.loads(proc.stdout)
            else:
                result={'status':'ISOLATED_WORKER_ERROR','exit_code':proc.returncode,
                        'sdk_executed':not args.check_isolation,'fabricated_fallback':False,
                        'hint':'check exact SDK pin and current host/managed-policy requirements; raw child output withheld'}
        result['temporary_state_removed']=not root.exists()
        print(json.dumps(result,sort_keys=True))
        return proc.returncode
    except (OSError,ValueError,subprocess.TimeoutExpired) as exc:
        print(json.dumps({'status':'WORKER_LAUNCH_ERROR','exception_type':type(exc).__name__,
                          'fabricated_fallback':False}),file=sys.stderr)
        return 1


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live',action='store_true')
    parser.add_argument('--check-isolation',action='store_true',help='Real clean child/config preflight; no SDK or API')
    parser.add_argument('--model')
    parser.add_argument('--max-output-tokens',type=int,default=128)
    parser.add_argument('--max-budget-usd',type=float,default=0.02)
    parser.add_argument('--_isolated-worker',action='store_true',help=argparse.SUPPRESS)
    parser.add_argument('--_worker-root',help=argparse.SUPPRESS)
    args=parser.parse_args()
    if not args.live and not args.check_isolation:
        print(json.dumps({'status':'SKIP_LIVE','sdk_executed':False,'paid_calls':0,
                          'reason':'SDK/CLI not invoked; --live explicitly opts into API spend'}))
        return 0
    if args.live and args.check_isolation:
        parser.error('choose --live OR credential-free --check-isolation')
    if not 1<=args.max_output_tokens<=256 or not 0<args.max_budget_usd<=0.05 or (args.live and not args.model):
        parser.error('live requires --model, output cap 1..256, positive SDK budget <= 0.05 USD')
    if len(PROMPT.encode('utf-8'))>1024:
        parser.error('fixed synthetic prompt exceeds 1024-byte application ceiling; not a context-token limit')
    if args._isolated_worker:
        if not args._worker_root:
            parser.error('isolated worker root required')
        return isolated_main(args,parser)
    key=None
    if args.live:
        key=os.environ.get('ANTHROPIC_API_KEY')
        if not key:
            parser.error('server-side ANTHROPIC_API_KEY required')
        if any(os.environ.get(k) for k in ('ANTHROPIC_BASE_URL','CLAUDE_CODE_USE_BEDROCK','CLAUDE_CODE_USE_VERTEX','CLAUDE_CODE_USE_FOUNDRY')):
            parser.error('remove alternate provider/endpoint environment for this native example')
    return launch(args,key)


if __name__=='__main__':
    sys.exit(main())
