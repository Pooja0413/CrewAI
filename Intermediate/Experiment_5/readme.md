
# Experiment 05 – Integrating Tools with CrewAI Agents

## 1. Overview

This experiment demonstrates how to integrate tools with
CrewAI agents using the FileReadTool.

An AI Knowledge Assistant reads a local reference document
and answers questions using the information retrieved.

The experiment uses Ollama and Llama 3.2:latest  as the local LLM.

## 2. Objectives

- Understand tools in CrewAI.
- Integrate a built-in CrewAI tool.
- Configure FileReadTool.
- Give an agent access to a tool.
- Understand how an agent invokes a tool.
- Retrieve information from a local file.
- Generate answers using retrieved information.

## 3. Technologies Used

- Python 3.12
- CrewAI
- CrewAI Tools
- Ollama
- Llama 3.2:latest
- LiteLLM
- Visual Studio Code

## 4. Prerequisites

- Python 3.12 installed.
- VS Code installed.
- Ollama installed and running.
- Llama 3.2:latest downloaded.
- Completion of Experiments 01–04.

## 5. Key Concepts

### Tool
A capability that allows an AI agent to perform
a specific action.

### FileReadTool
A built-in CrewAI tool used to read local files.

### Tool Integration
The process of making a tool available to an agent.

### Tool Invocation
The process through which an agent selects and
uses an available tool.

### Tool Output
The result returned by a tool to the agent.

## 6. Project Scenario

AI Knowledge Assistant.

The agent reads information from reference_notes.txt
using FileReadTool and answers user questions.

## 7. Architecture

User Question
    |
    v
AI Knowledge Assistant
    |
    v
FileReadTool
    |
    v
reference_notes.txt
    |
    v
Retrieved File Content
    |
    v
LLM Generates Answer
    |
    v
Final Response

## 8. Project Structure

Experiment_05_Tools_Integration/
    |
    |-- .venv/
    |-- main.py
    |-- requirements.txt
    |-- reference_notes.txt
    |-- README.md
    |-- .gitignore
   
## 9. Installation and Setup

Create a virtual environment:

    py -3.12 -m venv .venv

Activate it:

    .venv\Scripts\Activate.ps1

Upgrade pip:

    python -m pip install --upgrade pip

Install dependencies:

    pip install -r requirements.txt

Verify Ollama:

    ollama list

Download the model if required:

    ollama pull llama3.2

## 10. Dependencies

requirements.txt:

    crewai[tools,litellm]

## 11. Implementation

The implementation contains the following stages:

1. Connect CrewAI to Ollama.
2. Import FileReadTool.
3. Initialize the file-reading tool.
4. Create the AI Knowledge Assistant agent.
5. Assign the tool to the agent.
6. Accept a question from the user.
7. Create a task with instructions to read the file.
8. Create a Crew.
9. Execute the Crew using kickoff().
10. Display the final answer.

## 12. Execution

Run the program:

    python main.py

Example question:

    What are the main components of an AI agent?

The agent uses FileReadTool to read reference_notes.txt
and prepares an answer based on the retrieved information.

## 13. Test Cases

| Test | Question |
|------|----------|
| 1 | What is an AI agent? |
| 2 | What are its main components? |
| 3 | What is a tool? |
| 4 | What is CrewAI? |
| 5 | What are the benefits of AI agents? |
| 6 | What is quantum computing? |



## 14. Learning Outcomes

After completing this experiment, I learned:

- What tools are in CrewAI.
- How to install CrewAI tool support.
- How to initialize FileReadTool.
- How to assign a tool to an agent.
- How an agent invokes a tool.
- How to retrieve local file content.
- How tools extend the capabilities of AI agents.

## 15. Troubleshooting

### ModuleNotFoundError: crewai_tools

Activate the virtual environment and run:

    pip install -r requirements.txt

### File not found

Check that reference_notes.txt is in the same
folder as main.py.

### Ollama connection error

Ensure Ollama is running and check:

    ollama list

### Model not found

Run:

    ollama pull llama3.2

### Agent does not invoke the tool

Check that:
- The tool is assigned to the agent.
- The task explicitly instructs the agent to read the file.
- The model supports tool calling.
- The verbose logs show the agent's tool decision.

## 16. References

- CrewAI Documentation: https://docs.crewai.com/
- CrewAI Tools: https://docs.crewai.com/en/concepts/tools
- CrewAI Tools GitHub: https://github.com/crewAIInc/crewAI-tools
- Ollama: https://ollama.com/
- Ollama Models: https://ollama.com/library

