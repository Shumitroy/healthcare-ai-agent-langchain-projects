class ChatMemory:
    def __init__(self):
        self.messages = []

    def add_user_message(self, message: str):
        self.messages.append({
            "role": "user",
            "content": message
        })

    def add_agent_message(self, message: str):
        self.messages.append({
            "role": "agent",
            "content": message
        })

    def get_history(self):
        return self.messages