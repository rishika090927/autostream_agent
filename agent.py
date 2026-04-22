from rag import KnowledgeBase
from tools import mock_lead_capture

kb = KnowledgeBase()


class Agent:
    def __init__(self):
        self.state = {}
    def detect_intent(self, text):
        text = text.lower()

        if any(word in text for word in [
            "hi", "hello", "hey", "good morning", "good evening"
        ]):
            return "greeting"
        if any(word in text for word in [
            "i want", "i am interested", "im interested",
            "buy", "purchase", "subscribe", "sign up",
            "get started", "upgrade", "pro plan",
            "basic plan", "i want the basic plan",
            "i want the pro plan"
        ]):
            return "high_intent"
        if any(word in text for word in [
            "price", "pricing", "cost", "plan", "plans",
            "features", "what do you offer", "tell me",
            "subscription"
        ]):
            return "product_query"

        return "unknown"
    def run(self, user_input):
        intent = self.detect_intent(user_input)
        if intent == "high_intent":
            self.state["step"] = "name"
            self.state["data"] = {}
            return "Great! You're ready to get started. What is your name?"
        if "step" in self.state:

            if self.state["step"] == "name":
                self.state["data"]["name"] = user_input
                self.state["step"] = "email"
                return "Nice Now enter your email."

            if self.state["step"] == "email":
                self.state["data"]["email"] = user_input
                self.state["step"] = "platform"
                return "Which platform do you use? (YouTube / Instagram)"

            if self.state["step"] == "platform":
                self.state["data"]["platform"] = user_input

                d = self.state["data"]
                mock_lead_capture(d["name"], d["email"], d["platform"])

                self.state = {}
                return " Lead captured successfully! Our team will contact you soon."
        if intent == "product_query":
            return kb.get_answer(user_input)
        if intent == "greeting":
            return "Hello! I’m AutoStream AI Agent. Ask me about pricing or features."

        return kb.get_answer(user_input)