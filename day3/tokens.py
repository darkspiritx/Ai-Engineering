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
role = "user"

#3prompts

prompt1 = "hi!"
prompt2 = "explain time trevel in details."
prompt3 = "write 1000 word easy on mechine learning"

prompts=[prompt1 , prompt2, prompt3]

for prompt in prompts:
    message = {
        "role" : role,
        "content" : prompt
    }

messages = [message]

response = client.chat.completions.create (model = model, messages = messages, max_tokens=50,)
usage = response.usage
print(f"Prompt: {prompt} -->your tokens: {usage.prompt_tokens} completion_tokens: {usage.completion_tokens} total_tokens: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")

# #message me role and content
# messages = {

#     "role" : role,
#     "content" : prompt        
#            }

# messages = [messages]
# #Temperature by default is 0 meaning safe
# response = client.chat.completions.create (model = model, messages = messages)
