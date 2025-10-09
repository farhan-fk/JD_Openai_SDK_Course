
# virtaul activation code for VS code (.\venv\Scripts\activate)
# Principle 2: Give model time to think
# Chain of thought prompting and self-evaluation

from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
client = OpenAI()

OpenAI.api_key  = os.getenv('OPENAI_API_KEY')

def get_completion(prompt, model="gpt-4o-mini"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0
    )
    return response.choices[0].message.content

call_transcript = """\
Agent: Thank you for calling John Deere support, this is Melissa. How may I help you today?
Customer: I’m honestly very frustrated! My tractor just stopped working in the middle of the field again — this is the third time this month!
Agent: I’m sorry to hear that, sir. Could you tell me the model number and what exactly happened before it stopped?
Customer: It’s the 5075E model. I was plowing for barely 10 minutes and the engine just died — no warning, nothing!
Agent: I understand how frustrating that must be. Did any warning lights appear on the dashboard before the engine stopped?
Customer: No lights, nothing! I already told your technician last week, and they said it was fixed. Clearly, it’s not!
Agent: I apologize for the repeated issue. Let me check your service history… yes, it shows a fuel pump replacement last week.
Customer: Exactly! And now it’s dead again! Are you people even checking the real problem or just guessing?
Agent: I assure you, sir, we take every case seriously. We might need to send another technician for a full diagnostic.
Customer: Another technician? That’ll take days! I’m losing time and money here. I need this fixed now!
Agent: I completely understand, but unfortunately, on-site visits are scheduled based on availability. The earliest I can arrange is Friday.
Customer: Friday?! That’s five days away! This is ridiculous. I want to speak to a supervisor right now.
Agent: I can escalate your case, but it might take a few minutes to connect you. Would you like me to initiate that?
Customer: Do it. I’ve had enough of temporary fixes and delays. This machine is under warranty, and I expect proper service.
Agent: Understood, sir. I’ll transfer your call to my supervisor immediately. Please hold.
"""
# Priniciple 2: Give model time to think
# Specify step-by-step tasks also called as chain-of-thought prompting, below is an example of that

enterprise_prompt = """
You are analyzing a customer service call transcript. Follow these steps in order to produce a structured JSON report.

<transcript>
{call_transcript}
</transcript>

## Analysis Steps

**Step 1: Validate Data Sufficiency**
First, determine if the transcript contains enough information for analysis.
Return INSUFFICIENT_DATA if ANY of these conditions are true:
- Fewer than 3 meaningful exchanges between agent and customer
- Customer's issue or intent is completely unclear
- Transcript is severely garbled, incomplete, or has major language barriers

If insufficient, output ONLY:
{{
  "status": "INSUFFICIENT_DATA",
  "reason": "brief explanation of why data is insufficient"
}}

**Step 2: Analyze Sentiment & Tone**
Evaluate the emotional aspects of the interaction:
- Overall sentiment trajectory (positive/neutral/negative/mixed)
- Customer's emotional state throughout the call
- Agent's tone and approach

**Step 3: Classify the Interaction**
Identify:
- Type of interaction (complaint/inquiry/request/feedback/technical_support/other)
- Customer's primary intent
- Key topics or themes discussed
- Urgency and severity levels
- Whether escalation would be beneficial
- Presence of inappropriate language

**Step 4: Summarize Key Information**
Capture:
- The core customer issue
- What resolution or guidance was provided
- Whether follow-up action is needed

## Output Requirements

- **Confidentiality**: Exclude all PII (names, phone numbers, emails, account numbers, addresses)
- **Brevity**: Keep each text field under 100 characters
- **Format**: Return ONLY valid JSON, no markdown code blocks or extra text
- **Tone**: Professional and objective

## JSON Structure (when data is sufficient)

{{
  "sentiment": {{
    "overall": "positive|neutral|negative|mixed",
    "customerEmotion": "concise description of customer's emotional state",
    "agentTone": "concise description of agent's approach"
  }},
  "classification": {{
    "interactionType": "complaint|inquiry|request|feedback|technical_support|other",
    "customerIntent": "brief phrase describing what customer wants to achieve",
    "topics": ["topic1", "topic2", "topic3"],
    "urgency": "low|medium|high",
    "severity": "low|medium|high",
    "escalationSuggested": true|false,
    "escalationReason": "why escalation would help, or null if not suggested",
    "toxicLanguage": true|false
  }},
  "summary": {{
    "customerIssue": "concise problem statement",
    "resolution": "what was done to address the issue, or null if unresolved",
    "followUpRequired": true|false,
    "followUpDetails": "specific next steps needed, or null"
  }},
  "status": "COMPLETE",
  "ambiguities": ["list any unclear points or information gaps, empty array if none"]
}}

## Reference Examples

**Example 1 - Resolved Technical Issue:**
{{
  "sentiment": {{
    "overall": "neutral",
    "customerEmotion": "initially concerned, then relieved",
    "agentTone": "helpful and methodical"
  }},
  "classification": {{
    "interactionType": "technical_support",
    "customerIntent": "resolve equipment malfunction",
    "topics": ["engine", "overheating", "coolant", "maintenance"],
    "urgency": "medium",
    "severity": "medium",
    "escalationSuggested": false,
    "escalationReason": null,
    "toxicLanguage": false
  }},
  "summary": {{
    "customerIssue": "Tractor engine overheats after 20 minutes of operation",
    "resolution": "Guided customer to refill coolant and clean radiator fins",
    "followUpRequired": true,
    "followUpDetails": "Customer to test solution and call back if issue persists"
  }},
  "status": "COMPLETE",
  "ambiguities": ["coolant leak cause not identified"]
}}

**Example 2 - Escalated Issue:**
{{
  "sentiment": {{
    "overall": "negative",
    "customerEmotion": "frustrated and impatient",
    "agentTone": "empathetic but limited by process"
  }},
  "classification": {{
    "interactionType": "complaint",
    "customerIntent": "get immediate fix for connectivity problem",
    "topics": ["connectivity", "mobile app", "diagnostics"],
    "urgency": "high",
    "severity": "medium",
    "escalationSuggested": true,
    "escalationReason": "requires specialized diagnostic tools and log analysis",
    "toxicLanguage": false
  }},
  "summary": {{
    "customerIssue": "Equipment not syncing with mobile app for 3 days",
    "resolution": "Basic troubleshooting failed; escalated to technical team",
    "followUpRequired": true,
    "followUpDetails": "Technical specialist to contact within 24 hours"
  }},
  "status": "COMPLETE",
  "ambiguities": ["specific error codes not mentioned by customer"]
}}

Now analyze the transcript provided above.
"""


final_prompt = enterprise_prompt.replace("{call_transcript}", call_transcript)

response = get_completion(final_prompt)
print(response)


# Tactics 2: Ask Model to Self evaluate especially for mathematical problems

# prompt = f"""
# Determine if the student's solution is correct or not.

# Question:
# I'm building a solar power installation and I need \
#  help working out the financials. 
# - Land costs $100 / square foot
# - I can buy solar panels for $250 / square foot
# - I negotiated a contract for maintenance that will cost \ 
# me a flat $100k per year, and an additional $10 / square \
# foot
# What is the total cost for the first year of operations 
# as a function of the number of square feet.

# Student's Solution:
# Let x be the size of the installation in square feet.
# Costs:
# 1. Land cost: 100x
# 2. Solar panel cost: 250x
# 3. Maintenance cost: 100,000 + 100x
# Total cost: 100x + 250x + 100,000 + 100x = 450x + 100,000
# """
# response = get_completion(prompt)
# print(response)

# Earlier, we used to get answer as "The student's solution is correct."
# In case you encounter something similar, here is the prompting technique to get better answer

# 