# Agentic AI — Day 6

## Overview
This notebook builds a message-classification and routing workflow with LangGraph for the Sweet Crumbs Home Bakery assistant.

## What you'll work on
- Initialize the Groq chat model and the required LangChain / LangGraph dependencies.
- Define a structured `Intent` model with the categories `order`, `faq`, and `other`.
- Use a classifier to identify the intent of an incoming customer message.
- Define a `BakeryState` structure to hold the message, detected intent, and reply.
- Build graph nodes for classification and the relevant response paths.
- Connect nodes with conditional routing in a `StateGraph`.
- Compile and run the graph, stream updates, and visualize the workflow.
- Explore a more complete version that combines routing with bakery tools and FAQ handling.
- Try sample messages covering delivery, an order request, a greeting, and an allergen question.

## Requirements
- Google Colab or Jupyter.
- A Groq API key stored as `GROQ_API_KEY`.
- Packages imported / installed in the notebook, including `langchain`, `langchain-groq`, `langgraph`, `pydantic`, and `typing_extensions`.
- Graph visualization may require the optional dependencies used by the notebook environment.

## How to run
1. Open `AgenticAI_Day6.ipynb`.
2. Run the dependency installation and model setup cells.
3. Define the structured intent schema and state type.
4. Build and compile the graph before invoking or streaming it.
5. Run the sample messages and inspect the selected route and generated reply.

## Learning outcome
You will understand how to model an agent workflow as a graph, classify incoming messages, route them to different handlers, and inspect execution step by step.

## Notes
The categories and routing rules are specific to this example. The graph is an instructional workflow, not a production-ready order-management system.
