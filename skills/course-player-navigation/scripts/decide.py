"""Read a normalized player observation on stdin. Never performs browser actions."""
import json
import sys

FLAGS = set('identity_verified record_complete login dialog attestation question answered finished exit_available reveal_pending media_required playing time_gate next_enabled'.split())

def decide(s):
    if not isinstance(s, dict) or set(s) - FLAGS - {'unchanged'}:
        raise ValueError('expected an object with known observation fields')
    if any(type(s[k]) is not bool for k in FLAGS & s.keys()):
        raise ValueError('observation flags must be booleans')
    n = s.get('unchanged', 0)
    if type(n) is not int or n < 0:
        raise ValueError('unchanged must be a nonnegative integer')
    f = s.get
    if f('login'): return 'secure-sign-in'
    if not f('identity_verified'): return 'verify-enrollment'
    if f('record_complete'): return 'report-completed'
    if f('attestation'): return 'learner-attestation'
    if n >= 2: return 'diagnose-no-change'
    if f('dialog'): return 'inspect-dialog'
    if f('question') and not f('answered'): return 'learner-choice'
    if f('finished'): return 'use-visible-exit' if f('exit_available') else 'verify-record'
    if f('reveal_pending'): return 'open-required-item'
    if f('media_required'): return 'wait-for-media' if f('playing') else 'use-play-control'
    if f('time_gate'): return 'wait-for-unlock'
    return 'advance-once' if f('next_enabled') else 'inspect-blocker'

if __name__ == '__main__':
    try:
        print(json.dumps({'action': decide(json.load(sys.stdin))}))
    except (ValueError, TypeError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(2)
