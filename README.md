# LangGraph Document Analyzer

An agentic document analysis system built with LangGraph. It uses a ReAct loop to autonomously decide when to extract text from a document image, perform calculations, or answer directly.

## Architecture
START
│
▼
assistant ◄──────────┐
│ │
├──► tools ────────┘
│ │
▼ │
END │
│
┌────┴────┐
│ │
extract_text divide

text

The `assistant` node calls an LLM with tools bound. If the LLM decides a tool is needed, `tools_condition` routes to `ToolNode`, which executes the tool and returns the result to `assistant`. The loop repeats until the LLM answers directly.

## What It Does

Given a document image and a question, the agent can:

| Tool | What it does |
|:---|:---|
| `extract_text(img_path)` | Reads text from an image using a vision model |
| `divide(a, b)` | Performs division for calculations |

## Example

**Input:**
Question: "What does this document say?"
Image: 1053.jpeg

text

**Agent behavior:**
1. Decides to call `extract_text("1053.jpeg")`
2. Vision model extracts: `"OUR FAITH CAN MOVE MOUNTAINS — MATTHEW 17:20"`
3. Agent interprets: *"It appears to be a motivational quote referencing Matthew 17:20..."*

## Models

| Role | Model | Provider |
|:---|:---|:---|
| Vision (image → text) | `Qwen/Qwen3-VL-8B-Instruct` | Hugging Face Router |
| Reasoning + tool calling | `Qwen/Qwen3-Coder-30B-A3B-Instruct` | Hugging Face Router |

Both models are accessed via the OpenAI-compatible Hugging Face router at `https://router.huggingface.co/v1`. No OpenAI subscription required.

## Setup

```bash
pip install -r requirements.txt
Create a .env file:

text
HF_TOKEN=your_huggingface_token_here
Get a token from https://huggingface.co/settings/tokens

Run
Place a document image in the project folder (e.g., menu.png), then edit the bottom of analyzer.py:

python
messages = [HumanMessage(content="What does this document say?")]
messages = react_graph.invoke({
    "messages": messages,
    "input_file": "your_image.png"
})
Then:

bash
python analyzer.py
Concepts Demonstrated
ReAct loop — Reason → Act → Observe → Respond

StateGraph with AgentState TypedDict

ToolNode — executes tools chosen by the LLM

tools_condition — conditional routing based on tool calls

add_messages — accumulates conversation history

Multimodal input — base64-encoded images sent to a vision model

OpenAI-compatible API — using ChatOpenAI against a non-OpenAI provider

Author
Prince Mduduzi Mayisa — GitHub

# langgraph-document-analyzer
