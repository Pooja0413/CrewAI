
from crewai import Agent, Task, Crew, Process, LLM

# ==========================================
# 1. Configure Ollama Local LLM
# ==========================================

local_llm = LLM(
    model="ollama/tinyllama",
    base_url="http://localhost:11434",
    temperature=0.3,
    timeout=180
)

# ==========================================
# 2. Create Python Tutor Agent
# ==========================================

python_agent = Agent(
    role="Python Programming Tutor",

    goal="Teach Python programming concepts "
         "to beginners with simple explanations "
         "and practical examples.",

    backstory="You are an experienced Python trainer "
              "who specializes in teaching programming "
              "to students with no coding experience.",

    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ==========================================
# 3. Create Cybersecurity Agent
# ==========================================

cyber_agent = Agent(
    role="Cybersecurity Assistant",

    goal="Explain cybersecurity concepts, "
         "security threats and preventive measures "
         "in an understandable manner.",

    backstory="You are a cybersecurity educator "
              "who explains network security, "
              "ethical hacking and digital safety "
              "using practical examples.",

    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ==========================================
# 4. Create Data Analyst Agent
# ==========================================

data_agent = Agent(
    role="Data Analyst",

    goal="Explain data analysis concepts and "
         "help beginners understand how data "
         "can be interpreted.",

    backstory="You are an experienced data analyst "
              "who teaches data interpretation, "
              "data visualization and basic analytics "
              "to beginners.",

    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ==========================================
# 5. Store Agents for Selection
# ==========================================

agents = {
    "1": ("Python Tutor", python_agent),
    "2": ("Cybersecurity Assistant", cyber_agent),
    "3": ("Data Analyst", data_agent)
}

# ==========================================
# 6. Display Agent Selection Menu
# ==========================================

print("\n====================================")
print("       CREWAI CUSTOM AI AGENTS")
print("====================================")

print("1. Python Tutor")
print("2. Cybersecurity Assistant")
print("3. Data Analyst")

choice = input("\nSelect an agent (1/2/3): ").strip()

if choice not in agents:
    print("\nInvalid selection. Please run again.")
    raise SystemExit(1)

agent_name, selected_agent = agents[choice]

# ==========================================
# 7. Get User Question
# ==========================================

question = input("\nEnter your question: ").strip()

if not question:
    print("\nQuestion cannot be empty.")
    raise SystemExit(1)

# ==========================================
# 8. Create a Task
# ==========================================

custom_task = Task(
    description=(
        f"Answer the following question: {question}. "
        "Explain the answer clearly for a beginner. "
        "Use relevant practical examples."
    ),

    expected_output=(
        "A clear and structured explanation "
        "with relevant examples."
    ),

    agent=selected_agent
)

# ==========================================
# 9. Create a Crew
# ==========================================

custom_crew = Crew(
    agents=[selected_agent],
    tasks=[custom_task],
    process=Process.sequential,
    verbose=True
)

# ==========================================
# 10. Execute the Selected Agent
# ==========================================

print("\n====================================")
print(f"Selected Agent: {agent_name}")
print("====================================")

result = custom_crew.kickoff()

print("\n====================================")
print("          AGENT RESPONSE")
print("====================================\n")

print(result.raw)

print("\n====================================")
print("        EXPERIMENT COMPLETED")
print("====================================")
