import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	FileReadTool,
	SerperDevTool,
	ScrapeWebsiteTool
)





@CrewBase
class AiRecruitmentAutomationPipelineCrew:
    """AiRecruitmentAutomationPipeline crew"""

    
    @agent
    def talent_acquisition_manager(self) -> Agent:
        
        return Agent(
            config=self.agents_config["talent_acquisition_manager"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def job_description_analyzer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["job_description_analyzer"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def candidate_sourcing_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["candidate_sourcing_agent"],
            
            
            tools=[				SerperDevTool(),
				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def resume_parsing_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["resume_parsing_agent"],
            
            
            tools=[				ScrapeWebsiteTool(),
				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def email_outreach_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["email_outreach_agent"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def candidate_engagement_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["candidate_engagement_agent"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def interview_scheduling_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["interview_scheduling_agent"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def pipeline_analytics_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["pipeline_analytics_agent"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def resume_screening_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["resume_screening_agent"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
                
            ),
            
        )
    

    
    @task
    def orchestrate_recruitment_pipeline(self) -> Task:
        return Task(
            config=self.tasks_config["orchestrate_recruitment_pipeline"],
            markdown=False,
            
            
        )
    
    @task
    def analyze_job_requirements(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_job_requirements"],
            markdown=False,
            
            
        )
    
    @task
    def source_candidates_online(self) -> Task:
        return Task(
            config=self.tasks_config["source_candidates_online"],
            markdown=False,
            
            
        )
    
    @task
    def parse_candidate_information(self) -> Task:
        return Task(
            config=self.tasks_config["parse_candidate_information"],
            markdown=False,
            
            
        )
    
    @task
    def screen_and_rank_candidates(self) -> Task:
        return Task(
            config=self.tasks_config["screen_and_rank_candidates"],
            markdown=False,
            
            
        )
    
    @task
    def send_outreach_emails(self) -> Task:
        return Task(
            config=self.tasks_config["send_outreach_emails"],
            markdown=False,
            
            
        )
    
    @task
    def engage_with_candidates(self) -> Task:
        return Task(
            config=self.tasks_config["engage_with_candidates"],
            markdown=False,
            
            
        )
    
    @task
    def schedule_interviews(self) -> Task:
        return Task(
            config=self.tasks_config["schedule_interviews"],
            markdown=False,
            
            
        )
    
    @task
    def generate_pipeline_analytics(self) -> Task:
        return Task(
            config=self.tasks_config["generate_pipeline_analytics"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the AiRecruitmentAutomationPipeline crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


