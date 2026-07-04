import time
from models.qwen_client import generate_text


prompt = """
You are a Java unit testing expert.

Do NOT explain your reasoning.
Do NOT think step-by-step.
Do NOT provide analysis.
Do NOT use markdown.

Output ONLY compilable Java JUnit 5 code.

Write a JUnit 5 test for a method that adds two integers.
"""

start = time.time()

result = generate_text(prompt)

end = time.time()

print(f"Time: {end-start:.2f}s \n")

print(result)




