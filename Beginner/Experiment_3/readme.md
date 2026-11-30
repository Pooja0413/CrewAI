
# Experiment 03 – Task Assignment and Execution Using CrewAI

## 1. Overview

This experiment demonstrates how to create, assign and execute
tasks using the CrewAI framework and a locally running Ollama LLM.

Two AI agents collaborate to generate beginner-friendly learning notes
about a topic provided by the user.

## 2. Objectives

- Understand the concept of Tasks in CrewAI.
- Create tasks using the Task class.
- Assign tasks to specific agents.
- Define task descriptions and expected outputs.
- Understand sequential task execution.
- Pass the output of one task to another using context.

## 3. Technologies Used

- Python 3.12
- CrewAI
- Ollama
- tinyllama
- LiteLLM
- Visual Studio Code

## 4. Prerequisites

- Python 3.12 installed.
- VS Code installed.
- Ollama installed and running.
- Llama 3.2 downloaded.
- Basic understanding of Python.
- Completion of Experiments 01 and 02.

## 5. Key Concepts

### Agent
An AI worker responsible for performing a particular task.

### Task
A specific unit of work assigned to an agent.

### Description
Instructions explaining what the agent must accomplish.

### Expected Output
Defines the result or format expected from a task.

### Agent Assignment
Connects a task to the agent responsible for completing it.

### Context
Allows a task to receive the output of another task.

### Sequential Process
Executes tasks one after another in the specified order.

## 6. Project Scenario

AI Learning Content Generator:

1. Topic Researcher researches an AI topic.
2. Learning Content Writer uses the research to prepare
   structured learning notes.
3. The final learning notes are displayed in the terminal.

## 7. Architecture

User Input
    |
    v
Topic Researcher Agent
    |
    v
Research Task
    |
    v
Task Output / Context
    |
    v
Learning Content Writer Agent
    |
    v
Writing Task
    |
    v
Final Learning Notes

## 8. Project Structure

Experiment_03_Task_Execution/
    |
    |-- .venv/
    |-- main.py
    |-- requirements.txt
    |-- README.md
  
       

## 9. Installation and Setup

Create a virtual environment:

    py -3.12 -m venv .venv

Activate it:

    .venv\Scripts\Activate.ps1

Upgrade pip:

    python -m pip install --upgrade pip

Install dependencies:

    pip install -r requirements.txt

Check Ollama:

    ollama list

Download the model if required:

    ollama pull llama3.2

## 10. Dependencies

requirements.txt:

    crewai[litellm]

## 11. Implementation

The implementation contains the following stages:

1. Connect to the local Ollama model.
2. Create the Topic Researcher agent.
3. Create the Learning Content Writer agent.
4. Accept a topic from the user.
5. Create the research task.
6. Create the writing task.
7. Pass the research task output as context.
8. Create a sequential Crew.
9. Execute the tasks using kickoff().
10. Display the final output.

## 12. Execution

Run the program:

    python main.py

Example input:

    Generative AI

The researcher prepares a topic summary.
The writer uses that summary to generate learning notes.

## 13. Test Cases

| Test | Input |
|------|-------|
| 1 | Generative AI |
| 2 | Machine Learning |
| 3 | Large Language Models |
| 4 | AI in Healthcare |



## 14. Learning Outcomes

After completing this experiment, I learned:

- How to define tasks in CrewAI.
- How to assign tasks to different agents.
- How to write task descriptions.
- How to define expected outputs.
- How sequential execution works.
- How task context connects multiple tasks.
- How to generate structured content using multiple agents.

## 15. Troubleshooting

### Ollama connection error

Ensure Ollama is running and check:

    ollama list

### Model not found

Run:

    ollama pull llama3.2

### Module not found

Activate the virtual environment and run:

    pip install -r requirements.txt

### Slow execution

Local LLM execution time depends on the model, available RAM,
CPU/GPU and task complexity. Allow sufficient time for both tasks.

## 16. References

- CrewAI Documentation: https://docs.crewai.com/
- CrewAI Tasks: https://docs.crewai.com/en/concepts/tasks
- CrewAI Agents: https://docs.crewai.com/en/concepts/agents
- CrewAI Crews: https://docs.crewai.com/en/concepts/crews
- Ollama: https://ollama.com/
- Ollama Models: https://ollama.com/library

