import json
from pathlib import Path


class KnowledgeBase:
    def __init__(self, file_path="knowledge_base/data.json"):
        self.file_path = file_path
        self.data = self.load_data()

    def load_data(self):
        path = Path(self.file_path)
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def get_answer(self, query: str):
        query_lower = query.lower()

        # ---------------- PRICING ----------------
        if any(word in query_lower for word in [
            "price", "pricing", "cost", "plan", "subscription", "fees", "charge"
        ]):
            basic = self.data["pricing"]["basic"]
            pro = self.data["pricing"]["pro"]

            return f"""
AutoStream Pricing:

Basic Plan:
- Price: {basic['price']}
- Videos: {basic['videos']}
- Resolution: {basic['resolution']}

 Pro Plan:
- Price: {pro['price']}
- Videos: {pro['videos']}
- Resolution: {pro['resolution']}
- Features: {pro['features']}
"""

        # ---------------- POLICIES ----------------
        if any(word in query_lower for word in [
            "refund", "policy", "support", "help", "cancel", "terms"
        ]):
            refund = self.data["policies"]["refund"]
            support = self.data["policies"]["support"]

            return f"""
 AutoStream Policies:

- Refund Policy: {refund}
- Support: {support}
"""

        # ---------------- GENERAL FALLBACK ----------------
        return f"""
 AutoStream Assistant

I understand your question:
"{query}"

I can help you with:
✔ Pricing plans (Basic / Pro)
✔ Features of AutoStream
✔ Video editing automation
✔ Refund and support policies
✔ Choosing the right plan

Try asking:
- "Is this good for YouTube creators?"
- "How does AutoStream work?"
- "Which plan should I choose?"