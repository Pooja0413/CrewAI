
# Experiment 02 – Creating Custom AI Agents Using CrewAI and Ollama

![Python](https://img.shields.io/badge/Python-3.12-blue)
![CrewAI](https://img.shields.io/badge/Framework-CrewAI-orange)
![Ollama](https://img.shields.io/badge/LLM-Ollama-black)
![Model](https://img.shields.io/badge/Model-Llama%203.2-green)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen)

## 1. Experiment Overview

This experiment demonstrates how to create multiple
specialized AI agents using the CrewAI framework
and a locally running LLM through Ollama.

Three customized AI agents are developed:

1. Python Programming Tutor
2. Cybersecurity Assistant
3. Data Analyst

Each agent is configured with a different role,
goal and backstory to perform domain-specific tasks.

The user can select an agent and enter a question.
The selected agent processes the question and
generates a response using the Llama 3.2 model.

## 2. Objective

- Understand customized AI agent creation.
- Understand the importance of role, goal and backstory.
- Create multiple specialized agents.
- Configure agents with a common local LLM.
- Assign dynamic tasks to selected agents.
- Execute agents using CrewAI.
- Compare the responses of specialized agents.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| CrewAI | AI agent framework |
| Ollama | Local LLM runtime |
| Llama 3.2 | Language model |
| LiteLLM | LLM provider integration |
| VS Code | Development environment |

## 4. Prerequisites

- Python 3.12
- Visual Studio Code
- CrewAI installed
- Ollama installed
- Llama 3.2 model downloaded
- Basic understanding of Python
- Completion of Experiment 01

## 5. Concepts Covered

### 5.1 AI Agent

An AI agent is an intelligent system configured
to perform a specific task or responsibility.

### 5.2 Role

Role defines the identity and responsibility
of an agent.

Example: Python Programming Tutor.

### 5.3 Goal

Goal defines what the agent is expected
to accomplish.

Example: Teach Python programming concepts
to beginners.

### 5.4 Backstory

Backstory provides background information
that guides the agent's behaviour and responses.

Example: An experienced Python trainer
who specializes in teaching beginners.

### 5.5 LLM

A Large Language Model generates responses
based on the instructions and user input.

In this experiment, Llama 3.2 runs locally
using Ollama.

## 6. Architecture

User Input
    |
    v
Agent Selection
    |
    v
CrewAI Agent Configuration
    |
    +---------------------+
    |          |          |
    v          v          v
 Python    Cybersecurity  Data
 Tutor     Assistant      Analyst
    |          |          |
    +----------+----------+
               |
               v
        Ollama Llama 3.2
               |
               v
        Generated Response

### Architecture Explanation

1. The user starts the application.
2. Three specialized agents are initialized.
3. The user selects one agent.
4. The user enters a question.
5. A task is created dynamically.
6. The selected agent receives the task.
7. CrewAI invokes the configured Ollama model.
8. The agent generates a response.
9. The result is displayed in the terminal.

Note: Only the selected agent participates in
each execution. The three agents do not collaborate
with one another in this experiment.

## 7. Project Structure

```text
Experiment_02_Custom_Agent/
│
├── .venv/
├── .gitignore
├── main.py
├── requirements.txt
├── README.md
│
└── media/
    ├── 01_project_structure.png
    ├── 02_agent_configuration.png
    ├── 03_python_tutor_output.png
    ├── 04_cybersecurity_agent_output.png
    ├── 05_data_analyst_output.png
    └── 06_agent_comparison.png
```

## 8. Installation and Setup

### Step 1: Create the project folder

```powershell
mkdir Experiment_02_Custom_Agent
cd Experiment_02_Custom_Agent
```

### Step 2: Create a virtual environment

```powershell
py -3.12 -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install CrewAI

```powershell
python -m pip install --upgrade pip
pip install "crewai[litellm]"
```

### Step 4: Verify Ollama

```powershell
ollama list
```

Ensure that llama3.2 is available.

## 9. Dependencies

The requirements.txt file contains:

```text
crewai[litellm]
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## 10. Implementation

The implementation is available in main.py.

### 10.1 Configure Ollama

```python
local_llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434",
    temperature=0.3,
    timeout=180
)
```

This connects all three agents to the
same local language model.

### 10.2 Create Specialized Agents

Three agents are created:

**Python Tutor**
- Role: Python Programming Tutor
- Goal: Teach Python concepts.
- Backstory: Experienced Python trainer.

**Cybersecurity Assistant**
- Role: Cybersecurity Assistant
- Goal: Explain cybersecurity concepts.
- Backstory: Cybersecurity educator.

**Data Analyst**
- Role: Data Analyst
- Goal: Explain data analysis concepts.
- Backstory: Experienced data analyst.

Each agent is configured using the CrewAI Agent class.

### 10.3 Agent Selection

A dictionary stores the available agents.

The user selects an agent through a terminal menu.

### 10.4 Dynamic Task Creation

The user's question is received at runtime.

A task is created using the selected agent
and the entered question.

### 10.5 Crew Creation

A Crew is created with the selected agent
and its assigned task.

The sequential process executes the task.

### 10.6 Execution

The kickoff() method starts the Crew execution
and returns the generated response.

## 11. Execution

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Run the program:

```powershell
python main.py
```

Select an agent and enter a question.

## 12. Test Cases

### Test Case 1: Python Tutor

Input:

What are Python loops? Explain with an example.

Expected Outcome:

The agent explains for loops and while loops
with a simple Python example.

### Test Case 2: Cybersecurity Assistant

Input:

What is phishing? Explain with a real-world example.

Expected Outcome:

The agent explains phishing attacks
and preventive security measures.

### Test Case 3: Data Analyst

Input:

What is data visualization and why is it important?

Expected Outcome:

The agent explains data visualization,
its types and practical applications.

## 13. Screenshots

### Project Structure

![Project Structure](media/01_project_structure.png)

### Agent Configuration

![Agent Configuration](media/02_agent_configuration.png)

### Python Tutor Output

![Python Tutor](media/03_python_tutor_output.png)

### Cybersecurity Assistant Output

![Cybersecurity Assistant](media/04_cybersecurity_agent_output.png)

### Data Analyst Output

![Data Analyst](media/05_data_analyst_output.png)

### Agent Comparison

![Agent Comparison](media/06_agent_comparison.png)

## 14. Learning Outcomes

After completing this experiment, the following
concepts are understood:

1. Creating customized AI agents.
2. Defining roles, goals and backstories.
3. Configuring multiple agents with one LLM.
4. Creating dynamic tasks.
5. Selecting agents based on user requirements.
6. Executing tasks using CrewAI.
7. Understanding agent specialization.

## 15. Key Takeaways

- CrewAI allows developers to create specialized AI agents.
- Role, goal and backstory influence agent behaviour.
- Multiple agents can share a common LLM.
- Different agent configurations produce different
  response perspectives.
- Tasks connect user requirements with agent execution.
- A Crew can execute the selected agent's assigned task.

## 16. References

1. CrewAI Official Documentation:
   https://docs.crewai.com/

2. CrewAI Agent Documentation:
   https://docs.crewai.com/en/concepts/agents

3. CrewAI Task Documentation:
   https://docs.crewai.com/en/concepts/tasks

4. CrewAI Crew Documentation:
   https://docs.crewai.com/en/concepts/crews

5. CrewAI LLM Configuration:
   https://docs.crewai.com/en/concepts/llms

6. Ollama Official Website:
   https://ollama.com/

7. Ollama Model Library:
   https://ollama.com/library

---

**Experiment Status:** Beginner Level

**Framework:** CrewAI

**Next Experiment:** Experiment 03 –
Task Assignment and Execution
```

---

## 14. Final experiment folder structure

<box border radius="lg" padding={3} gap={2}>
  <row align="center" gap={2}>
    <icon name="folder" color="#D6A44B" size="lg"/>
    **Experiment_02_Custom_Agent/**
  </row>
  <box padding={{left:4}} gap={2}>
    <row align="center" gap={2}><icon name="folder" color="secondary"/> .venv/</row>
    <row align="center" gap={2}><icon name="file" color="secondary"/> .gitignore</row>
    <row align="center" gap={2}><icon name="file-code" color="success"/> main.py</row>
    <row align="center" gap={2}><icon name="file-text" color="secondary"/> requirements.txt</row>
    <row align="center" gap={2}><icon name="book-open" color="success"/> README.md</row>
    <row align="center" gap={2}><icon name="folder" color="secondary"/> media/</row>
  </box>
</box>

## 15. Experiment 2 completion checklist

{@body const tasks=["Created Experiment_02_Custom_Agent folder","Created Python 3.12 virtual environment","Installed CrewAI and LiteLLM","Verified Ollama and Llama 3.2","Created all three specialized agents","Executed Python Tutor successfully","Executed Cybersecurity Assistant successfully","Executed Data Analyst successfully","Captured all screenshots","Completed README.md"]}
{@body const [checked,setChecked]=DIL.useState([])}
<box border radius="lg" padding={3} gap={3}>
  <row justify="between">
    **Implementation progress**
    <title color="success" size="xl">{checked.length}/{tasks.length}</title>
  </row>
  <box background="surface-tertiary" height="8px" radius="full" clip>
    <box background="#16A34A" height="8px" radius="full" width={`${checked.length/tasks.length*100}%`}/>
  </box>
  {#each tasks as task,i}
    <checkbox key={i} checked={checked.includes(i)} onChange={v=>setChecked(old=>v?[...old,i]:old.filter(x=>x!==i))}>{task}</checkbox>
  {/each}
</box>

**Next:** Experiment 03 – Task Assignment and Execution.

In Experiment 3, we will focus on how CrewAI tasks work, including task descriptions, expected outputs, agent assignment, task dependencies and sequential execution. This will prepare you for building multi-agent Crews in Experiment 4.