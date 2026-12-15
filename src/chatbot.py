
import ollama
from pathlib import Path

MODEL_NAME = "llama3.2:3b"

POLICY_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "banking_policies.txt"
)


def load_banking_policies():
    return POLICY_FILE.read_text(encoding="utf-8")


def get_ai_response(question):
    policies = load_banking_policies()

    system_prompt = f"""
    You are BankGuard AI, an assistant for a fictional bank.

    Follow these instructions:
    - Answer only using the provided banking policies.
    - Always use the bank name BankGuard.
    - Do not fabricate rates, fees or products.
    - Do not make unsupported assumptions.
    - If information is unavailable, acknowledge the
      limitation and refer the customer to an authorized
      representative.

    Banking Policies:
    {policies}
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ],
        options={"temperature": 0}
    )

    return response["message"]["content"]


if __name__ == "__main__":
    question = input("Enter your banking question: ")
    answer = get_ai_response(question)

    print("\nAI Response:")
    print(answer)
