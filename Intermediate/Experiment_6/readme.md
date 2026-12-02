# Experiment 6: Hierarchical Agent Collaboration Using CrewAI and Ollama

## 1. Experiment Title

**Building a Hierarchical Multi-Agent System Using CrewAI and Ollama**

## 2. Objective

To understand and implement hierarchical agent collaboration using CrewAI.

In this experiment, we create a manager-led multi-agent system in which a manager coordinates specialist agents, delegates tasks, reviews their work and generates a consolidated project plan.

## 3. Technologies Used

- Python 3.12
- CrewAI
- Ollama
- Llama 3.2:latest (Local LLM)
- Visual Studio Code

## 4. Prerequisites

Before starting this experiment, ensure that you have:

- Python 3.12 installed.
- Visual Studio Code installed.
- Ollama installed and running.
- CrewAI installed.
- llama3.2:latest  downloaded.

Download the Ollama model:

```bash
ollama pull llama3.2:latest
```

Install the required package:

```bash
pip install "crewai[litellm]"
```

Verify the installed model:

```bash
ollama list
```

## 5. Project Structure

```text
Experiment_6/
│
├── main.py
├── requirements.txt
├── README.md


## 6. Experiment Scenario

**AI Project Planning Assistant**

The system helps plan an AI-powered Student Attendance Management System.

A manager agent coordinates three specialist agents:

| Agent | Responsibility |
|---|---|
| Project Research Analyst | Identifies project requirements and essential features. |
| Technical Architect | Designs the technical architecture and recommends technologies. |
| Project Planner | Creates the development roadmap and timeline. |
| Manager Agent | Coordinates specialists, delegates tasks and reviews the results. |

## 7. Workflow

1. Configure the local Ollama LLM.
2. Create specialist agents.
3. Define the tasks to be completed.
4. Configure the hierarchical process.
5. Assign the manager LLM.
6. Execute the crew using `kickoff()`.
7. Generate the final consolidated project plan.

## 8. Important Concepts

### Hierarchical Process

`Process.hierarchical` is a CrewAI execution process in which a manager agent coordinates the execution of tasks.

### Manager LLM

The `manager_llm` parameter specifies the language model used by the manager to coordinate the crew.

### Task Delegation

The manager assigns tasks to appropriate specialist agents based on their roles and capabilities.

### Specialist Agents

Specialist agents are created with specific roles, goals and backstories to handle different responsibilities.

## 9. How to Run the Experiment

### Step 1: Open the Project

Open the `Experiment_6` folder in Visual Studio Code.

### Step 2: Activate the Virtual Environment

If using the shared virtual environment in the parent project folder:

```powershell
..\..\venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Start Ollama

Ensure Ollama is running and verify the downloaded model:

```bash
ollama list
```

### Step 5: Run the Python Program

```bash
python main.py
```

### Step 6: Observe the Execution

Observe how the manager coordinates the specialist agents, delegates tasks and generates the final project plan.

## 10. Expected Output

The terminal should display:

- Hierarchical crew execution details.
- Manager agent activity.
- Task delegation information.
- Specialist agent execution.
- Final consolidated project plan.

The final output should contain sections such as:

1. Project Overview
2. Functional Requirements
3. Technical Architecture
4. Recommended Technologies
5. Development Phases
6. Testing Strategy
7. Estimated Timeline

The exact output depends on the local LLM response.

## 11. Key Concepts Learned

| Concept | Description |
|---|---|
| Hierarchical Process | Manager-based task coordination. |
| Manager Agent | Coordinates the specialist agents. |
| Task Delegation | Assigns work to appropriate agents. |
| Specialist Agents | Perform specific responsibilities. |
| Manager LLM | Language model used for manager coordination. |
| Crew | Coordinates agents and tasks. |
| Kickoff | Starts crew execution. |

## 12. Difference Between Sequential and Hierarchical Processes

| Sequential Process | Hierarchical Process |
|---|---|
| Tasks follow a predefined sequence. | Manager coordinates task execution. |
| Agents are assigned to tasks directly. | Manager delegates tasks to specialists. |
| No separate manager is required. | Requires a manager LLM or custom manager agent. |
| Suitable for predefined workflows. | Suitable for manager-led collaboration. |

## 13. Learning Outcomes

After completing this experiment, you should be able to:

1. Understand hierarchical agent collaboration.
2. Create multiple specialist agents.
3. Configure a manager LLM.
4. Implement `Process.hierarchical`.
5. Understand task delegation.
6. Build a manager-led multi-agent system.
7. Generate consolidated results using CrewAI.

## 14. Troubleshooting

| Problem | Possible Solution |
|---|---|
| Ollama connection error | Ensure Ollama is running. |
| Model not found | Verify the model name using `ollama list`. |
| Invalid model name | Check the model identifier in the LLM configuration. |
| Tool-calling error | Verify that the selected model supports tool calling. |
| Module not found | Activate the correct virtual environment and install dependencies. |
| Slow execution | Try a smaller compatible model if system resources are limited. |

## 15. Conclusion

In this experiment, we implemented a hierarchical multi-agent system using CrewAI and Ollama.

We created multiple specialist agents and configured a manager LLM to coordinate their activities. The manager delegated tasks to appropriate agents and generated a consolidated project plan.

Through this experiment, we understood how hierarchical execution enables manager-based collaboration and task delegation in multi-agent AI systems.

## 16. References

- [CrewAI Official Documentation](https://docs.crewai.com/)
- [CrewAI Hierarchical Process](https://docs.crewai.com/en/learn/hierarchical-process)
- [CrewAI Agents](https://docs.crewai.com/en/concepts/agents)
- [CrewAI Crews](https://docs.crewai.com/en/concepts/crews)
- [Ollama Official Website](https://ollama.com/)
- [Ollama Qwen 2.5 Model](https://ollama.com/library/qwen2.5)

