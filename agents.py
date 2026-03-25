import os
from crewai import Agent, LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

load_dotenv()

# 1. Correct way to initialize the Tool for CrewAI 1.x
search_tool = SerperDevTool()

# 2. Correct way to initialize Gemini for CrewAI 1.x
# This fixes the 'llm.is-instance[BaseLLM]' error
gemini_llm = LLM(
    model="gemini-3-flash-preview",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

class AIAgentTeam:
    def researcher(self):
        return Agent(
            role='Senior Research Analyst',
            goal='Uncover cutting-edge developments in {topic}',
            backstory='Expert at finding verified technical insights and industry trends.',
            tools=[search_tool],
            llm=gemini_llm,
            verbose=True,
            allow_delegation=False
        )

    def writer(self):
        return Agent(
            role='Tech Content Strategist',
            goal='Write a compelling technical blog post about {topic}',
            backstory='Specialist in transforming complex research into engaging articles.',
            llm=gemini_llm,
            verbose=True,
            allow_delegation=False
        )

    def communicator(self):
        return Agent(
            role='Internal Communications Lead',
            goal='Draft a professional summary email about {topic}',
            backstory='Expert in executive communication and concise technical reporting.',
            llm=gemini_llm,
            verbose=True,
            allow_delegation=False
        )