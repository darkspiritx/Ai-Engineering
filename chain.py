import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError ("API Key KAHA HAI BAHI...")
client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

JD=f"""
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""
RESUME=f"""
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.

"""

def ask_llm(system_prompt, user_prompt):
    sys_msg = {
        "role" : "system",
        "content":system_prompt
    }
    user_msg={
        "role" : "user",
        "content" : user_prompt
    }
    messages=[sys_msg,user_msg]
    response = client.chat.completions.create(model=model, messages = messages)
    answer = response.choices[0].message.content
    return answer

def step_1_res_extract():
    
    #extract skill from resume
    system_prompt = f"""
    you are professional HR assistence. Extract ths skills from the candidate resume provided.
    Only return the skills no other information. DO not invent any skills by yourself.
    Output formate:
    skill should be saperated by commas. just return comma separated skills do not return any other filter information.
    """
    user_prompt = f"""
    Extract the skills from this resume.
    {RESUME}
    """
    return ask_llm(system_prompt, user_prompt)
def step_2_res_extract():
    
    system_prompt = f"""
    you are professional HR assistence. Extract ths skills from the job discription provided.
    Only return the skills no other information. DO not invent any skills by yourself.
    Output formate:
        skill should be saperated by commas. just return comma separated skills do not return any other filter information.
    """
    user_prompt = f"""
    Extract the skills from this JD.
    {JD}
    """
    return ask_llm(system_prompt, user_prompt)

def step_3_match(candidate,jd):
    
    system_prompt = f"""
    You are the professional HR assistance. Compare the skills of candidate and skills required in JD 
    and produce a final score between 1 and 100.also  produce a short verdice whther the candidate is a good fit for the role.

    """
    user_prompt = f"""
    Compare and match the skills.
    JD:
    {jd}
    Candidate:
    {candidate}
    """
    return ask_llm(system_prompt, user_prompt)

candidate = step_1_res_extract()
sleep(2)
jd = step_2_res_extract()
sleep(2)
score = step_3_match(candidate, jd)
print(score)
