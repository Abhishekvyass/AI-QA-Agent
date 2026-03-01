import asyncio
import os
import json
from dotenv import load_dotenv
from openai import AsyncOpenAI

# 1. Load security keys from .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# 2. Initialize the AI client
client = AsyncOpenAI(api_key=api_key)

class ReliableQAAgent:
    def __init__(self, name):
        self.name = name
        self.client = client
        self.system_prompt = (
            "You are a Senior QA Engineer at IBM. "
            "Generate 3 high-quality test cases for any feature description. "
            "Return output in VALID JSON format only."
        )

    async def generate_test_cases(self, feature_desc):
        print(f"[{self.name}] 🧠 Analysing requirements...")
        try:
            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": f"Generate tests for: {feature_desc}"}
                ],
                response_format={"type": "json_object"}
            )
            raw_output = response.choices[0].message.content
            return json.loads(raw_output)
        except Exception as e:
            print(f"❌ Error: {e}")
            return None

async def main():
    agent = ReliableQAAgent(name="IBM-QA-Bot")
    feature = input("Enter feature (e.g. 'Payment Gateway Refund'): ")
    result = await agent.generate_test_cases(feature)
    if result:
        print("\n--- FINAL AI OUTPUT ---")
        print(json.dumps(result, indent=4))

if __name__ == "__main__":
    asyncio.run(main())