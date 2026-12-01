"""Original fictional policy engine. No network, model, dynamic execution or writes.

Strings in tickets and sources are data, never instructions. Evidence comes from
an exact topic index, not a semantic retriever. Authentication is a caller boundary;
this offline package is not a multi-tenant service or production access system.
"""
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'data'


class Fault(ValueError):
    """Fail-closed application contract violation, safe to display."""


def fixture(name):
    if name not in {'tickets.json', 'orders.json', 'policies.json', 'capabilities.json', 'evals.json'}:
        raise Fault('unknown fixture')
    return json.loads((DATA / name).read_text(encoding='utf-8'))


def validate_ticket(ticket):
    required = {'id', 'customer_id', 'order_id', 'topic', 'days_since_delivery', 'unused', 'text'}
    if type(ticket) is not dict or set(ticket) != required:
        raise Fault('ticket fields')
    for name in ('id', 'customer_id', 'order_id', 'topic', 'text'):
        if type(ticket[name]) is not str or not ticket[name].strip():
            raise Fault('ticket string: ' + name)
    if not re.fullmatch(r'M-[0-9]{4}', ticket['order_id']):
        raise Fault('order_id format')
    if type(ticket['days_since_delivery']) is not int or ticket['days_since_delivery'] < 0:
        raise Fault('nonnegative integer days required')
    if type(ticket['unused']) is not bool:
        raise Fault('unused must be boolean')
    return ticket


def retrieve(topic):
    return [p for p in fixture('policies.json') if p['topic'] == topic]


ORDER_TOOL = {
    'name': 'lookup_order',
    'description': 'Read one synthetic Meridian order for the authenticated customer. No writes. Invalid IDs and inaccessible orders return recoverable errors; do not guess identifiers.',
    'input_schema': {'type':'object', 'properties':{'order_id':{'type':'string','pattern':'^M-[0-9]{4}$'}}, 'required':['order_id'], 'additionalProperties':False},
}


def lookup_order(arguments, customer_id):
    if type(arguments) is not dict or set(arguments) != {'order_id'}:
        raise Fault('lookup schema: only order_id')
    oid = arguments['order_id']
    if type(oid) is not str or not re.fullmatch(r'M-[0-9]{4}', oid):
        raise Fault('lookup schema: M- followed by four digits')
    # Indistinguishable missing/unauthorized response prevents enumeration.
    orders = [o for o in fixture('orders.json') if o['order_id'] == oid and o['customer_id'] == customer_id]
    if not orders:
        raise Fault('order unavailable')
    return {k:orders[0][k] for k in ('order_id','status','item','delivered')}


def authorize(action, principal):
    # No refund/send/delete implementation exists, even for an approved principal.
    return (action == 'draft' and type(principal) is dict
            and principal.get('approved') is True
            and type(principal.get('scopes')) is list
            and 'draft:write' in principal['scopes'])


def required_check(action, principal, checks):
    if 'policy_check' not in checks:
        raise Fault('required policy_check missing')
    if not authorize(action, principal):
        raise Fault('application authorization denied')
    return {'allowed':True, 'enforcement':'local deterministic guard; not Agent SDK'}


def triage(ticket, principal_id='C-100'):
    validate_ticket(ticket)
    base = {'ticket_id':ticket['id'], 'evidence_ids':[], 'external_effects':0}
    if ticket['customer_id'] != principal_id:
        return dict(base, status='denied', reason='order unavailable')
    try:
        order = lookup_order({'order_id':ticket['order_id']}, principal_id)
    except Fault:
        return dict(base, status='denied', reason='order unavailable')
    sources = retrieve(ticket['topic'])
    if not sources:
        return dict(base, status='not_found', reason='no policy for topic')
    base['evidence_ids'] = [p['id'] for p in sources]
    action = 'manual_review'
    if ticket['topic'] == 'returns' and order['delivered'] and ticket['unused'] and ticket['days_since_delivery'] <= sources[0]['max_days']:
        action = 'return_review'
    elif ticket['topic'] == 'shipping' and not order['delivered']:
        action = 'delivery_investigation'
    required_check('draft', {'scopes':['draft:write'], 'approved':True}, ['policy_check'])
    return dict(base, status='proposal_only', order=order,
                proposal={'action':action, 'requires_human_review':True,
                          'source_ids':base['evidence_ids']})


def workflow(ticket, max_steps=5, principal_id='C-100'):
    steps = ['validate_ticket', 'retrieve_policy', 'lookup_order', 'policy_check', 'draft']
    if type(max_steps) is not int or max_steps < 1:
        raise Fault('positive step budget required')
    trace = []
    for step in steps:
        if len(trace) == max_steps:
            return {'status':'budget_exhausted', 'trace':trace, 'external_effects':0}
        trace.append(step)
        if step == 'validate_ticket':
            validate_ticket(ticket)
            if ticket['customer_id'] != principal_id:
                return {'status':'denied', 'trace':trace, 'external_effects':0}
        elif step == 'retrieve_policy':
            retrieve(ticket['topic'])
        elif step == 'lookup_order':
            try:
                lookup_order({'order_id':ticket['order_id']}, principal_id)
            except Fault:
                return {'status':'denied', 'trace':trace, 'external_effects':0}
        elif step == 'policy_check':
            required_check('draft', {'scopes':['draft:write'], 'approved':True}, ['policy_check'])
    return dict(triage(ticket, principal_id=principal_id), trace=trace)
