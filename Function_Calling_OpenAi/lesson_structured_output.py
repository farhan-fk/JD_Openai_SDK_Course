from openai import OpenAI
import json 
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()
client = OpenAI()

class CalendarEvent(BaseModel):
    title: str
    date: str
    time: str
    participants: list[str]

response = client.responses.parse(      # Remeber, we are parsing, not creating a response
    model="gpt-5-nano", 
    input= [
        {"role": "system", "content": "Extract the event information."},
        {"role": "user", "content": "I have a meeting with Bob tomorrow at 3pm."},
    ],
    text_format= CalendarEvent,

)

#print("=== PARSED RESPONSE ===")
#print(response)


print(response.output_parsed)