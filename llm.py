import os
import time
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"

def call_llm(system_prompt, user_prompt):
    # try up to 3 times, free tier sometimes says "too many requests"
    for attempt in range(3):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                temperature=0,
                max_tokens=2000,
                reasoning_effort="low",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            print("tokens used:", response.usage.total_tokens)
            return response.choices[0].message.content or ""
        except Exception as e:
            print("API error:", e)
            print("waiting 20 seconds before retry...")
            time.sleep(20)
    raise Exception("LLM failed 3 times, check your key or limits")