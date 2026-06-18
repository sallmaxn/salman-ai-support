"""
Customer Support AI System - Core Engine
Author: Salman Paris
Description: AI-powered customer support chatbot that handles
             common queries, classifies intent, and escalates
             complex issues to human agents.
"""

import json
import re
from datetime import datetime
from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum


# ──────────────────────────────────────────────
# Enums & Data Models
# ──────────────────────────────────────────────

class Intent(Enum):
    REFUND          = "refund"
    ORDER_STATUS    = "order_status"
    TECHNICAL       = "technical_support"
    BILLING         = "billing"
    GENERAL         = "general_inquiry"
    COMPLAINT       = "complaint"
    ESCALATE        = "escalate"
    GREETING        = "greeting"
    GOODBYE         = "goodbye"
    UNKNOWN         = "unknown"


class Priority(Enum):
    LOW    = "low"
    MEDIUM = "medium"
    HIGH   = "high"
    URGENT = "urgent"


@dataclass
class Message:
    role: str        # 'user' or 'assistant'
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    intent: Optional[Intent] = None


@dataclass
class Ticket:
    ticket_id: str
    user_message: str
    intent: Intent
    priority: Priority
    response: str
    escalated: bool = False
    created_at: datetime = field(default_factory=datetime.now)


@dataclass
class ConversationSession:
    session_id: str
    messages: List[Message] = field(default_factory=list)
    tickets: List[Ticket] = field(default_factory=list)
    escalated: bool = False
    created_at: datetime = field(default_factory=datetime.now)


# ──────────────────────────────────────────────
# Intent Classifier
# ──────────────────────────────────────────────

class IntentClassifier:
    """Rule-based intent classifier using keyword matching."""

    PATTERNS = {
        Intent.REFUND: [
            'refund', 'money back', 'return', 'cancel order',
            'get my money', 'reimbursement', 'charge back'
        ],
        Intent.ORDER_STATUS: [
            'order status', 'where is my order', 'track',
            'delivery', 'shipping', 'when will', 'dispatch',
            'package', 'arrived', 'not delivered'
        ],
        Intent.TECHNICAL: [
            'not working', 'error', 'bug', 'crash', 'broken',
            'issue', 'problem', 'cant login', "can't login",
            'password', 'reset', 'technical', 'fix'
        ],
        Intent.BILLING: [
            'billing', 'bill', 'invoice', 'charge', 'payment', 'subscription',
            'price', 'cost', 'overcharged', 'duplicate charge'
        ],
        Intent.COMPLAINT: [
            'complaint', 'unhappy', 'disappointed', 'terrible',
            'worst', 'awful', 'unacceptable', 'frustrated', 'angry'
        ],
        Intent.ESCALATE: [
            'speak to human', 'talk to agent', 'real person',
            'manager', 'supervisor', 'escalate', 'human support',
            'speak to a human', 'human agent', 'human'
        ],
        Intent.GREETING: [
            'hello', 'hi', 'hey', 'good morning', 'good afternoon',
            'good evening', 'greetings', 'howdy'
        ],
        Intent.GOODBYE: [
            'bye', 'goodbye', 'thank you', 'thanks', 'that helps',
            'solved', 'all good', 'see you'
        ],
    }

    def classify(self, text: str) -> Intent:
        text_lower = text.lower()
        scores = {intent: 0 for intent in Intent}

        for intent, keywords in self.PATTERNS.items():
            for keyword in keywords:
                if keyword in text_lower:
                    scores[intent] += 1

        best = max(scores, key=scores.get)
        return best if scores[best] > 0 else Intent.UNKNOWN

    def get_priority(self, intent: Intent, text: str) -> Priority:
        text_lower = text.lower()
        urgent_words = ['urgent', 'asap', 'immediately', 'emergency', 'critical']

        if any(w in text_lower for w in urgent_words):
            return Priority.URGENT
        if intent in (Intent.COMPLAINT, Intent.ESCALATE):
            return Priority.HIGH
        if intent in (Intent.REFUND, Intent.BILLING):
            return Priority.MEDIUM
        return Priority.LOW


# ──────────────────────────────────────────────
# Response Generator
# ──────────────────────────────────────────────

class ResponseGenerator:
    """Generates contextual responses based on intent."""

    RESPONSES = {
        Intent.GREETING: [
            "Hello! Welcome to customer support. How can I help you today?",
            "Hi there! I'm your AI support assistant. What can I do for you?",
        ],
        Intent.GOODBYE: [
            "Thank you for contacting us! Have a great day! 😊",
            "Glad I could help! Don't hesitate to reach out again. Goodbye!",
        ],
        Intent.REFUND: [
            """I understand you'd like a refund. Here's what you need to know:

📋 **Refund Policy:**
- Refunds are processed within 5-7 business days
- Original payment method will be credited
- You'll receive a confirmation email once processed

To process your refund, I'll need:
1. Your order number
2. Reason for refund
3. Email address used for purchase

Please provide these details and I'll initiate the process right away!""",
        ],
        Intent.ORDER_STATUS: [
            """I'll help you track your order! 📦

To check your order status, please provide:
- Your **order number** (starts with #)
- Or the **email address** used during checkout

Once I have that, I can give you real-time updates on your delivery!

**Tip:** You can also track directly at: track.ourstore.com""",
        ],
        Intent.TECHNICAL: [
            """I'm sorry you're experiencing technical issues! Let me help. 🔧

**Quick fixes to try first:**
1. Clear your browser cache and cookies
2. Try a different browser or incognito mode
3. Check your internet connection
4. Restart the application

**Still not working?** Please tell me:
- What device/browser you're using
- What exactly happens when the error occurs
- Any error message you see

I'll escalate to our technical team if needed!""",
        ],
        Intent.BILLING: [
            """I understand you have a billing concern. Let me help resolve this! 💳

**Common billing issues we handle:**
- Incorrect charges
- Duplicate payments
- Subscription questions
- Invoice requests

Please share your:
- Account email
- Transaction date
- Amount in question

Our billing team will review and respond within 24 hours.""",
        ],
        Intent.COMPLAINT: [
            """I sincerely apologize for the experience you've had. 😔

Your feedback is extremely important to us, and I want to make this right.

Could you please tell me more about what happened? I'm going to:
1. Log this as a high-priority complaint
2. Escalate it to our customer experience team
3. Ensure you receive a follow-up within 2 hours

We value your business and will do everything to resolve this.""",
        ],
        Intent.ESCALATE: [
            """Of course! I'll connect you with a human agent right away. 👤

**You're being escalated to our support team.**

⏱️ Estimated wait time: 3-5 minutes

While you wait, your conversation history has been shared with the agent so you won't need to repeat yourself.

**Reference number:** ESC-{ticket_id}

Is there anything else I can note for the agent?""",
        ],
        Intent.GENERAL: [
            """Thank you for reaching out! I'm here to help. 😊

I can assist you with:
- 📦 Order tracking & status
- 💰 Refunds & returns
- 🔧 Technical support
- 💳 Billing & payments
- 📝 General inquiries

What would you like help with today?""",
        ],
        Intent.UNKNOWN: [
            """I want to make sure I help you correctly. Could you please rephrase your question?

Or you can choose from these common topics:
- Order Status
- Refunds
- Technical Support
- Billing
- Speak to an agent

What best describes your issue?""",
        ],
    }

    def generate(self, intent: Intent, ticket_id: str = "") -> str:
        responses = self.RESPONSES.get(intent, self.RESPONSES[Intent.UNKNOWN])
        response = responses[0]
        return response.replace('{ticket_id}', ticket_id)


# ──────────────────────────────────────────────
# Main Support Bot
# ──────────────────────────────────────────────

class CustomerSupportBot:
    """Main customer support AI bot — orchestrates classification and responses."""

    def __init__(self):
        self.classifier = IntentClassifier()
        self.responder  = ResponseGenerator()
        self.sessions   = {}
        self.all_tickets = []
        self._ticket_counter = 1000

    def _generate_ticket_id(self) -> str:
        self._ticket_counter += 1
        return f"TKT-{self._ticket_counter}"

    def start_session(self, session_id: str) -> ConversationSession:
        session = ConversationSession(session_id=session_id)
        self.sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> Optional[ConversationSession]:
        return self.sessions.get(session_id)

    def process_message(self, session_id: str, user_message: str) -> dict:
        """Process a user message and return a structured response."""

        session = self.get_session(session_id)
        if not session:
            session = self.start_session(session_id)

        # Classify intent
        intent   = self.classifier.classify(user_message)
        priority = self.classifier.get_priority(intent, user_message)

        # Generate ticket
        ticket_id = self._generate_ticket_id()
        response  = self.responder.generate(intent, ticket_id)

        # Check escalation
        escalated = intent == Intent.ESCALATE or priority == Priority.URGENT
        if escalated:
            session.escalated = True

        # Create ticket
        ticket = Ticket(
            ticket_id=ticket_id,
            user_message=user_message,
            intent=intent,
            priority=priority,
            response=response,
            escalated=escalated
        )
        session.tickets.append(ticket)
        self.all_tickets.append(ticket)

        # Log messages
        session.messages.append(Message(role='user', content=user_message, intent=intent))
        session.messages.append(Message(role='assistant', content=response))

        return {
            'ticket_id':  ticket_id,
            'intent':     intent.value,
            'priority':   priority.value,
            'response':   response,
            'escalated':  escalated,
            'session_id': session_id
        }

    def get_analytics(self) -> dict:
        """Return analytics across all tickets."""
        if not self.all_tickets:
            return {'message': 'No tickets yet'}

        from collections import Counter
        intents   = Counter(t.intent.value for t in self.all_tickets)
        priorities = Counter(t.priority.value for t in self.all_tickets)
        escalated = sum(1 for t in self.all_tickets if t.escalated)

        return {
            'total_tickets':    len(self.all_tickets),
            'escalated':        escalated,
            'escalation_rate':  f"{escalated / len(self.all_tickets) * 100:.1f}%",
            'intent_breakdown': dict(intents),
            'priority_breakdown': dict(priorities),
            'active_sessions':  len(self.sessions)
        }

    def save_tickets(self, filepath: str):
        data = [{
            'ticket_id':   t.ticket_id,
            'intent':      t.intent.value,
            'priority':    t.priority.value,
            'escalated':   t.escalated,
            'user_message': t.user_message,
            'created_at':  t.created_at.isoformat()
        } for t in self.all_tickets]

        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"💾 Tickets saved → {filepath}")
