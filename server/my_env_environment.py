import random

class MyEnvironment:

    def __init__(self):
        self.data = [
            {
                "email": "What are your working hours?",
                "intent": "hours",
                "answer": "9 to 5"
            },
            {
                "email": "I want a refund for damaged product",
                "intent": "refund",
                "answer": "refund"
            },
            {
                "email": "Where is my order?",
                "intent": "tracking",
                "answer": "tracking"
            }
        ]

    def reset(self):
        self.current = random.choice(self.data)

        return {
            "observation": {
                "email": self.current["email"],
                "expected_intent": self.current["intent"]
            }
        }

    def step(self, action):
        user_reply = action["reply"].lower()
        correct = self.current["answer"]

        if correct in user_reply:
            reward = 1.0
            done = True
        else:
            reward = 0.2
            done = False

        return {
            "observation": {
                "email": self.current["email"],
                "expected_intent": self.current["intent"]
            },
            "reward": reward,
            "done": done
        }