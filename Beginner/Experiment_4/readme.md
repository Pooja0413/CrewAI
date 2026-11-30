
# Experiment 04 – Creating Your First Multi-Agent Crew Using CrewAI

## 1. Overview

This experiment demonstrates how to create a multi-agent system
using CrewAI and a locally running Ollama LLM.

Three specialized AI agents work together to research a topic,
evaluate the findings and generate a final report.

## 2. Objectives

- Understand the concept of a Crew in CrewAI.
- Create multiple specialized AI agents.
- Assign different tasks to different agents.
- Understand sequential task execution.
- Pass outputs between tasks using context.
- Generate a final report using multiple agents.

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
- tinyllama downloaded.
- Completion of Experiments 01, 02 and 03.

## 5. Key Concepts

### Agent
An AI worker with a specific role, goal and responsibility.

### Task
A unit of work assigned to an agent.

### Crew
A group of agents and tasks working together toward a common objective.

### Process
Defines how tasks are executed within a Crew.

### Sequential Process
Executes tasks one after another in the specified order.

### Context
Passes the output of earlier tasks to later tasks.

### Kickoff
Starts the execution of the Crew.

## 6. Project Scenario

AI Research and Report Generation System.

The system contains three agents:

1. AI Research Analyst – prepares an overview of the topic.
2. AI Research Evaluator – identifies benefits and challenges.
3. Professional Report Writer – generates the final report.

## 7. Architecture

User Input
    |
    v
Research Analyst
    |
    v
Research Task
    |
    v
Research Evaluator
    |
    v
Evaluation Task
    |
    v
Professional Report Writer
    |
    v
Final Research Report

## 8. Project Structure

Experiment_04_Multi_Agent_Crew/
    |
    |-- .venv/
    |-- main.py
    |-- requirements.txt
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

    ollama pull tinyllama

## 10. Dependencies

requirements.txt:

    crewai[litellm]

## 11. Implementation

The implementation contains the following stages:

1. Connect CrewAI to the local Ollama model.
2. Create the Research Analyst agent.
3. Create the Research Evaluator agent.
4. Create the Report Writer agent.
5. Accept a research topic from the user.
6. Create the research task.
7. Create the evaluation task.
8. Create the report-writing task.
9. Connect tasks using context.
10. Create the Crew with three agents and three tasks.
11. Execute the Crew using kickoff().
12. Display the final report.

## 12. Execution

Run the program:

    python main.py

Example input:

    Applications of Generative AI in Education

The three agents execute their assigned tasks sequentially
and produce a final research report.

Note: The experiment uses the local LLM's existing knowledge.
It does not perform live web research or verify external sources.

## 13. Test Cases

| Test | Input |
|------|-------|
| 1 | Generative AI in Education |
| 2 | AI in Healthcare |
| 3 | AI in Cybersecurity |
| 4 | Machine Learning in Agriculture |
| 5 | AI in Business Automation |


## 14. Learning Outcomes

After completing this experiment, I learned:

- How to create a multi-agent Crew.
- How to define specialized agent responsibilities.
- How to assign tasks to different agents.
- How to execute tasks sequentially.
- How to share task outputs using context.
- How multiple agents contribute to a common objective.

## 15. Troubleshooting

### Ollama connection error

Ensure Ollama is running and check:

    ollama list

### Model not found

Run:

    ollama pull tinyllama

### Module not found

Activate the virtual environment and run:

    pip install -r requirements.txt

### Slow execution

Three agents perform separate LLM tasks.
Execution time depends on your system resources,
model size and task complexity.

## 16. References

- CrewAI Documentation: https://docs.crewai.com/
- CrewAI Agents: https://docs.crewai.com/en/concepts/agents
- CrewAI Tasks: https://docs.crewai.com/en/concepts/tasks
- CrewAI Crews: https://docs.crewai.com/en/concepts/crews
- Ollama: https://ollama.com/
- Ollama Models: https://ollama.com/library

