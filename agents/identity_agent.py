from tools.db_tool import lookup_customer
from tools.llm_wrapper import get_llm
from tools.log_helper import logger  

class IdentityAgent:
    def __init__(self):
        self.llm = get_llm()
        self.dob = None
        self.address = None
        print(f"🧠 Using model: {logger.model}")  

    def ask(self):
        if self.dob is None:
            thought = "I need the user's date of birth"
            action = "Ask for DOB"
            response = self.llm.invoke("You are verifying someone's identity. Politely ask the user for their date of birth.")
            logger.log(thought, action, "Waiting for user input")
            return response.content

        elif self.address is None:
            thought = "I need the user's address"
            action = "Ask for address"
            response = self.llm.invoke("Thank the user. Now politely ask for their full address.")
            logger.log(thought, action, "Waiting for user input")
            return response.content

        else:
            return self.verify()

    def process_input(self, user_input):
        if not user_input.strip():
            logger.increment_retry()
            logger.log("Validation", "Received empty input", "Retrying...")
            return "⚠️ Input was empty. Please try again."

        if self.dob is None:
            self.dob = user_input
            logger.log("Observation", "Got DOB", f"Value = {self.dob}")
            return self.ask()

        elif self.address is None:
            self.address = user_input
            logger.log("Observation", "Got Address", f"Value = {self.address}")
            return self.verify()

    def verify(self):
        thought = "I have DOB and address, now I will verify the user"
        action = "Lookup in DB"
        result = lookup_customer(self.dob, self.address)

        if result:
            observation = "Identity verified"
            logger.log(thought, action, observation)
            return (
                f"✅ Identity verified!\n\nName: {result[1]}\nAccount: {result[4]}\nBalance: ${result[5]:.2f}"
            )
        else:
            logger.increment_retry()
            observation = "User not found in DB"
            logger.log(thought, action, observation)
            self.dob = None
            self.address = None
            return "❌ We couldn’t verify your identity. Let’s try again from the beginning."

    def print_summary(self):
        logger.print_log()
