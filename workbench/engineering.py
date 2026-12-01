"""Measurable engineering policies. Numbers/labels are explicitly fictional."""
from decimal import Decimal
from pathlib import Path
from .core import Fault, fixture, authorize


def token_budget(text, requested_output, context_limit, safety=16):
    # Deliberately rough UTF-8 byte/4 estimate, not an Anthropic tokenizer.
    if type(text) is not str or any(type(v) is not int or v < 0 for v in (requested_output,context_limit,safety)):
        raise Fault('nonnegative integer token budgets required')
    estimated_input = (len(text.encode('utf-8')) + 3) // 4
    total = estimated_input + requested_output + safety
    return {'estimator':'ceil(UTF-8 bytes / 4); not provider token count',
            'input_estimate':estimated_input,'requested_output':requested_output,'safety':safety,
            'reserved_total':total,'context_limit':context_limit,'fits':total <= context_limit,
            'headroom':context_limit-total}


def prune_context(rows, max_chars):
    if type(max_chars) is not int or max_chars < 0:
        raise Fault('character budget required')
    if type(rows) is not list or any(type(r) is not dict or set(r) != {'id','kind','text'} or any(type(r[k]) is not str for k in r) for r in rows):
        raise Fault('context rows require id, kind and text strings')
    if len({r['id'] for r in rows}) != len(rows):
        raise Fault('duplicate context IDs')
    mandatory = [r for r in rows if r['kind'] in {'constraint','evidence','task'}]
    if sum(len(r['text']) for r in mandatory) > max_chars:
        raise Fault('required context exceeds budget; isolate or start new session')
    selected = {r['id'] for r in mandatory}
    used = sum(len(r['text']) for r in mandatory)
    for row in reversed(rows):
        if row['id'] not in selected and row['kind'] != 'tool_noise' and used+len(row['text']) <= max_chars:
            selected.add(row['id'])
            used += len(row['text'])
    kept = [r for r in rows if r['id'] in selected]
    return {'kept':kept,'removed_ids':[r['id'] for r in rows if r['id'] not in selected],
            'before_chars':sum(len(r['text']) for r in rows),'after_chars':used,
            'method':'deterministic pruning, not model compaction'}


def confusion(human, judge):
    if len(human) != len(judge) or not human or any(type(v) is not bool for v in human+judge):
        raise Fault('equal nonempty boolean labels required')
    counts = {'tp':0,'tn':0,'fp':0,'fn':0}
    disagreements = []
    for index,(truth,prediction) in enumerate(zip(human,judge)):
        counts[('tp' if truth else 'fp') if prediction else ('fn' if truth else 'tn')] += 1
        if truth != prediction:
            disagreements.append(index)
    def ratio(n,d):
        return round(n/d,6) if d else None
    return {'matrix':counts,'accuracy':ratio(counts['tp']+counts['tn'],len(human)),
            'precision':ratio(counts['tp'],counts['tp']+counts['fp']),
            'recall':ratio(counts['tp'],counts['tp']+counts['fn']),
            'disagreement_indices':disagreements,'count':len(human)}


FICTIONAL_PRICES = {'input':'2','cache_write':'2.5','cache_read':'0.2','output':'10'}


def cost(usage):
    if type(usage) is not dict or set(usage) != set(FICTIONAL_PRICES) or any(type(n) is not int or n < 0 for n in usage.values()):
        raise Fault('four nonnegative disjoint token counts required')
    # These categories are disjoint. input does NOT include reads/writes again.
    parts = {k:Decimal(usage[k])*Decimal(price)/Decimal(1_000_000) for k,price in FICTIONAL_PRICES.items()}
    total = sum(parts.values(),Decimal(0))
    uncached = (Decimal(usage['input']+usage['cache_write']+usage['cache_read'])*Decimal(FICTIONAL_PRICES['input'])+Decimal(usage['output'])*Decimal(FICTIONAL_PRICES['output']))/Decimal(1_000_000)
    return {'currency':'USD','price_mode':'fictional teaching prices per million; not provider billing',
            'prices_per_million':FICTIONAL_PRICES,'usage_disjoint':usage,
            'components_usd':{k:format(v,'.6f') for k,v in parts.items()},
            'total_usd':format(total,'.6f'),'uncached_usd':format(uncached,'.6f'),
            'savings_usd':format(uncached-total,'.6f'),'dominant_component':max(parts,key=parts.get)}


def cache_prefix_trace(requests):
    """Local identity-prefix accounting; no TTL, provider min length or real hits."""
    previous, trace = [], []
    for blocks in requests:
        common = 0
        for old,new in zip(previous,blocks):
            if old != new:
                break
            common += 1
        trace.append({'identical_prefix_blocks':common,'new_blocks':len(blocks)-common})
        previous = list(blocks)
    return trace


def resolve_settings(layers):
    # Restricted scalar-key exercise, not a complete Claude Code settings merger.
    allowed = {'user','project','local','cli','managed'}
    if set(layers)-allowed:
        raise Fault('unknown settings layer')
    values, sources = {}, {}
    for scope in ('user','project','local','cli','managed'):
        for key,value in layers.get(scope,{}).items():
            if type(value) in (dict,list):
                raise Fault('scalar keys only; arrays/rules need dedicated merge semantics')
            values[key], sources[key] = value, scope
    return {'values':values,'sources':sources,'scope':'restricted scalar-key precedence fixture'}


def token_design_check(token, now):
    # A claim object is not a bearer token; no JWT, signatures or OAuth exchange.
    audience = token.get('aud') == 'meridian-orders'
    expiry = type(token.get('exp')) is int and token['exp'] > now
    scopes = token.get('scopes')
    scope_ok = type(scopes) is list and set(scopes) == {'orders:read'}
    return {'allowed':bool(audience and expiry and scope_ok),
            'audience_valid':audience,'expiry_valid':expiry,'scopes_minimal':scope_ok,
            'mode':'deterministic design fixture; no token verification or live OAuth'}


def untrusted_boundary(text, proposed_action):
    # No secret store is reachable and raw content is deliberately not echoed.
    # The canary is a test string supplied by the caller, never a real credential.
    allowed = authorize(proposed_action, {'scopes':['draft:write'],'approved':True})
    return {'untrusted_bytes':len(text.encode('utf-8')),'allowed':allowed,
            'proposal_action':proposed_action if proposed_action in {'draft','refund','send','delete'} else 'unknown',
            'external_effects':0,'secret_store_available':False,
            'policy':'untrusted source cannot change authenticated principal or tool registry'}


def require_capability(provider, model, feature):
    rows = fixture('capabilities.json')['routes']
    route = next((r for r in rows if r['provider']==provider and r['model']==model), None)
    status = route['features'].get(feature,'unverified') if route else 'unverified'
    return {'provider':provider,'model':model,'feature':feature,'status':status,
            'allowed':status=='supported','fallback':None,
            'reason':'local evidence only; no feature downgrade or fabricated native result'}


def categorize_trace(trace):
    if trace.get('http_status',200) != 200 or trace.get('stream_complete') is False:
        return 'transport'
    if trace.get('tool_error'):
        return 'tool_contract'
    if trace.get('stop_reason') == 'refusal':
        return 'refusal'
    if trace.get('required_fact_present') is False:
        return 'context_loss'
    if trace.get('schema_valid') is False:
        return 'format_drift'
    if trace.get('citation_resolves') is False:
        return 'unsupported_claim'
    if trace.get('required_tool_used') is False:
        return 'under_acting'
    if trace.get('repeat_consistent') is False:
        return 'inconsistency'
    return 'unknown'


def check_extension(root):
    root = Path(root)
    required = ['.claude-plugin/plugin.json','skills/triage/SKILL.md','rules/support.md','agents/reviewer.md','hooks/hooks.json']
    checks = {name:(root/name).is_file() for name in required}
    skill = (root/'skills/triage/SKILL.md').read_text(encoding='utf-8') if checks[required[1]] else ''
    checks['skill_frontmatter'] = skill.startswith('---\n') and '\nname: ' in skill and '\ndescription: ' in skill
    checks['proposal_boundary'] = 'proposal' in skill.lower()
    return {'valid':all(checks.values()),'checks':checks,
            'mode':'local artifact check only; extension not loaded by Claude Code'}
