"""Local stdio MCP teaching subset, legacy 2025-11-25, read-only synthetic data.

No sockets, OAuth, real identities, runtime code, arbitrary paths or writes.
The synthetic principal is fixed at C-100; clients cannot choose it.
"""
import json
import sys
from .core import Fault, ORDER_TOOL, lookup_order, retrieve
from .integration import strict_json
from .mcp_common import REVISION, validate_rpc


def error(identifier, code, message):
    return {'jsonrpc':'2.0','id':identifier,'error':{'code':code,'message':message}}


class Server:
    def __init__(self):
        self.initialized = False
        self.ready = False
        self.ids = set()

    def handle(self, obj):
        try:
            kind = validate_rpc(obj)
        except Fault:
            return error(None,-32600,'Invalid Request')
        if kind == 'response':
            return error(None,-32600,'Client responses not supported')
        method, params = obj['method'], obj.get('params',{})
        if kind == 'notification':
            if method == 'notifications/initialized' and self.initialized:
                self.ready = True
            return None
        identifier = obj['id']
        if identifier in self.ids:
            return error(identifier,-32600,'Duplicate request ID')
        self.ids.add(identifier)
        def result(value):
            return {'jsonrpc':'2.0','id':identifier,'result':value}
        if method == 'initialize':
            if self.initialized:
                return error(identifier,-32600,'Already initialized')
            if params.get('protocolVersion') != REVISION:
                return error(identifier,-32602,'This teaching subset requires '+REVISION)
            if type(params.get('capabilities')) is not dict or type(params.get('clientInfo')) is not dict:
                return error(identifier,-32602,'Initialization fields required')
            self.initialized = True
            return result({'protocolVersion':REVISION,
                           'capabilities':{'tools':{'listChanged':False},'resources':{'subscribe':False,'listChanged':False},'prompts':{'listChanged':False}},
                           'serverInfo':{'name':'meridian-orders-teaching-subset','version':'1.0.0'}})
        if not self.ready:
            return error(identifier,-32002,'Initialize and notify initialized first')
        if method == 'ping':
            return result({})
        if method == 'tools/list':
            return result({'tools':[{'name':ORDER_TOOL['name'],'description':ORDER_TOOL['description'],
                                     'inputSchema':ORDER_TOOL['input_schema'],
                                     'annotations':{'readOnlyHint':True,'destructiveHint':False,'idempotentHint':True,'openWorldHint':False}}]})
        if method == 'tools/call':
            if params.get('name') != 'lookup_order':
                return error(identifier,-32602,'Unknown tool; writes unavailable')
            try:
                order = lookup_order(params.get('arguments'),'C-100')
                return result({'content':[{'type':'text','text':json.dumps(order,sort_keys=True)}], 'isError':False})
            except Fault as exc:
                return result({'content':[{'type':'text','text':str(exc)}],'isError':True})
        if method == 'resources/list':
            return result({'resources':[{'uri':'meridian://policies/returns','name':'Return policy','mimeType':'text/plain'}]})
        if method == 'resources/read':
            if params.get('uri') != 'meridian://policies/returns':
                return error(identifier,-32602,'Unknown resource')
            return result({'contents':[{'uri':params['uri'],'mimeType':'text/plain','text':retrieve('returns')[0]['text']}]})
        if method == 'prompts/list':
            return result({'prompts':[{'name':'review-return','description':'Prepare a proposal, never send or refund'}]})
        if method == 'prompts/get':
            if params.get('name') != 'review-return':
                return error(identifier,-32602,'Unknown prompt')
            return result({'description':'Read-only proposal review','messages':[{'role':'user','content':{'type':'text','text':'Review a synthetic Meridian return with policy evidence. Prepare a proposal only.'}}]})
        return error(identifier,-32601,'Method not found')


def main():
    server = Server()
    for line in sys.stdin.buffer:
        if len(line) > 65536:
            reply = error(None,-32600,'Frame exceeds teaching limit')
        else:
            try:
                obj = strict_json(line.decode('utf-8'))
                reply = server.handle(obj)
            except (Fault,UnicodeError):
                reply = error(None,-32700,'Parse error')
        if reply is not None:
            sys.stdout.write(json.dumps(reply,sort_keys=True)+'\n')
            sys.stdout.flush()


if __name__ == '__main__':
    main()
