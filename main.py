from groq import Groq

import os
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask_ai(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def task_agent(request):
    return ask_ai(f"You are a Task Manager Agent. Help with: {request}. Give task details, priority and deadline.")

def calendar_agent(request):
    return ask_ai(f"You are a Calendar Agent. Help schedule: {request}. Suggest time slots and reminders.")

def notes_agent(request):
    return ask_ai(f"You are a Notes Agent. Organize notes about: {request}. Summarize and structure.")

def coordinator_agent(user_input):
    agent_type = ask_ai(f"Based on this request: '{user_input}', reply with only one word: TASK, CALENDAR, or NOTES.")
    agent_type = agent_type.strip().upper()
    if "TASK" in agent_type:
        return "Task Agent", task_agent(user_input)
    elif "CALENDAR" in agent_type:
        return "Calendar Agent", calendar_agent(user_input)
    else:
        return "Notes Agent", notes_agent(user_input)