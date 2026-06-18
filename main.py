"""
Customer Support AI System
Run this to start the interactive support chatbot.

Usage:
    python main.py              # interactive chat mode
    python main.py --demo       # run demo with sample queries
    python main.py --analytics  # show analytics after demo
"""

import argparse
import uuid
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
from support_bot import CustomerSupportBot


DEMO_QUERIES = [
    "Hello, I need some help",
    "I want a refund for my order",
    "Where is my package? Order #45231",
    "The app keeps crashing on my phone",
    "I was charged twice for the same item!",
    "This service is terrible, I am very frustrated",
    "I want to speak to a human agent please",
    "Thank you, that helped!",
]


def run_interactive(bot: CustomerSupportBot, session_id: str):
    print("\n" + "="*55)
    print("   🤖 Salman AI Customer Support System")
    print("="*55)
    print("   Type your message and press Enter")
    print("   Type 'quit' to exit | 'analytics' for stats")
    print("="*55 + "\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n👋 Goodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() == 'quit':
            print("\n👋 Thank you for using our support system. Goodbye!")
            break
        if user_input.lower() == 'analytics':
            show_analytics(bot)
            continue

        result = bot.process_message(session_id, user_input)

        print(f"\n🤖 Assistant [{result['intent']} | {result['priority']} priority]:")
        print(f"{result['response']}")
        if result['escalated']:
            print(f"\n🚨 ESCALATED TO HUMAN AGENT — Ticket: {result['ticket_id']}")
        print()


def run_demo(bot: CustomerSupportBot):
    print("\n" + "="*55)
    print("   🤖 Customer Support AI — DEMO MODE")
    print("="*55 + "\n")

    session_id = str(uuid.uuid4())[:8]

    for query in DEMO_QUERIES:
        print(f"👤 User: {query}")
        result = bot.process_message(session_id, query)
        print(f"🤖 Bot  [{result['intent']} | {result['priority']}]:")
        # Print first 2 lines of response for demo brevity
        lines = result['response'].strip().split('\n')
        print('\n'.join(lines[:3]))
        if len(lines) > 3:
            print("   ...")
        if result['escalated']:
            print(f"   🚨 Escalated! Ticket: {result['ticket_id']}")
        print()


def show_analytics(bot: CustomerSupportBot):
    analytics = bot.get_analytics()
    print("\n📊 ANALYTICS REPORT")
    print("-" * 35)
    for key, value in analytics.items():
        if isinstance(value, dict):
            print(f"  {key}:")
            for k, v in value.items():
                print(f"      {k}: {v}")
        else:
            print(f"  {key}: {value}")
    print()


def main():
    parser = argparse.ArgumentParser(description='Salman AI Customer Support System')
    parser.add_argument('--demo',       action='store_true', help='Run demo with sample queries')
    parser.add_argument('--analytics',  action='store_true', help='Show analytics after demo')
    args = parser.parse_args()

    bot = CustomerSupportBot()
    session_id = str(uuid.uuid4())[:8]
    bot.start_session(session_id)

    if args.demo or args.analytics:
        run_demo(bot)
        if args.analytics:
            show_analytics(bot)
    else:
        run_interactive(bot, session_id)


if __name__ == '__main__':
    main()
