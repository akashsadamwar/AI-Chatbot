# AI-Chatbot

AI-Chatbot is a cybersecurity support assistant built with an intent-based conversation engine. It answers common customer questions about security services, penetration testing, incident response, cryptography, hashing, phishing awareness, pricing, and contact details.

The project is simple to run, easy to customize, and designed as a clean starting point for an end-to-end chatbot.

## Try It Fast

Run one question from the terminal:

```bash
python chatbot.py --message "What is cryptography?"
```

Start a live chat session:

```bash
python chatbot.py
```

Check the predicted intent:

```bash
python chatbot.py --message "Do you offer penetration testing?" --debug
```

## Sample Chat

```text
You: hi
Bot: Hello. I can help with cybersecurity services, basic security terms, pricing, and contact details.

You: what services do you provide?
Bot: We can help with penetration testing, vulnerability assessment, security monitoring, incident response, compliance readiness, and employee awareness training.

You: what is included?
Bot: A typical service includes scoping, assessment, evidence collection, risk ranking, remediation guidance, and a final report.

You: what is hashing?
Bot: Hashing creates a fixed-length fingerprint of data. Good hashes are one-way, which is why they are useful for password storage and integrity checks.
```

## What It Can Answer

| Topic | Example questions |
| --- | --- |
| Greetings | `hello`, `is anyone there?` |
| Services | `what services do you provide?` |
| Penetration testing | `tell me about pen testing` |
| Vulnerability assessment | `scan for vulnerabilities` |
| Incident response | `we have been hacked` |
| Cryptography | `what is cryptography?` |
| Hashing | `difference between hashing and encryption` |
| Phishing | `what is phishing?` |
| Pricing | `how much does it cost?` |
| Contact | `book a consultation` |

## Project Files

```text
AI-Chatbot/
├── chatbot.py          # Chatbot engine and command-line app
├── intents.json        # Intents, user patterns, and bot responses
├── test_chatbot.py     # Automated checks for core behavior
├── requirements.txt    # Runtime requirements
├── Chatbot.ipynb       # Notebook version
├── Report.docx         # Project report
└── README.md
```

## Requirements

- Python 3.10 or newer
- No external packages needed for `chatbot.py`

## Run Tests

```bash
python -m unittest
```

Expected result:

```text
Ran 3 tests

OK
```

## How The Chatbot Works

The chatbot reads conversation data from `intents.json`. Each intent contains:

- a `tag` that names the intent
- `patterns` that represent possible user messages
- `responses` the bot can send back
- optional context fields for follow-up questions

When a user sends a message, the bot tokenizes the text, compares it with known patterns, scores the best intent, and returns a matching response. If the score is too low, it sends a fallback response.

## Add A New Intent

Open `intents.json` and add a new block inside the `intents` list:

```json
{
  "tag": "cloud_security",
  "patterns": [
    "cloud security review",
    "aws security audit",
    "azure hardening",
    "cloud misconfiguration check"
  ],
  "responses": [
    "Cloud security reviews check identity, network exposure, logging, encryption, and configuration risk."
  ]
}
```

Then test it:

```bash
python chatbot.py --message "aws security audit" --debug
```

## Useful Commands

| Task | Command |
| --- | --- |
| Ask one question | `python chatbot.py --message "What is phishing?"` |
| Start chat mode | `python chatbot.py` |
| Show intent confidence | `python chatbot.py --message "pricing" --debug` |
| Run tests | `python -m unittest` |

## Future Ideas

- Add a web interface with Flask or FastAPI
- Store chat history for analytics
- Add more cybersecurity service intents
- Connect the bot to a real support form
- Improve matching with machine learning or embeddings
