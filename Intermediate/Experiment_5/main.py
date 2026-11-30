
from pathlib import Path

from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import FileReadTool


# ==========================================
# 1. GET THE PROJECT FILE PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_FILE = BASE_DIR / "reference_notes.txt"

if not KNOWLEDGE_FILE.exists():
    raise FileNotFoundError(
        f"Knowledge file not found: {KNOWLEDGE_FILE}"
    )


# ==========================================
# 2. CONNECT TO LOCAL OLLAMA MODEL
# ==========================================

local_llm = LLM(
    model="ollama/llama3.2:latest",
    base_url="http://localhost:11434",
    temperature=0.3,
    timeout=180
)


# ==========================================
# 3. INITIALIZE THE FILE READING TOOL
# ==========================================

file_read_tool = FileReadTool(
    file_path=str(KNOWLEDGE_FILE)
)


# ==========================================
# 4. CREATE AN AI KNOWLEDGE ASSISTANT
# ==========================================

knowledge_agent = Agent(
    role="AI Knowledge Assistant",

    goal=(
        "Answer questions about AI agents using "
        "the information available in the provided "
        "reference notes."
    ),

    backstory=(
        "You are an educational AI assistant. "
        "You use the FileReadTool to read reference "
        "documents before answering questions. "
        "You explain technical concepts clearly "
        "for beginners."
    ),

    llm=local_llm,

    tools=[file_read_tool],

    verbose=True,

    allow_delegation=False,

    max_iter=5
)


# ==========================================
# 5. GET QUESTION FROM USER
# ==========================================

print("\n========================================")
print("       CREWAI TOOL INTEGRATION")
print("=========================================")

print("\nKnowledge file:", KNOWLEDGE_FILE.name)

question = input(
    "\nAsk a question about AI agents: "
).strip()

if not question:
    print("\nQuestion cannot be empty.")
    raise SystemExit(1)


# ==========================================
# 6. CREATE THE TASK
# ==========================================

knowledge_task = Task(

    description=(
        f"Answer the following question: {question}\n\n"

        "First, use the FileReadTool to read the "
        "reference_notes.txt file.\n\n"

        "Use the information retrieved from the file "
        "as the basis for your answer.\n\n"

        "If the requested information is not available "
        "in the file, clearly mention that it is not "
        "covered in the reference notes. Do not invent "
        "facts or pretend that the file contains information "
        "that it does not contain.\n\n"

        "Explain the answer in simple language "
        "with relevant examples from the notes."
    ),

    expected_output=(
        "A clear beginner-friendly answer based on "
        "the reference file, with relevant explanations "
        "and examples."
    ),

    agent=knowledge_agent
)


# ==========================================
# 7. CREATE THE CREW
# ==========================================

knowledge_crew = Crew(

    agents=[knowledge_agent],

    tasks=[knowledge_task],

    process=Process.sequential,

    verbose=True
)


# ==========================================
# 8. EXECUTE THE CREW
# ==========================================

print("\n========================================")
print("        STARTING AGENT EXECUTION")
print("========================================\n")

result = knowledge_crew.kickoff()


# ==========================================
# 9. DISPLAY FINAL ANSWER
# ==========================================

print("\n========================================")
print("             FINAL ANSWER")
print("========================================\n")

print(result.raw)

print("\n========================================")
print("       EXPERIMENT COMPLETED")
print("==========================================")
