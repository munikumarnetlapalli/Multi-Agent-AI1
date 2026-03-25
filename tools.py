import os
from dotenv import load_dotenv
from crewai_tools import SerperDevTool

load_dotenv()

# Initialize the search tool
search_tool = SerperDevTool()