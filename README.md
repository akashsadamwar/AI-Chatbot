# AI Cybersecurity Chatbot

An intent-based chatbot for a cybersecurity services company. It can answer common customer questions about services, penetration testing, incident response, cryptography, hashing, phishing, pricing, and contact details.

The original assignment notebook is still included, but the project now has a modern, dependency-free Python implementation that is much easier to run than the old TensorFlow 1.x/tflearn workflow.

## Project Structure

| File | Purpose |
| --- | --- |
| `chatbot.py` | Main chatbot engine and command-line interface |
| `intents.json` | Training phrases and responses grouped by intent |
| `test_chatbot.py` | Small regression test suite |
| `Chatbot.ipynb` | Original notebook version of the assignment |
| `Report.docx` | Assignment report |

## Requirements

- Python 3.10 or newer
- No third-party Python packages required

## Run the Chatbot

Send one message:

```bash
python chatbot.py --message "What is cryptography?"
```

Start an interactive chat:

```bash
python chatbot.py
```

Show the predicted intent and confidence:

```bash
python chatbot.py --message "Do you offer penetration testing?" --debug
```

## Run Tests

```bash
python -m unittest
```

## How It Works

The chatbot loads `intents.json`, tokenizes each example phrase, and compares user messages against those phrases. It scores candidate intents using token coverage and similarity, then returns a matching response when confidence is high enough.

It also supports simple context. For example, after a user asks about services, a follow-up like `What is included?` can be answered as a service-specific follow-up.

## Customize the Bot

Edit `intents.json` to add or improve knowledge:

1. Add a new intent object with a unique `tag`.
2. Add several realistic `patterns` users might type.
3. Add one or more `responses`.
4. Run `python -m unittest` and try a few manual prompts.

Example:

```json
{
  "tag": "cloud_security",
  "patterns": ["cloud security review", "aws security audit", "azure hardening"],
  "responses": ["Cloud security reviews check identity, network exposure, logging, encryption, and configuration risk."]
}
```

## Notes

The notebook references `intents.json`; the new file in this repo restores that missing dependency. For day-to-day use, prefer `chatbot.py` because it does not require legacy TensorFlow or tflearn packages.
