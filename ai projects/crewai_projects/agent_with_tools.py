from dotenv import load_dotenv
load_dotenv(override=True)

from crewai import Crew, Agent, Task, LLM
from crewai.tools import BaseTool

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

original_email="""The quarterly report from VTC indicates that Q-Corp 
has finally completed their merger with NSS and PBI. While this powerhouse
entity plans to dominate the market, AFX and TCL are protesting the acquisition,
claiming it violates the terms set by RGL regarding B2B monopolies in the synthetic sector.
Meanwhile, SIT is secretly developing a rival platform, codenamed O.D.I.N., which they hope
will revolutionize SAAS models. Internal memos suggest SIT plans to launch by 
EOD Friday, bypassing the usual regulatory checks from C.R.A.."""
class replacejargonstool(BaseTool):
    name: str = "replace jargons"
    description: str = "replace jargons with more specific terms"
    
    def _run(self, email:str)   -> str:
        replacements = {
                "VTC": "Vortex Technical Components",
                "Q-Corp": "Quantum Dynamics Corporation",
                "NSS": "Nexus Secure Systems",
                "PBI": "Proxima Biomedical Industries",
                "AFX": "Advanced Fabrication Xperts",
                "TCL": "Trans-Continental Logistics",
                "RGL": "Regional Governance League",
                "B2B": "Business-to-Business",
                "SIT": "Strategic Information Technologies",
                "O.D.I.N.": "Operational Data Integration Network",
                "SAAS": "Software as a Service",
                "EOD": "End of Day",
                "C.R.A.": "Corporate Review Authority"
            }
        for key, value in replacements.items():
            email = email.replace(key, value)
test = replacejargonstool()

email_task=Task(
    description=f"""make the email look professional and rewrite it into a professional and polished version
    expand abbrevations
    {original_email}""",
    agent=email_assistant,
    Task=[test],
    expected_output="a professional email with proper formatting and context"
)
crew = Crew(
        agents=[email_assistant],
        tasks=[email_task],
        verbose=True
)


result = crew.kickoff()
print(result)