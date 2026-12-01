"""Restricted legacy MCP JSON-RPC envelopes; no broad compliance claim."""
from .core import Fault

REVISION = '2025-11-25'


def validate_rpc(obj):
    if type(obj) is not dict or obj.get('jsonrpc') != '2.0':
        raise Fault('JSON-RPC object required; no batches')
    # A server cannot recover an ID for parse/invalid-request errors. Null is
    # valid only on a typed error response, never on requests or success.
    null_error = ('method' not in obj and 'result' not in obj and 'error' in obj
                  and obj.get('id',False) is None)
    if 'id' in obj and not null_error and (type(obj['id']) not in (int,str) or obj['id'] == ''):
        raise Fault('ID must be integer or nonempty string except null error responses')
    if 'error' in obj:
        detail = obj['error']
        if (type(detail) is not dict or type(detail.get('code')) is not int
                or type(detail.get('message')) is not str):
            raise Fault('error response requires integer code and string message')
    if 'method' in obj:
        if type(obj['method']) is not str or not obj['method'] or 'result' in obj or 'error' in obj:
            raise Fault('invalid method envelope')
        if 'params' in obj and type(obj['params']) is not dict:
            raise Fault('object params required in this subset')
        return 'request' if 'id' in obj else 'notification'
    if 'id' not in obj or ('result' in obj) == ('error' in obj):
        raise Fault('response needs ID and exactly result or error')
    return 'response'
