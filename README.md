# 🤖 salman-ai-support

An AI-powered customer support chatbot system built with Python. Classifies user intent, generates contextual responses, manages conversation sessions, creates support tickets, and escalates urgent issues — all without any external API dependencies.

---

## 🚀 Features

- **Intent Classification** — detects 9 intent types (refund, order status, billing, technical, complaint, escalation, greeting, goodbye, unknown)
- **Priority Detection** — auto-assigns LOW / MEDIUM / HIGH / URGENT based on message content
- **Session Management** — tracks full conversation history per user session
- **Ticket Generation** — creates unique ticket IDs for every interaction
- **Auto Escalation** — flags urgent/complaint/escalation requests for human agents
- **Analytics Dashboard** — intent breakdown, escalation rate, session stats
- **Interactive CLI** — real-time chat interface in the terminal
- **Demo Mode** — runs sample queries to showcase all features

---

## 📁 Project Structure

```
salman-ai-support/
├── main.py                    # Entry point (interactive + demo mode)
├── requirements.txt
├── src/
│   └── support_bot.py         # Core engine (classifier, responder, bot)
├── data/                      # Saved ticket exports
└── tests/
    └── test_support_bot.py    # Unit tests (14 test cases)
```

---

## ⚙️ Setup & Usage

### 1. Clone and setup

```bash
git clone https://github.com/salmanparis/salman-ai-support.git
cd salman-ai-support
```
No pip install needed — pure Python standard library!

### 2. Run interactive chat

```bash
python main.py
```

### 3. Run demo mode

```bash
python main.py --demo
```

### 4. Run demo + analytics

```bash
python main.py --demo --analytics
```

### 5. Run tests

```bash
python tests/test_support_bot.py
```

---

## 💬 Demo Output

```
👤 User: I want a refund for my order
🤖 Bot  [refund | medium]:
I understand you'd like a refund. Here's what you need to know:
📋 Refund Policy: processed within 5-7 business days...

👤 User: I want to speak to a human agent
🤖 Bot  [escalate | high]:
Of course! I'll connect you with a human agent right away. 👤
   🚨 Escalated! Ticket: TKT-1003

📊 ANALYTICS REPORT
  total_tickets: 8
  escalated: 1
  escalation_rate: 12.5%
  intent_breakdown:
      greeting: 1
      refund: 1
      order_status: 1
      technical_support: 1
      billing: 1
      complaint: 1
      escalate: 1
      goodbye: 1
```

---

## 🧠 How It Works

1. **IntentClassifier** scans the user message for keyword patterns across 9 intent categories and assigns the best match
2. **Priority engine** checks for urgency signals and intent severity to assign LOW/MEDIUM/HIGH/URGENT
3. **ResponseGenerator** selects the appropriate templated response for the detected intent
4. **CustomerSupportBot** orchestrates the full pipeline — managing sessions, creating tickets, logging messages, and triggering escalation when needed

---

## 🔌 GPT API Integration (Optional)

The architecture is designed to swap the rule-based classifier with an LLM call. In `support_bot.py`, replace `IntentClassifier.classify()` with an OpenAI API call for more accurate intent detection on complex queries.

---

## 🛠️ Tech Stack

- **Python 3.9+** — standard library only (json, re, uuid, dataclasses, enum)
- **Architecture** — modular OOP design with separation of concerns

---

## 📚 What I Learned

- Designing a full NLP pipeline from scratch without external libraries
- Using Python Enums and Dataclasses for clean, typed data models
- Building session management and stateful conversation tracking
- Applying rule-based classification as a foundation for AI systems
- Structuring production-ready Python projects with tests and analytics

---

## 👤 Author

**Salman Paris**
BSc Artificial Intelligence & Machine Learning
[LinkedIn](https://linkedin.com/in/salman-paris-6386103a3) . [GitHub](https://github.com/sallmaxn)
