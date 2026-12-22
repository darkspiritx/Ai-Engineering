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
prompt = "suggest me name for my cloths company."

message_system = {
    "role": "system",
    "content": "You are my brand manager who suggest name for my food company. name should be in one word"
}
#message me role and content
messages = {
    "role" : role,
    "content" : prompt        
           }

messages = [messages]
#Temperature by default is 0 meaning safe
response = client.chat.completions.create (model = model, messages = messages, temperature = 0)
#print(response)

print("--------------########--------------########------------")
answer = response.choices[0].message.content
print(answer)