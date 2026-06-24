from dotenv import load_dotenv
load_dotenv(override=True)

from crewai import Crew, Agent, Task, LLM

llm = LLM(
        model="openrouter/meta-llama/llama-3-8b-instruct",
)
email_assistant= Agent(
    role="email agent", 
    goal="write professional emails",
    backstory="a highly experienced communicator and an expert in email writing",
    verbose=True,
    llm = llm
)
original_email="""I’m writing to provide a quick update on the [Project Name] progress.
We have successfully completed the initial research phase and are currently
moving into the design stage as scheduled. I’ll have the draft report ready 
for your review by this Friday, and I’ll send a calendar invite shortly for us 
to discuss it next week. Please let me know if you have any questions in the meantime."""
email_task=Task(
    description=f"""make the email look professional and rewrite it into a professional and polished version
    expand abbrevations
    {original_email}""",
    agent=email_assistant,
    expected_output="a professional email with proper formatting and context"
)
crew = Crew(
        agents=[email_assistant],
        tasks=[email_task],
        verbose=True
)
result = crew.kickoff()
print(result)