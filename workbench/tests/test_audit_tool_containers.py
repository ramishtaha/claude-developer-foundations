"""WB-03: malformed envelopes reject before .get or tool execution."""
import unittest
from workbench.integration import tool_loop


class AuditToolContainerTests(unittest.TestCase):
    def test_exact_audit_numeric_call_is_controlled_invalid_turn(self):
        result=tool_loop([{'calls':[7]}],'C-100')
        self.assertEqual('invalid_turn',result['status'])
        self.assertEqual([],result['results'])
        self.assertEqual(0,result['external_effects'])

    def test_nonobject_turn_and_calls_reject_consistently(self):
        for turns in ([7],[None],[[]],[{'calls':[None]}],[{'calls':['bad']}],[{'calls':7}]):
            with self.subTest(turns=turns):
                self.assertEqual('invalid_turn',tool_loop(turns,'C-100')['status'])

    def test_nonlist_schedule_and_ambiguous_finish_reject(self):
        for turns in (None,7,{},'bad',[{'finish':True,'calls':[7]}]):
            with self.subTest(turns=turns):
                self.assertEqual('invalid_turn',tool_loop(turns,'C-100')['status'])

if __name__=='__main__':
    unittest.main()
