
from crewai import Agent, Task, Crew, Process, LLM

# ---------------------------------
# 1. Configure Ollama Local LLM
# ---------------------------------

local_llm = LLM(
    model="ollama/tinyllama",
    base_url="http://localhost:11434",
    temperature=0.3,
)

# ---------------------------------
# 2. Create an AI Agent
# ---------------------------------

learning_agent = Agent(
    role="AI Learning Assistant",

    goal="Explain Artificial Intelligence concepts "
         "in simple language with practical examples.",

    backstory="You are an experienced AI trainer "
              "who teaches beginners. You explain "
              "technical concepts in an easy-to-understand way.",

    llm=local_llm,

    verbose=True
)

# ---------------------------------
# 3. Create a Task
# ---------------------------------

learning_task = Task(
    description="Explain Generative AI. "
                "Include its meaning, how it works, "
                "three real-world applications, "
                "and one simple example.",

    expected_output="A beginner-friendly explanation "
                    "with a definition, working process, "
                    "three applications and one example.",

    agent=learning_agent
)

# ---------------------------------
# 4. Create a Crew
# ---------------------------------

learning_crew = Crew(
    agents=[learning_agent],

    tasks=[learning_task],

    process=Process.sequential,

    verbose=True
)

# ---------------------------------
# 5. Execute the Crew
# ---------------------------------

print("\n===================================")
print("       CREWAI - FIRST EXPERIMENT")
print("===================================\n")

result = learning_crew.kickoff()

print("\n===================================")
print("           FINAL ANSWER")
print("===================================\n")

print(result.raw)
