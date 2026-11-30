# AutoGen HR Assistant Agent

A lightweight asynchronous Python script demonstrating how to build an `AssistantAgent` using Microsoft AutoGen (`autogen-agentchat`). The agent adopts an HR assistant persona to generate a structured 5-line job description for a Junior Python Developer and outputs the response using AutoGen's built-in console formatter.

## Prerequisites

* **Python**: Version 3.10 or higher
* **API Key**: An OpenAI API key (or compatible LLM endpoint)

## Installation

1. **Create and activate a virtual environment** (recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. **Install the required packages**:

   ```bash
   pip install -U "autogen-agentchat" "autogen-ext[openai]" python-dotenv
   ```

3. **Configure your OpenAI API key using a `.env` file**:

   Create a `.env` file in the root directory of the project and add your API key:

   ```env
   OPENAI_API_KEY=your-api-key-here
   ```

   > **Note:** Make sure `.env` is listed in your `.gitignore` file so your credentials are never committed to version control.

## Usage

Run the script from your terminal:

```bash
python hr_assistant.py
```

## Expected Output

```text
---------- TextMessage (hr_assistant) ----------
Junior Python Developer
1. Write and maintain Python services alongside a senior engineer.
2. Build and test RESTful APIs using frameworks like FastAPI or Django.
3. Debug application issues and optimize database queries for reliability.
4. Write clean, well-documented unit tests and participate in code reviews.
5. Collaborate with cross-functional teams to ship features on schedule.
```

## Key Components

* **`python-dotenv` (`load_dotenv`)**: Loads environment variables from the local `.env` file so `OPENAI_API_KEY` is securely available at runtime.
* **`OpenAIChatCompletionClient`**: Manages asynchronous communication with the OpenAI model (`gpt-4o-mini`).
* **`AssistantAgent`**: Configures the agent's name (`hr_assistant`) and persona via `system_message`.
* **`Console(hr_assistant.run_stream(...))`**: Streams the execution events and prints formatted `TextMessage` headers directly to standard output.