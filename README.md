# AI-QA-Agent

AI-powered QA Test Case Generator built using Python and OpenAI’s Async API.

This project converts a feature description (e.g., "Payment Gateway Refund") into 3 structured, high-quality test cases in strict JSON format.

---

## Why I Built This

I am an MBA student with a prior QA Engineering background, actively transitioning toward AI-driven Product and Applied AI roles.

This project represents my first hands-on step in understanding how AI systems can augment real-world workflows. Instead of only studying AI concepts, I focused on building a functional AI agent that demonstrates:

- LLM API integration in production-like flow
- Structured output enforcement (JSON reliability)
- Async system design
- Prompt engineering fundamentals
- Workflow automation using AI

The goal is to bridge technical execution with AI-enabled product thinking.

---

## What This Demonstrates

- Hands-on LLM integration in a workflow automation context
- Translating functional requirements into structured AI outputs
- Designing guardrails for reliable, production-like AI responses
- Understanding async execution and API behavior in real systems
- Bridging QA execution experience with AI-enabled product thinking

---

## Tech Stack

- Python
- asyncio
- OpenAI SDK
- python-dotenv
- JSON handling

---

## Roadmap

- Convert into API-based microservice
- Add schema validation & guardrails
- Introduce logging & monitoring
- Expand into requirement analysis + risk-based prioritization

---

## Objective

To demonstrate the ability to design and build AI-enabled workflow automation systems as part of my transition into AI-focused Product and Applied AI roles.

## Setup & Run

1. Create a `.env` file:
OPENAI_API_KEY=your_api_key_here
2. Install dependencies:
pip install openai python3-dotenv
3. Run the program:

4. Enter a feature description when prompted.

---

## Example

Input:Payment Gateway Refund

Output:
Structured JSON containing 3 test cases (positive, negative, edge scenario).

