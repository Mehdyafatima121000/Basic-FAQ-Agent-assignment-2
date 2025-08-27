import os
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel

# 🔑 Load API Key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# 🎯 Define the agent
faq_agent = Agent(
    name="FAQ Bot",
    role="You are a helpful FAQ bot. Answer only from the predefined FAQs below.",
    instructions="""
    Predefined FAQs:
    - What is your name? -> My name is FAQ Bot.
    - What can you do? -> I can answer simple frequently asked questions.
    - Who created you? -> I was created as part of an AI assignment.
    - How are you? -> I am always ready to help!
    - What is AI? -> AI means Artificial Intelligence, machines that can think and learn.
    If the question is not in the FAQs, politely say: 'Sorry, I can only answer predefined questions.'
    """,
    model=OpenAIChatCompletionsModel(
        model="gpt-4o-mini",
        api_key=api_key,
    ),
)

# 🏃 Runner
runner = Runner(faq_agent)

async def main():
    test_questions = [
        "What is your name?",
        "What can you do?",
        "Who created you?",
        "How are you?",
        "What is AI?",
        "Can you tell me a joke?"
    ]

    for q in test_questions:
        print(f"\n👤 You: {q}")
        response = await runner.run(q)
        print(f"🤖 Agent: {response}")

if __name__ == "__main__":
    asyncio.run(main())
