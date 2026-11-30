
from crewai import Agent, Task, Crew, Process, LLM

# ==========================================
# 1. CONNECT TO LOCAL OLLAMA MODEL
# ==========================================

local_llm = LLM(
    model="ollama/tinyllama",
    base_url="http://localhost:11434",
    temperature=0.3,
    timeout=180
)

# ==========================================
# 2. CREATE AGENT 1 - RESEARCH ANALYST
# ==========================================

researcher = Agent(
    role="AI Research Analyst",
    goal=(
        "Prepare a clear and informative overview "
        "of the given AI topic."
    ),
    backstory=(
        "You are an AI research analyst who explains "
        "technical topics, important concepts and "
        "real-world applications in a structured way."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ==========================================
# 3. CREATE AGENT 2 - EVALUATOR
# ==========================================

evaluator = Agent(
    role="AI Research Evaluator",
    goal=(
        "Evaluate the research findings and identify "
        "the benefits, challenges and practical implications."
    ),
    backstory=(
        "You are an experienced technology analyst. "
        "You examine information carefully and identify "
        "opportunities, limitations and useful insights."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ==========================================
# 4. CREATE AGENT 3 - REPORT WRITER
# ==========================================

report_writer = Agent(
    role="Professional Report Writer",
    goal=(
        "Prepare a well-organized final report by "
        "combining the research and evaluation findings."
    ),
    backstory=(
        "You are a professional technical writer who "
        "converts complex information into clear, "
        "structured reports for students and beginners."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# ==========================================
# 5. GET TOPIC FROM USER
# ==========================================

print("\n========================================")
print("       CREWAI MULTI-AGENT SYSTEM")
print("========================================")

topic = input("\nEnter your research topic: ").strip()

if not topic:
    print("Topic cannot be empty.")
    raise SystemExit(1)

# ==========================================
# 6. CREATE TASK 1 - RESEARCH
# ==========================================

research_task = Task(
    description=(
        f"Prepare an informative overview of '{topic}'. "
        "Explain its meaning, important concepts, how it works, "
        "and at least three practical applications. "
        "Use clear and beginner-friendly language."
    ),
    expected_output=(
        "A structured research summary containing the definition, "
        "important concepts, working principles and applications."
    ),
    agent=researcher
)

# ==========================================
# 7. CREATE TASK 2 - EVALUATION
# ==========================================

evaluation_task = Task(
    description=(
        f"Evaluate the research findings about '{topic}'. "
        "Identify its major benefits, challenges, limitations "
        "and practical implications. Use the research task output "
        "as your primary context. Do not invent statistics or sources."
    ),
    expected_output=(
        "An evaluation containing benefits, challenges, "
        "limitations and practical insights."
    ),
    agent=evaluator,
    context=[research_task]
)

# ==========================================
# 8. CREATE TASK 3 - REPORT WRITING
# ==========================================

report_task = Task(
    description=(
        f"Prepare a complete report about '{topic}' using "
        "the research and evaluation task outputs. "
        "Include a title, introduction, key concepts, applications, "
        "benefits, challenges and conclusion. "
        "Present the report in a clear and organized format."
    ),
    expected_output=(
        "A complete beginner-friendly report with clear headings, "
        "research findings, applications, benefits, challenges "
        "and a conclusion."
    ),
    agent=report_writer,
    context=[research_task, evaluation_task]
)

# ==========================================
# 9. CREATE THE CREW
# ==========================================

research_crew = Crew(
    agents=[
        researcher,
        evaluator,
        report_writer
    ],
    tasks=[
        research_task,
        evaluation_task,
        report_task
    ],
    process=Process.sequential,
    verbose=True
)

# ==========================================
# 10. EXECUTE THE CREW
# ==========================================

print("\n========================================")
print("       STARTING CREW EXECUTION")
print("========================================\n")

result = research_crew.kickoff()

# ==========================================
# 11. DISPLAY FINAL REPORT
# ==========================================

print("\n========================================")
print("          FINAL RESEARCH REPORT")
print("========================================\n")

print(result.raw)

print("\n========================================")
print("       EXPERIMENT COMPLETED")
print("=========================================")
