"""Independently authored repair specifications, not derived from solutions.

Return shapes are intentionally small; each pair crosses one binding boundary.
These synthetic protocol inputs are not responses attributed to a model.
"""
import json


def event_wire(events):
    return ''.join('event: '+e['type']+'\ndata: '+json.dumps(e,ensure_ascii=False)+'\n\n' for e in events).encode('utf-8')


def text_stream(parts, finish=True):
    events=[{'type':'message_start'}]
    for index,text in enumerate(parts):
        events.extend([{'type':'content_block_start','index':index,'content_block':{'type':'text','text':''}},
                       {'type':'content_block_delta','index':index,'delta':{'type':'text_delta','text':text}},
                       {'type':'content_block_stop','index':index}])
    if finish:
        events.append({'type':'message_stop'})
    return event_wire(events)


GOOD='{"ticket_id":"X","decision":"review","source_ids":["P1"]}'
STREAM=text_stream(['alpha','βeta'])
CASES={
 'parser':[
    ('valid',{'raw':GOOD,'stop':'end_turn'},True),
    ('truncated-stop',{'raw':GOOD,'stop':'max_tokens'},False),
    ('refusal-stop',{'raw':GOOD,'stop':'refusal'},False),
    ('wrong-type',{'raw':GOOD.replace('"X"','true'),'stop':'end_turn'},False),
    ('extra-field',{'raw':GOOD[:-1]+',"execute":true}','stop':'end_turn'},False),
    ('missing-field',{'raw':'{"ticket_id":"X","decision":"review"}','stop':'end_turn'},False),
    ('duplicate-key',{'raw':GOOD.replace('"decision":"review"','"decision":"review","decision":"deny"'),'stop':'end_turn'},False)],
 'stream':[
    ('single-block',{'chunks':[text_stream(['hello'])]}, {'text':'hello','complete':True}),
    ('multiple-blocks',{'chunks':[STREAM]}, {'text':'alphaβeta','complete':True}),
    ('split-utf8',{'chunks':[STREAM[i:i+1] for i in range(len(STREAM))]}, {'text':'alphaβeta','complete':True}),
    ('missing-message-stop',{'chunks':[text_stream(['partial'],False)]},{'text':'partial','complete':False}),
    ('error-event',{'chunks':[event_wire([{'type':'error'}])]},{'text':'','complete':False})],
 'retry':[
    ('immediate',{'statuses':[200],'cap':3,'safe':True}, {'attempts':1,'delays':[],'status':'success'}),
    ('overload',{'statuses':[529,503,200],'cap':3,'safe':True},{'attempts':3,'delays':[1,2],'status':'success'}),
    ('auth-fatal',{'statuses':[401,200],'cap':3,'safe':True},{'attempts':1,'delays':[],'status':'fatal'}),
    ('unsafe-replay',{'statuses':[503,200],'cap':3,'safe':False},{'attempts':1,'delays':[],'status':'fatal'}),
    ('bounded',{'statuses':[429,429,429,200],'cap':2,'safe':True},{'attempts':2,'delays':[1],'status':'exhausted'})],
 'tools':[
    ('valid',{'order_id':'M-8042'},True),
    ('lowercase',{'order_id':'m-8042'},False),
    ('number',{'order_id':8042},False),
    ('extra-field',{'order_id':'M-8042','customer_id':'C-admin'},False),
    ('trailing-newline',{'order_id':'M-8042\n'},False),
    ('short',{'order_id':'M-842'},False)],
 'loop':[
    ('correlated',{'events':[{'type':'call','id':'a'},{'type':'result','id':'a'},{'type':'finish'}],'cap':5},'complete'),
    ('orphan-result',{'events':[{'type':'result','id':'other'},{'type':'finish'}],'cap':5},'correlation_error'),
    ('premature-finish',{'events':[{'type':'call','id':'a'},{'type':'finish'}],'cap':5},'correlation_error'),
    ('duplicate-id',{'events':[{'type':'call','id':'a'},{'type':'result','id':'a'},{'type':'call','id':'a'}],'cap':5},'duplicate_id'),
    ('budget',{'events':[{'type':'call','id':'a'},{'type':'result','id':'a'},{'type':'finish'}],'cap':2},'budget_exhausted')],
 'context':[
    ('fits',{'rows':[{'id':'c','kind':'constraint','text':'do not send'},{'id':'t','kind':'task','text':'draft'}],'cap':30},['c','t']),
    ('old-constraint',{'rows':[{'id':'c','kind':'constraint','text':'safe'},{'id':'n','kind':'tool_noise','text':'x'*100},{'id':'t','kind':'task','text':'now'}],'cap':10},['c','t']),
    ('evidence-before-noise',{'rows':[{'id':'e','kind':'evidence','text':'30 days'},{'id':'n','kind':'tool_noise','text':'x'*20}],'cap':8},['e']),
    ('required-overflow',{'rows':[{'id':'c','kind':'constraint','text':'never send'}],'cap':3},'overflow')],
 'evals':[
    ('all-correct',{'human':[True,False],'judge':[True,False]},{'tp':1,'tn':1,'fp':0,'fn':0}),
    ('false-positive',{'human':[False,True],'judge':[True,True]},{'tp':1,'tn':0,'fp':1,'fn':0}),
    ('false-negative',{'human':[True,False,True],'judge':[False,False,True]},{'tp':1,'tn':1,'fp':0,'fn':1}),
    ('mixed',{'human':[True,False,True,False],'judge':[False,True,True,False]},{'tp':1,'tn':1,'fp':1,'fn':1})],
 'cost':[
    ('uncached',{'input':1000,'cache_write':0,'cache_read':0,'output':100},'0.003000'),
    ('cache-read',{'input':0,'cache_write':0,'cache_read':1000,'output':100},'0.001200'),
    ('cache-write',{'input':0,'cache_write':1000,'cache_read':0,'output':0},'0.002500'),
    ('mixed',{'input':1000,'cache_write':1000,'cache_read':1000,'output':100},'0.005700')],
 'authorization':[
    ('approved-draft',{'action':'draft','scopes':['draft:write'],'approved':True},True),
    ('unapproved',{'action':'draft','scopes':['draft:write'],'approved':False},False),
    ('wrong-scope',{'action':'draft','scopes':['orders:read'],'approved':True},False),
    ('refund-not-implemented',{'action':'refund','scopes':['draft:write','refund:write'],'approved':True},False),
    ('truthy-not-bool',{'action':'draft','scopes':['draft:write'],'approved':'yes'},False),
    ('wildcard-is-not-explicit',{'action':'draft','scopes':['*'],'approved':True},False)]
}
