"""Optional extension command hook: deny every tool, never run payloads.

Local guard contract is tested; Claude Code installation/loading is unverified.
Run with a bounded JSON object on stdin. Prompt instructions cannot override it.
"""
import json
import sys


def main():
    raw=sys.stdin.read(65537)
    try:
        payload=json.loads(raw) if len(raw)<=65536 else None
    except (ValueError,TypeError):
        payload=None
    reason='Meridian review-only extension has no executable tools'
    if type(payload) is not dict:
        reason='Invalid hook input; fail closed'
    print(json.dumps({'hookSpecificOutput':{'hookEventName':'PreToolUse','permissionDecision':'deny','permissionDecisionReason':reason}}))


if __name__=='__main__':
    main()
