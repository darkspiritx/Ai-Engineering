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
#Structure
from pydantic import BaseModel
class Ticket(BaseModel):
    name : str
    email : str
    issue : str
    mob : int

schema = Ticket.model_json_schema()

response_format = {
    "type" : "json_object"
}

system_prompt = f"""
Extract the personal infromation from the ticket strictly based on this schema and give a json output.
{schema}
"""
message_system = {

"role" : "system",
"content" : system_prompt
}

text = "Hello My name is Mohit. I have an i phone which is not working at all. my address is pryagraj uttar pardesh. and my email is mohit@gmail.com and my mob no is 867576 "

prompt = """
This is a customer ticket. Please extract the personal informaton.
{text}
"""
messages = {
    "role" : role,
    "content" : prompt        
           }

messages = [message_system,messages]
response = client.chat.completions.create (model = model, messages = messages, response_format=response_format,temperature=2)


answer = response.choices[0].message.content
print(answer)

#isko phadte kaise hai

import json
raw_json = answer
data_file =  json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)

