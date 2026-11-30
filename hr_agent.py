import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()  # Load environment variables from .env file

async def main() -> None:
    model_client = OpenAIChatCompletionClient(model="gpt-4o-mini")

    hr_assistant = AssistantAgent(
        name="hr_assistant",
        model_client=model_client,
        system_message="You are an HR assistant.",
    )

    task = (
        "Write a 5-line job description for a Junior Python Developer. "
        "Format the output strictly as the job title on the first line, "
        "followed by 5 numbered lines (1. to 5.) with no extra commentary."
    )

    # Console() prints each agent message with the ---------- TextMessage (hr_assistant) ---------- banner
    await Console(hr_assistant.run_stream(task=task))

    await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())