
from crewai import Agent, Task, Crew, Process, LLM

# ---------------------------------------
# 1. CONNECT TO THE LOCAL OLLAMA MODEL
# ---------------------------------------

local_llm = LLM(
    model="ollama/tinyllama",
    base_url="http://localhost:11434",
    temperature=0.3,
    timeout=180
)

# ---------------------------------------
# 2. CREATE AGENT 1 - TOPIC RESEARCHER
# ---------------------------------------

researcher = Agent(
    role="AI Topic Researcher",
    goal="Research AI topics and identify accurate, useful information for beginners.",
    backstory=(
        "You are an AI researcher who explains technical topics "
        "using simple language and practical examples."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ---------------------------------------
# 3. CREATE AGENT 2 - CONTENT WRITER
# ---------------------------------------

writer = Agent(
    role="Learning Content Writer",
    goal="Convert research information into clear and structured learning notes.",
    backstory=(
        "You are an educational content writer who creates "
        "easy-to-understand study material for students."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ---------------------------------------
# 4. GET TOPIC FROM THE USER
# ---------------------------------------

print("\n====================================")
print("       CREWAI TASK EXECUTION")
print("====================================")

topic = input("\nEnter an AI topic: ").strip()

if not topic:
    print("Topic cannot be empty.")
    raise SystemExit(1)

# ---------------------------------------
# 5. CREATE TASK 1 - RESEARCH
# ---------------------------------------

research_task = Task(
    description=(
        f"Research the topic '{topic}'. "
        "Explain its meaning, how it works, its important features, "
        "and three real-world applications. "
        "Use beginner-friendly language."
    ),
    expected_output=(
        "A structured research summary containing the definition, "
        "working process, important features, and three applications."
    ),
    agent=researcher
)

# ---------------------------------------
# 6. CREATE TASK 2 - WRITE NOTES
# ---------------------------------------

writing_task = Task(
    description=(
        f"Prepare beginner-friendly learning notes about '{topic}' "
        "using the research provided by the previous task. "
        "Organize the notes using a title, introduction, key points, "
        "practical examples, and a short conclusion. "
        "Do not simply copy the research. Make it easy for students to learn."
    ),
    expected_output=(
        "Well-organized learning notes with a title, introduction, "
        "key points, examples, and conclusion."
    ),
    agent=writer,
    context=[research_task]
)

# ---------------------------------------
# 7. CREATE THE CREW
# ---------------------------------------

learning_crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=True
)

# ---------------------------------------
# 8. EXECUTE THE TASKS
# ---------------------------------------

print("\nStarting task execution...\n")

result = learning_crew.kickoff()

# ---------------------------------------
# 9. DISPLAY THE FINAL OUTPUT
# ---------------------------------------

print("\n====================================")
print("          FINAL LEARNING NOTES")
print("====================================\n")

print(result.raw)

print("\n====================================")
print("       EXPERIMENT COMPLETED")
print("====================================")
