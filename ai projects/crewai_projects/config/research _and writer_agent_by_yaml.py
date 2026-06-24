from dotenv import load_dotenv
load_dotenv(override=True)

from crewai import Crew, Agent, Task, LLM
from crewai.tools import BaseTool
from crewai_tools import SerperDevTool
from crewai.project import CrewBase, agent, task, crew

llm = LLM(
        model="openrouter/meta-llama/llama-3-8b-instruct",
)
topic = input("Enter topic: ")
@CrewBase
class BlogCrew():

    agents_config = "agents.yaml"
    tasks_config = "tasks.yaml"

    
    @agent
    def researcher(self):
        config = self.agents_config["researcher"]
        return Agent(
            role=config["role"],
            goal=config["goal"].format(topic=topic),
            backstory=config["backstory"],
            llm=llm,
            verbose=True
        )

    @agent
    def writer(self):
        config = self.agents_config["writer"]
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=llm,
            verbose=True
        )    


    

    @task
    def research_task(self):
        config = self.tasks_config["research_task"]
        return Task(
            name=config["name"], 
            description=config["description"].format(topic=topic),
            expected_output=config["expected_output"],
            agent=self.researcher()
        )

    @task
    def writing_task(self):
        config = self.tasks_config["writing_task"]
        return Task(
            name=config["name"],  
            description=config["description"].format(topic=topic),
            expected_output=config["expected_output"],
            agent=self.writer()
        )

 
    @crew
    def crew(self):
        return Crew(
            agents=[self.researcher(), self.writer()],
            tasks=[self.research_task(), self.writing_task()],
            verbose=True
        )



if __name__ == "__main__":
    result = BlogCrew().crew().kickoff() 
    print("\nFINAL OUTPUT:\n")
    print(result)