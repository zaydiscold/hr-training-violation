import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / 'skills/course-player-navigation/scripts/decide.py'
spec = importlib.util.spec_from_file_location('decide', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class Decisions(unittest.TestCase):
    def test_decisions(self):
        cases = [({}, 'inspect-blocker'), ({'identity_verified': False}, 'verify-enrollment'),
                 ({'login': True}, 'secure-sign-in'), ({'record_complete': True}, 'report-completed'),
                 ({'dialog': True, 'next_enabled': True}, 'inspect-dialog'),
                 ({'attestation': True, 'dialog': True}, 'learner-attestation'),
                 ({'question': True, 'next_enabled': True}, 'learner-choice'),
                 ({'question': True, 'answered': True, 'next_enabled': True}, 'advance-once'),
                 ({'unchanged': 2, 'next_enabled': True}, 'diagnose-no-change'),
                 ({'finished': True}, 'verify-record'),
                 ({'finished': True, 'exit_available': True}, 'use-visible-exit'),
                 ({'next_enabled': True, 'reveal_pending': True}, 'open-required-item'),
                 ({'media_required': True}, 'use-play-control'),
                 ({'media_required': True, 'playing': True}, 'wait-for-media'),
                 ({'time_gate': True}, 'wait-for-unlock')]
        for observation, expected in cases:
            with self.subTest(observation=observation):
                self.assertEqual(module.decide(dict({'identity_verified': True}, **observation)), expected)

    def test_invalid(self):
        for bad in [None, [], {'next_enabled':'false'}, {'unchanged':True}, {'unchanged':-1}, {'unrecognized':1}]:
            with self.subTest(bad=bad), self.assertRaises(ValueError): module.decide(bad)

if __name__ == '__main__': unittest.main()
