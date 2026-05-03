import unittest

from chatbot import CyberSecurityChatbot


class ChatbotTests(unittest.TestCase):
    def setUp(self):
        self.bot = CyberSecurityChatbot(seed=7)

    def test_classifies_core_cybersecurity_question(self):
        response = self.bot.respond("What is cryptography?")

        self.assertEqual(response.tag, "cryptography")
        self.assertGreater(response.confidence, 0)

    def test_uses_fallback_for_unknown_message(self):
        response = self.bot.respond("Can you recommend a pizza topping?")

        self.assertEqual(response.tag, "fallback")
        self.assertEqual(response.confidence, 0)

    def test_service_context_enables_follow_up(self):
        self.bot.respond("What services do you provide?", user_id="akash")
        response = self.bot.respond("What is included?", user_id="akash")

        self.assertEqual(response.tag, "service_follow_up")


if __name__ == "__main__":
    unittest.main()
