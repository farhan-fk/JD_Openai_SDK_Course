from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()
OpenAI.api_key  = os.getenv('OPENAI_API_KEY')

from openai import OpenAI

client = OpenAI()

prompt = """
You are an operations planner for a farmer in Punjab.  
They have 40 hectares of paddy to harvest. Their John Deere combine can cover 5 hectares/day.  
The weather forecast shows heavy rains starting in 6 days, lasting for 3 days. If paddy is harvested after the rains, quality loss reduces the price by 12%.  
Rice sells at ₹70,000 per hectare before rains, or ₹61,600 per hectare after.  

Option: The farmer can hire an additional rented combine at ₹18,000/day, covering 4 hectares/day.  

Question:  
1. Should the farmer rent the additional combine or not?  
2. Show the step-by-step calculation of revenue and costs in both scenarios.  
3. Recommend the best financial option and explain clearly in plain Hindi-English mix (Hinglish) why.

"""

response = client.responses.create(
    model="gpt-5-nano",
    reasoning={"effort": "medium"},
    input=[
        {
            "role": "user", 
            "content": prompt
        }
    ]
)

print(response.output_text)

