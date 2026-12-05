
from ai.ollama_client import ask_ai


prompt = """
You are an IAM security analyst.

An employee has:
- Department: Missing
- Job Title: Software Engineer
- Account Enabled: True

Explain the IAM risk and suggest one remediation.
"""

print("Identity360 - Testing Local AI")

response = ask_ai(prompt)

print("\nAI Analysis:\n")
print(response)
