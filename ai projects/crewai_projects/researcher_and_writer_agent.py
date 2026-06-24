from dotenv import load_dotenv
load_dotenv(override=True)

from crewai import Crew, Agent, Task, LLM
from crewai.tools import BaseTool
from crewai_tools import SerperDevTool
    

llm = LLM(
        model="openrouter/meta-llama/llama-3-8b-instruct",
)
topic = input("Enter topic: ")
researcher = Agent(
    role="Research Analyst",
    goal=f"Find accurate and relevant information about {topic}",
    tools=[SerperDevTool()],
    backstory="You are an expert researcher who gathers concise and useful insights.",
    llm=llm,
    verbose=True
)


writer = Agent(
    role="Content Writer",
    goal="Write a short engaging blog using research data",
    backstory="You are a professional blog writer who simplifies complex ideas.",
    llm=llm,
    verbose=True
)


research_task = Task(
    description=f"""
    Research the topic: {topic}.
    Provide key points, facts, and insights.
    """,
    expected_output="Bullet points with useful insights,new data of 2026",
    agent=researcher
)


writing_task = Task(
    description=f"""
    Write a blog on the topic: {topic} using the research provided by the researcher.
    """,
    expected_output="A clear, engaging blog with introduction, body, and conclusion (~150 words),and new data of 2026",
    agent=writer
)


crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    verbose=True
)


result = crew.kickoff()

print("\nFINAL OUTPUT:\n")
print(result)