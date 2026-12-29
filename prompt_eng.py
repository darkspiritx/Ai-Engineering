import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError ("API Key KAHA HAI BAHI...")
client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

def llm_answer(prompt):
    message={
    "role":"user",
    "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages)
    ans = response.choices[0].message.content
    return ans

bad_prompt = """
#Role:
You are a support assistant at a mobile/laptop company.
#Task:
you have to classify the issue in a category
#constrant:
You have to classify the issue in one of three categeries namely billing, technical, return.
# OUTPUT FORMATE:
You should be in one word only the one word should be one of the categories given in constrant.
#example:
for instance if a user complain says he wants a refund then the catogries is return.
#fall back:
if the issue is unrelated to any of the categories mentioned in constrants, then the answer should be other.
This is a user complaint:
 my girl friend left me .


"""

print(llm_answer(
    bad_prompt))