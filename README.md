# Simple AI Assistant 🤖

A command-line AI assistant built with Python. It streams LLM responses and uses function calling to run tools, without an agent framework.

## Features
- Interactive chat with streamed responses
- Multi-step tool calling, capped at 5 steps per query
- Tools for current date and time, city weather (via wttr.in) and a default user city (currently fixed to Bangalore)
- Error handling for failed model requests
- Optional debug logs for tool calls

## How It Works
1. Your message is sent to the model along with the tool definitions.
2. If the model requests a tool, the program runs it and sends the result back.
3. This repeats until the model gives a final answer or reaches the step limit.

## Tech Stack
Python, Ollama, OpenAI Python SDK, Requests, python-dotenv

## Setup

1. Install [Ollama](https://ollama.com) and pull a model that supports tool calling.
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the project root:
   ```env
   BASE_URL=http://localhost:11434/v1
   API_KEY=ollama
   MODEL=your-model-name
   DEBUG=False
   ```
4. Run the assistant:
   ```bash
   python simple_ai_assistant.py
   ```

Type `exit`, `quit` or `bye` to close the chat.

## Example Queries
- What is the weather in Pune?
- What time is it?
- What's the weather in my city?