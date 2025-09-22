from agents.identity_agent import IdentityAgent
from dotenv import load_dotenv
from tools.log_helper import logger  

load_dotenv()

agent = IdentityAgent()

print("🔐 Welcome to the AI Identity Verification Agent")
print(f"🧠 Model in use: {logger.model}")
response = agent.ask()
print("🤖:", response)


max_retries = 3
attempts = 0

while attempts < max_retries:
    user_input = input("> ").strip()
    response = agent.process_input(user_input)
    print("🤖:", response)

    
    if "verified" in response.lower():
        break

    
    if "try again from the beginning" in response.lower():
        attempts += 1
        logger.log("Retry Triggered", "Agent restart", f"Attempt {attempts}")
        print(f"\n🔁 Restarting attempt {attempts + 1}...\n")
        response = agent.ask()
        print("🤖:", response)

    if attempts == max_retries:
        print("❌ Too many failed attempts. Please contact customer support.")
        logger.log("Failure", "Max retries reached", "Session ended")
        break


agent.print_summary()
