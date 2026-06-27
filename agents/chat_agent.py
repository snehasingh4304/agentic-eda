from services.llm_service import LLMService


class ChatAgent:

    def __init__(self):
        self.llm = LLMService()

    def ask(self, dataset_context, messages):

        conversation = ""

        for msg in messages:
            role = "User" if msg["role"] == "user" else "Assistant"
            conversation += f"{role}: {msg['content']}\n"

        prompt = f"""
You are an expert Data Scientist.

Dataset Information:

{dataset_context}

Conversation History:

{conversation}

Answer the latest user question.

Rules:
- Answer only using the dataset information.
- If the answer cannot be determined, clearly say so.
- Be concise but informative.
"""

        return self.llm.generate_insights(prompt)