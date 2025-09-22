import time

class InteractionLogger:
    def __init__(self):
        self.retries = 0
        self.history = []
        self.model = None  

    def set_model(self, model_name):
        self.model = model_name

    def log(self, thought, action, observation):
        entry = {
            "time": time.strftime('%H:%M:%S'),
            "thought": thought,
            "action": action,
            "observation": observation
        }
        self.history.append(entry)

    def increment_retry(self):
        self.retries += 1

    def print_log(self):
        print(f"\n🧠 Model used: {self.model}")
        print("\n🔁 Retry Summary Log:")
        for entry in self.history:
            print(f"[{entry['time']}] Thought: {entry['thought']} | Action: {entry['action']} | Observation: {entry['observation']}")
        print(f"\nTotal retries: {self.retries}")

logger = InteractionLogger()
