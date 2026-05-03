"""Small, dependency-free intent chatbot for cybersecurity service queries.

The original project used TensorFlow 1.x and tflearn from a notebook. Those
dependencies are now difficult to install on modern Python, so this module keeps
the same intent-chatbot idea but makes it easy to run from the command line.
"""

from __future__ import annotations

import argparse
import json
import random
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


TOKEN_RE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
STOPWORDS = {
    "a",
    "an",
    "and",
    "any",
    "are",
    "can",
    "do",
    "does",
    "for",
    "how",
    "i",
    "is",
    "it",
    "me",
    "of",
    "or",
    "our",
    "the",
    "there",
    "to",
    "we",
    "what",
    "you",
    "your",
}
DEFAULT_INTENTS_PATH = Path(__file__).with_name("intents.json")
DEFAULT_FALLBACK = (
    "I am not fully sure yet. Try asking about cybersecurity services, "
    "cryptography, hashing, incident response, pricing, or contact details."
)


@dataclass(frozen=True)
class Match:
    tag: str
    score: float


@dataclass(frozen=True)
class ChatbotResponse:
    text: str
    tag: str
    confidence: float


def tokenize(text: str) -> set[str]:
    """Normalize text into simple lowercase word tokens."""
    return {token for token in TOKEN_RE.findall(text.lower()) if token not in STOPWORDS}


class CyberSecurityChatbot:
    """Intent matcher with lightweight context support."""

    def __init__(
        self,
        intents_path: str | Path = DEFAULT_INTENTS_PATH,
        *,
        threshold: float = 0.28,
        seed: int | None = None,
    ) -> None:
        self.intents_path = Path(intents_path)
        self.threshold = threshold
        self.random = random.Random(seed)
        self.context_by_user: dict[str, str] = {}
        self.intents = self._load_intents(self.intents_path)
        self.training_index = self._build_training_index(self.intents)

    @staticmethod
    def _load_intents(path: Path) -> list[dict]:
        if not path.exists():
            raise FileNotFoundError(f"Intent file not found: {path}")

        with path.open(encoding="utf-8") as file:
            data = json.load(file)

        intents = data.get("intents")
        if not isinstance(intents, list) or not intents:
            raise ValueError("intents.json must contain a non-empty 'intents' list")

        for intent in intents:
            if not intent.get("tag") or not intent.get("patterns") or not intent.get("responses"):
                raise ValueError("Each intent needs 'tag', 'patterns', and 'responses'")
        return intents

    @staticmethod
    def _build_training_index(intents: Iterable[dict]) -> list[tuple[str, set[str]]]:
        index: list[tuple[str, set[str]]] = []
        for intent in intents:
            for pattern in intent["patterns"]:
                tokens = tokenize(pattern)
                if tokens:
                    index.append((intent["tag"], tokens))
        return index

    def classify(self, message: str, user_id: str = "default") -> list[Match]:
        message_tokens = tokenize(message)
        if not message_tokens:
            return []

        context = self.context_by_user.get(user_id)
        scores: dict[str, float] = {}

        for tag, pattern_tokens in self.training_index:
            overlap = len(message_tokens & pattern_tokens)
            if overlap == 0:
                continue

            union = len(message_tokens | pattern_tokens)
            coverage = overlap / len(pattern_tokens)
            jaccard = overlap / union
            score = (coverage * 0.65) + (jaccard * 0.35)

            intent = self._find_intent(tag)
            if intent.get("context_filter") == context:
                score += 0.15

            scores[tag] = max(scores.get(tag, 0), min(score, 1.0))

        matches = [Match(tag, score) for tag, score in scores.items() if score >= self.threshold]
        return sorted(matches, key=lambda item: item.score, reverse=True)

    def respond(self, message: str, user_id: str = "default") -> ChatbotResponse:
        for match in self.classify(message, user_id):
            intent = self._find_intent(match.tag)
            context_filter = intent.get("context_filter")
            if context_filter and self.context_by_user.get(user_id) != context_filter:
                continue

            if "context_set" in intent:
                self.context_by_user[user_id] = intent["context_set"]

            return ChatbotResponse(
                text=self.random.choice(intent["responses"]),
                tag=match.tag,
                confidence=round(match.score, 3),
            )

        return ChatbotResponse(text=DEFAULT_FALLBACK, tag="fallback", confidence=0.0)

    def _find_intent(self, tag: str) -> dict:
        for intent in self.intents:
            if intent["tag"] == tag:
                return intent
        raise KeyError(f"Unknown intent tag: {tag}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Cybersecurity intent chatbot")
    parser.add_argument("-m", "--message", help="Send one message and print the bot response")
    parser.add_argument("--intents", default=DEFAULT_INTENTS_PATH, help="Path to intents JSON file")
    parser.add_argument("--debug", action="store_true", help="Show predicted tag and confidence")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    bot = CyberSecurityChatbot(args.intents)

    if args.message:
        response = bot.respond(args.message)
        print_response(response, args.debug)
        return

    print("CyberSecurity Chatbot. Type 'quit' to exit.")
    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if message.lower() in {"quit", "exit", "bye"}:
            print("Bot: Stay secure. Goodbye!")
            break

        response = bot.respond(message)
        print("Bot: ", end="")
        print_response(response, args.debug)


def print_response(response: ChatbotResponse, debug: bool = False) -> None:
    print(response.text)
    if debug:
        print(f"[intent={response.tag}, confidence={response.confidence:.3f}]")


if __name__ == "__main__":
    main()
