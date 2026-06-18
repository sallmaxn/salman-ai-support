"""
Unit tests for Customer Support AI System.
Run with: python tests/test_support_bot.py
"""

import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from support_bot import CustomerSupportBot, IntentClassifier, Intent, Priority


class TestIntentClassifier(unittest.TestCase):

    def setUp(self):
        self.classifier = IntentClassifier()

    def test_refund_intent(self):
        self.assertEqual(self.classifier.classify("I want a refund please"), Intent.REFUND)

    def test_order_status_intent(self):
        self.assertEqual(self.classifier.classify("Where is my order?"), Intent.ORDER_STATUS)

    def test_technical_intent(self):
        self.assertEqual(self.classifier.classify("The app is not working"), Intent.TECHNICAL)

    def test_billing_intent(self):
        self.assertEqual(self.classifier.classify("I have a billing issue"), Intent.BILLING)

    def test_complaint_intent(self):
        self.assertEqual(self.classifier.classify("This is terrible service"), Intent.COMPLAINT)

    def test_escalate_intent(self):
        self.assertEqual(self.classifier.classify("I want to speak to a human"), Intent.ESCALATE)

    def test_greeting_intent(self):
        self.assertEqual(self.classifier.classify("Hello there"), Intent.GREETING)

    def test_goodbye_intent(self):
        self.assertEqual(self.classifier.classify("Thank you bye"), Intent.GOODBYE)

    def test_unknown_intent(self):
        self.assertEqual(self.classifier.classify("xyzabc123"), Intent.UNKNOWN)

    def test_urgent_priority(self):
        priority = self.classifier.get_priority(Intent.GENERAL, "I need help urgently!")
        self.assertEqual(priority, Priority.URGENT)

    def test_high_priority_complaint(self):
        priority = self.classifier.get_priority(Intent.COMPLAINT, "I am angry")
        self.assertEqual(priority, Priority.HIGH)


class TestCustomerSupportBot(unittest.TestCase):

    def setUp(self):
        self.bot = CustomerSupportBot()
        self.session_id = "test-session-001"
        self.bot.start_session(self.session_id)

    def test_session_created(self):
        session = self.bot.get_session(self.session_id)
        self.assertIsNotNone(session)
        self.assertEqual(session.session_id, self.session_id)

    def test_process_message_returns_response(self):
        result = self.bot.process_message(self.session_id, "Hello")
        self.assertIn('response', result)
        self.assertIn('intent', result)
        self.assertIn('ticket_id', result)
        self.assertTrue(len(result['response']) > 0)

    def test_refund_message_classified_correctly(self):
        result = self.bot.process_message(self.session_id, "I need a refund")
        self.assertEqual(result['intent'], 'refund')

    def test_escalation_triggered(self):
        result = self.bot.process_message(self.session_id, "I want to speak to a human agent")
        self.assertTrue(result['escalated'])

    def test_ticket_id_generated(self):
        result = self.bot.process_message(self.session_id, "Hello")
        self.assertTrue(result['ticket_id'].startswith('TKT-'))

    def test_messages_logged_in_session(self):
        self.bot.process_message(self.session_id, "Where is my order?")
        session = self.bot.get_session(self.session_id)
        self.assertEqual(len(session.messages), 2)  # user + assistant

    def test_analytics_after_messages(self):
        self.bot.process_message(self.session_id, "I need a refund")
        self.bot.process_message(self.session_id, "Track my order")
        analytics = self.bot.get_analytics()
        self.assertEqual(analytics['total_tickets'], 2)

    def test_auto_session_creation(self):
        result = self.bot.process_message("new-session-xyz", "Hello")
        self.assertIsNotNone(result)
        self.assertIn('response', result)


if __name__ == '__main__':
    unittest.main(verbosity=2)
