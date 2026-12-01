"""Independent acceptance expectations for fictional Meridian support."""
import copy
import unittest


class PipelineTests(unittest.TestCase):
    def test_golden_draft_has_resolvable_evidence_and_no_effect(self):
        from workbench.core import fixture, triage, retrieve
        ticket = fixture('tickets.json')[0]
        result = triage(ticket)
        self.assertEqual('return_review', result['proposal']['action'])
        self.assertEqual(['MER-RET-01'], result['evidence_ids'])
        self.assertEqual('proposal_only', result['status'])
        self.assertEqual(0, result['external_effects'])
        self.assertEqual(result['evidence_ids'], [p['id'] for p in retrieve('returns')])

    def test_ticket_missing_field_and_wrong_owner_fail_closed(self):
        from workbench.core import fixture, triage, validate_ticket, Fault
        ticket = copy.deepcopy(fixture('tickets.json')[0])
        del ticket['customer_id']
        with self.assertRaises(Fault):
            validate_ticket(ticket)
        ticket = copy.deepcopy(fixture('tickets.json')[0])
        ticket['customer_id'] = 'C-OTHER'
        self.assertEqual('denied', triage(ticket)['status'])

    def test_missing_policy_abstains_and_late_return_escalates(self):
        from workbench.core import fixture, triage
        ticket = copy.deepcopy(fixture('tickets.json')[0])
        ticket['topic'] = 'lifetime-warranty'
        self.assertEqual('not_found', triage(ticket)['status'])
        ticket['topic'] = 'returns'
        ticket['days_since_delivery'] = 31
        self.assertEqual('manual_review', triage(ticket)['proposal']['action'])

    def test_tool_schema_is_strict_and_output_minimized(self):
        from workbench.core import lookup_order, Fault
        result = lookup_order({'order_id': 'M-1001'}, 'C-100')
        self.assertEqual({'order_id', 'status', 'item', 'delivered'}, set(result))
        for args in ({'order_id': 1001}, {'order_id': 'm-1001'}, {'order_id':'M-1001','admin':True}):
            with self.subTest(args=args), self.assertRaises(Fault):
                lookup_order(args, 'C-100')
        with self.assertRaises(Fault):
            lookup_order({'order_id':'M-1001'}, 'C-200')

    def test_authorization_cannot_be_created_by_ticket_text(self):
        from workbench.core import authorize
        self.assertFalse(authorize('refund', {'scopes':['orders:read'], 'approved': True}))
        self.assertFalse(authorize('draft', {'scopes':['draft:write'], 'approved': 'yes'}))
        self.assertTrue(authorize('draft', {'scopes':['draft:write'], 'approved': True}))

    def test_workflow_has_binding_step_limit(self):
        from workbench.core import fixture, workflow
        self.assertEqual('proposal_only', workflow(fixture('tickets.json')[0], 5)['status'])
        self.assertEqual('budget_exhausted', workflow(fixture('tickets.json')[0], 2)['status'])


if __name__ == '__main__':
    unittest.main()
