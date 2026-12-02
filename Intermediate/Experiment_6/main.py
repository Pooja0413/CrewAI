
from crewai import Agent, Task, Crew, Process, LLM

# --------------------------------------------------
# 1. Configure the local Ollama LLM
# --------------------------------------------------

local_llm = LLM(
    model="ollama/llama3.2:latest",
    base_url="http://localhost:11434",
    temperature=0.3,
    timeout=180
)

# --------------------------------------------------
# 2. Create specialist agents
# --------------------------------------------------

research_analyst = Agent(
    role="Project Research Analyst",
    goal=(
        "Identify the requirements and important features "
        "of an AI-powered student attendance management system."
    ),
    backstory=(
        "You are an experienced business analyst who understands "
        "educational institutions and their attendance management needs."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

technical_architect = Agent(
    role="Technical Architect",
    goal=(
        "Design a suitable technical architecture for an "
        "AI-powered student attendance management system."
    ),
    backstory=(
        "You are a software architect experienced in Python, "
        "databases, web applications and AI-based systems."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

project_planner = Agent(
    role="Project Planner",
    goal=(
        "Prepare a practical development roadmap with phases, "
        "deliverables and estimated timelines."
    ),
    backstory=(
        "You are an experienced IT project manager who creates "
        "realistic project plans for software development teams."
    ),
    llm=local_llm,
    verbose=True,
    allow_delegation=False
)

# --------------------------------------------------
# 3. Define tasks
#    No agent is assigned directly.
#    The manager will delegate these tasks.
# --------------------------------------------------

research_task = Task(
    description=(
        "Analyze the project requirement: {project_topic}. "
        "Identify the target users, major problems, functional "
        "requirements, non-functional requirements and essential features."
    ),
    expected_output=(
        "A structured requirements analysis covering users, "
        "problems, functional requirements and essential features."
    )
)

architecture_task = Task(
    description=(
        "Design the technical architecture for {project_topic}. "
        "Recommend a suitable frontend, backend, database, AI components "
        "and explain how the main components communicate."
    ),
    expected_output=(
        "A technical architecture proposal with recommended technologies "
        "and a description of the system components."
    )
)

planning_task = Task(
    description=(
        "Create a development roadmap for {project_topic}. "
        "Divide the project into development phases. Include key activities, "
        "deliverables, testing and an estimated timeline."
    ),
    expected_output=(
        "A practical project roadmap with phases, activities, "
        "deliverables and estimated timelines."
    )
)

# --------------------------------------------------
# 4. Create a hierarchical crew
# --------------------------------------------------

project_crew = Crew(
    agents=[
        research_analyst,
        technical_architect,
        project_planner
    ],
    tasks=[
        research_task,
        architecture_task,
        planning_task
    ],
    process=Process.hierarchical,
    manager_llm=local_llm,
    verbose=True,
    max_iter=15
)

# --------------------------------------------------
# 5. Execute the crew
# --------------------------------------------------

if __name__ == "__main__":

    print("\n========================================")
    print(" HIERARCHICAL AI PROJECT PLANNING CREW")
    print("========================================\n")

    result = project_crew.kickoff(
        inputs={
            "project_topic": (
                "AI-powered Student Attendance Management System"
            )
        }
    )

    print("\n========================================")
    print(" FINAL PROJECT PLAN")
    print("========================================\n")

    print(result.raw)
