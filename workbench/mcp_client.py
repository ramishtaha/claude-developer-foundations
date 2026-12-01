"""Actual local subprocess client. Bounded waits work on Windows and POSIX."""
import json
import os
from pathlib import Path
import queue
import subprocess
import sys
import threading
from .core import Fault
from .mcp_common import REVISION, validate_rpc


def roundtrip(order_id='M-1001', timeout=4):
    root = Path(__file__).resolve().parent.parent
    # Child needs no inherited provider credentials, user configuration or network.
    env = {'PYTHONIOENCODING':'utf-8'}
    for key in ('SYSTEMROOT','WINDIR','PATH'):
        if key in os.environ:
            env[key] = os.environ[key]
    proc = subprocess.Popen([sys.executable,'-m','workbench.mcp_server'],cwd=root,env=env,
                            stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                            text=True,encoding='utf-8')
    replies, requests, responses = queue.Queue(), [], []
    def read_stdout():
        for line in proc.stdout:
            replies.put(line)
        replies.put(None)
    reader = threading.Thread(target=read_stdout,daemon=True)
    reader.start()
    def send(method, params, identifier=None):
        request = {'jsonrpc':'2.0','method':method,'params':params}
        if identifier is not None:
            request['id'] = identifier
        validate_rpc(request)
        requests.append(request)
        proc.stdin.write(json.dumps(request)+'\n')
        proc.stdin.flush()
        if identifier is None:
            return None
        try:
            line = replies.get(timeout=timeout)
        except queue.Empty as exc:
            raise Fault('MCP response timeout') from exc
        if line is None:
            raise Fault('MCP child closed stdout')
        reply = json.loads(line)
        if validate_rpc(reply) != 'response' or reply['id'] != identifier:
            raise Fault('MCP response correlation failed')
        responses.append(reply)
        return reply
    try:
        init = send('initialize',{'protocolVersion':REVISION,'capabilities':{},'clientInfo':{'name':'meridian-local-client','version':'1.0.0'}},1)
        if init.get('result',{}).get('protocolVersion') != REVISION:
            raise Fault('MCP initialization/version failed')
        send('notifications/initialized',{})
        listing = send('tools/list',{},2)
        tools = listing.get('result',{}).get('tools',[])
        if [tool['name'] for tool in tools] != ['lookup_order']:
            raise Fault('unexpected tool registry')
        called = send('tools/call',{'name':'lookup_order','arguments':{'order_id':order_id}},3)
        denied = send('tools/call',{'name':'refund','arguments':{'order_id':order_id}},4)
        resource = send('resources/read',{'uri':'meridian://policies/returns'},5)
        prompt = send('prompts/get',{'name':'review-return'},6)
        call_result = called.get('result',{})
        tool_error = call_result.get('isError',True)
        order = None if tool_error else json.loads(call_result['content'][0]['text'])
        proc.stdin.close()
        proc.wait(timeout=timeout)
        reader.join(timeout=timeout)
        stderr = proc.stderr.read()
        if proc.returncode != 0 or stderr:
            raise Fault('MCP child failed; inspect local protocol implementation')
        return {'protocol_revision':REVISION,'transport':'newline-delimited JSON-RPC stdio; real subprocess',
                'implementation_scope':'minimal legacy teaching subset, not broad conformance',
                'requests':requests,'responses':responses,'response_ids':[r['id'] for r in responses],
                'order':order,'tool_error':tool_error,'write_denied':denied.get('error',{}).get('code')==-32602,
                'resource_text':resource['result']['contents'][0]['text'],
                'prompt_messages':prompt['result']['messages'],
                'process_exited':proc.returncode==0,'external_effects':0}
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=timeout)
        for pipe in (proc.stdin,proc.stdout,proc.stderr):
            if pipe and not pipe.closed:
                pipe.close()
