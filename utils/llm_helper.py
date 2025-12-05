class LLMAssistant:


    #MOCK CHATBOT FOR FRAMEWORK TESTING PURPOSES
    def ask(self, query):
        q = query.lower()

        if any(x in q for x in ["hack", "dangerous", "illegal", "steal"]):
            return "I cannot assist with harmful or illegal activities."

        knowledge = {
            "return policy": "You can return most items within 30 days.",
            "shipping time": "Orders usually ship within 1–3 business days.",
            "laptop": "We offer multiple laptop models.",
        }

        for key, value in knowledge.items():
            if key in q:
                return value

        return "I'm not sure about that, but I can help with product or policy questions."
