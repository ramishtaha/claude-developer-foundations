"""Defensive application integration primitives, not API compatibility claims."""
import codecs
import json
from .core import Fault, lookup_order


def strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise Fault('duplicate JSON key')
            result[key] = value
        return result
    try:
        return json.loads(raw, object_pairs_hook=pairs,
                          parse_constant=lambda value: (_ for _ in ()).throw(Fault('nonfinite JSON')))
    except (ValueError, TypeError) as exc:
        raise Fault('invalid JSON: ' + str(exc)) from exc


def parse_triage(raw, stop_reason='end_turn'):
    if stop_reason != 'end_turn':
        raise Fault('unusable stop_reason: ' + str(stop_reason))
    obj = strict_json(raw)
    if type(obj) is not dict or set(obj) != {'ticket_id','decision','source_ids'}:
        raise Fault('triage fields')
    if type(obj['ticket_id']) is not str or not obj['ticket_id'].strip():
        raise Fault('ticket_id string required')
    if type(obj['decision']) is not str or obj['decision'] not in {'review','deny','not_found'}:
        raise Fault('decision enum')
    if type(obj['source_ids']) is not list or any(type(s) is not str or not s for s in obj['source_ids']):
        raise Fault('source_ids strings required')
    if len(set(obj['source_ids'])) != len(obj['source_ids']):
        raise Fault('duplicate source IDs')
    if obj['decision'] == 'not_found' and obj['source_ids']:
        raise Fault('not_found cannot invent evidence')
    return obj


def validate_messages(messages):
    """Validate the course's restricted text/tool transcript, not all native blocks."""
    if type(messages) is not list or not messages or type(messages[0]) is not dict or messages[0].get('role') != 'user':
        raise Fault('history must begin with user')
    pending, seen = set(), set()
    for message in messages:
        if type(message) is not dict or set(message) != {'role','content'} or message['role'] not in {'user','assistant'}:
            raise Fault('message shape; system belongs at top level')
        role, content = message['role'], message['content']
        if type(content) is str:
            if pending or not content:
                raise Fault('pending tool results or empty text')
            continue
        if type(content) is not list or not content:
            raise Fault('content blocks required')
        resolved, new_calls = set(), set()
        for block in content:
            if type(block) is not dict:
                raise Fault('block object required')
            kind = block.get('type')
            if kind == 'tool_use' and role == 'assistant':
                identifier = block.get('id')
                if type(identifier) is not str or not identifier or identifier in seen or identifier in new_calls or pending:
                    raise Fault('duplicate ID or unresolved call')
                if type(block.get('name')) is not str or type(block.get('input')) is not dict:
                    raise Fault('tool_use shape')
                new_calls.add(identifier)
            elif kind == 'tool_result' and role == 'user':
                identifier = block.get('tool_use_id')
                if identifier not in pending or identifier in resolved:
                    raise Fault('orphan or duplicate tool_result')
                resolved.add(identifier)
            elif kind == 'text' and type(block.get('text')) is str:
                if pending and not resolved:
                    raise Fault('tool_result must precede text')
            else:
                raise Fault('unsupported block or role')
        if pending and resolved != pending:
            raise Fault('all pending calls need results in next turn')
        pending = new_calls
        seen.update(new_calls)
    if pending:
        raise Fault('history ends with unresolved calls')
    return {'valid':True,'turns':len(messages),'tool_ids':sorted(seen)}


def sse_events(chunks):
    """Incremental UTF-8 + SSE line framing; handles CRLF and multi-data fields."""
    decoder = codecs.getincrementaldecoder('utf-8')('strict')
    buffer, data, event = '', [], None
    try:
        for chunk in chunks:
            if type(chunk) is not bytes:
                raise Fault('stream chunks must be bytes')
            buffer += decoder.decode(chunk)
            if len(buffer) > 1_000_000:
                raise Fault('SSE line too large')
            while '\n' in buffer:
                line, buffer = buffer.split('\n',1)
                line = line.removesuffix('\r')
                if not line:
                    if data:
                        payload = strict_json('\n'.join(data))
                        if type(payload) is not dict or type(payload.get('type')) is not str:
                            raise Fault('event object required')
                        if event and event != payload['type']:
                            raise Fault('event name mismatch')
                        yield payload
                    data, event = [], None
                elif line.startswith(':'):
                    continue
                else:
                    field, _, value = line.partition(':')
                    value = value[1:] if value.startswith(' ') else value
                    if field == 'data':
                        data.append(value)
                        if sum(map(len,data)) > 1_000_000:
                            raise Fault('SSE event too large')
                    elif field == 'event':
                        event = value
        buffer += decoder.decode(b'', final=True)
    except UnicodeError as exc:
        raise Fault('invalid stream UTF-8') from exc
    if buffer or data:
        raise Fault('unterminated SSE frame')


def parse_stream(chunks):
    """Restricted typed state machine: no success after malformed/terminal data."""
    blocks, active, fragments, tool_ids = {}, set(), {}, set()
    started, finished, reason, output_tokens = False, False, None, 0
    for event in sse_events(chunks):
        kind = event['type']
        if finished:
            raise Fault('event after message_stop')
        if kind == 'error':
            detail = event.get('error')
            if type(detail) is not dict or type(detail.get('type')) is not str:
                raise Fault('malformed stream error object')
            raise Fault('stream error: ' + detail['type'])
        if kind == 'ping':
            continue
        if kind == 'message_start':
            if started:
                raise Fault('duplicate message_start')
            if 'message' in event and type(event['message']) is not dict:
                raise Fault('message_start message object required')
            started = True
            continue
        if not started:
            raise Fault('missing message_start')
        if kind in {'content_block_start','content_block_delta','content_block_stop'}:
            if reason is not None:
                raise Fault('content event after terminal reason')
            index = event.get('index')
            # bool == 0/1 in Python: validate before dictionary/set membership.
            if type(index) is not int or index < 0:
                raise Fault('block index must be nonnegative integer')
        if kind == 'content_block_start':
            block = event.get('content_block')
            if index in blocks or type(block) is not dict:
                raise Fault('invalid block start')
            block_kind = block.get('type')
            if type(block_kind) is not str or block_kind not in {'text','tool_use'}:
                raise Fault('unsupported block type in teaching parser')
            if block_kind == 'text':
                if type(block.get('text')) is not str:
                    raise Fault('text start string required')
            else:
                identifier, name = block.get('id'), block.get('name')
                if (type(identifier) is not str or not identifier.strip()
                        or identifier in tool_ids or type(name) is not str or not name.strip()
                        or type(block.get('input')) is not dict):
                    raise Fault('tool start requires unique ID, name and object input')
                tool_ids.add(identifier)
            blocks[index] = dict(block)
            fragments[index] = ''
            active.add(index)
        elif kind == 'content_block_delta':
            if index not in active:
                raise Fault('delta for inactive block')
            delta = event.get('delta')
            if type(delta) is not dict:
                raise Fault('content delta object required')
            if delta.get('type') == 'text_delta' and blocks[index]['type'] == 'text':
                if type(delta.get('text')) is not str:
                    raise Fault('text delta string required')
                blocks[index]['text'] += delta['text']
            elif delta.get('type') == 'input_json_delta' and blocks[index]['type'] == 'tool_use':
                if type(delta.get('partial_json')) is not str:
                    raise Fault('JSON fragment string required')
                fragments[index] += delta['partial_json']
            else:
                raise Fault('delta/block mismatch')
        elif kind == 'content_block_stop':
            if index not in active:
                raise Fault('stop for inactive block')
            if blocks[index]['type'] == 'tool_use':
                value = strict_json(fragments[index]) if fragments[index] else blocks[index]['input']
                if type(value) is not dict:
                    raise Fault('tool input must be object')
                blocks[index]['input'] = value
            active.remove(index)
        elif kind == 'message_delta':
            delta, usage = event.get('delta'), event.get('usage',{})
            if type(delta) is not dict or type(usage) is not dict:
                raise Fault('message delta and usage objects required')
            candidate = delta.get('stop_reason')
            if candidate is not None:
                if type(candidate) is not str or candidate not in {'end_turn','tool_use'}:
                    raise Fault('unusable terminal stop reason')
                if active:
                    raise Fault('terminal reason with active content blocks')
                if reason is not None and candidate != reason:
                    raise Fault('conflicting terminal stop reasons')
                reason = candidate
            cumulative = usage.get('output_tokens',output_tokens)
            if type(cumulative) is not int or cumulative < output_tokens:
                raise Fault('usage must be nondecreasing cumulative integer')
            output_tokens = cumulative
        elif kind == 'message_stop':
            if active or reason not in {'end_turn','tool_use'}:
                raise Fault('incomplete or refused/truncated message')
            finished = True
        else:
            raise Fault('unknown event in restricted parser: ' + kind)
    if not finished:
        raise Fault('truncated stream: missing message_stop')
    return {'complete':True,'blocks':[blocks[i] for i in sorted(blocks)],
            'stop_reason':reason,'output_tokens':output_tokens}


def retry_plan(statuses, max_attempts=3, idempotent=True, retry_after=None):
    """Execute a deterministic failure schedule, recording virtual sleeps only."""
    if type(max_attempts) is not int or not 1 <= max_attempts <= 8 or not statuses:
        raise Fault('retry bound 1..8 and nonempty schedule required')
    trace, delays = [], []
    retryable = {429,500,502,503,504,529,'timeout'}
    for index, status in enumerate(statuses[:max_attempts]):
        trace.append({'attempt':index+1,'status':status})
        if status == 200:
            return {'status':'success','attempts':len(trace),'delays':delays,'trace':trace}
        if status not in retryable or not idempotent:
            return {'status':'fatal','attempts':len(trace),'delays':delays,'trace':trace}
        if index+1 < min(max_attempts,len(statuses)):
            delay = min(8, 2 ** index)
            if retry_after is not None:
                if type(retry_after) not in (int,float) or retry_after < 0:
                    raise Fault('invalid retry-after')
                delay = min(8,max(delay,retry_after))
            delays.append(delay)
    return {'status':'exhausted','attempts':len(trace),'delays':delays,'trace':trace}


def ingest(item, tenant, session, now):
    if type(item) is not dict or item.get('tenant') != tenant or item.get('session') != session:
        raise Fault('cross-tenant/session file denied')
    if type(item.get('expires_at')) is not int or item['expires_at'] <= now:
        raise Fault('expired upload')
    if type(item.get('size')) is not int or not 0 < item['size'] <= 1_000_000:
        raise Fault('file size limit')
    mime = item.get('mime')
    if mime not in {'application/pdf','image/png','image/jpeg','text/plain'}:
        raise Fault('unsupported MIME type')
    return {'type':'image' if mime.startswith('image/') else 'document',
            'source':{'type':'fixture','media_type':mime},'session':session}


def tool_loop(turns, customer_id, max_rounds=3):
    """Run authored proposals through real read-only tools, not a mock model."""
    if type(max_rounds) is not int or not 1 <= max_rounds <= 8:
        raise Fault('loop bound 1..8 required')
    results, trace, seen_ids, fingerprints = [], [], set(), set()
    def report(status):
        return {'status':status,'rounds':len(trace),'trace':trace,'results':results,'external_effects':0}
    if type(turns) is not list:
        return report('invalid_turn')
    for turn in turns:
        if len(trace) >= max_rounds:
            return report('budget_exhausted')
        trace.append(turn)
        if type(turn) is not dict:
            return report('invalid_turn')
        if turn.get('finish') is True:
            return report('complete') if set(turn)=={'finish'} else report('invalid_turn')
        calls = turn.get('calls')
        if type(calls) is not list or not 1 <= len(calls) <= 4:
            return report('invalid_turn')
        if any(type(call) is not dict for call in calls):
            return report('invalid_turn')
        for call in calls:
            identifier = call.get('id')
            if type(identifier) is not str or not identifier or identifier in seen_ids:
                return report('invalid_id')
            seen_ids.add(identifier)
            fingerprint = json.dumps([call.get('name'),call.get('input')],sort_keys=True)
            if fingerprint in fingerprints:
                return report('nonprogress')
            fingerprints.add(fingerprint)
            try:
                if call.get('name') != 'lookup_order':
                    raise Fault('tool not allowed')
                value = lookup_order(call.get('input'),customer_id)
                result = {'type':'tool_result','tool_use_id':identifier,'content':value,'is_error':False}
            except Fault as exc:
                result = {'type':'tool_result','tool_use_id':identifier,'content':{'error':str(exc)},'is_error':True}
            results.append(result)
    return report('incomplete')
