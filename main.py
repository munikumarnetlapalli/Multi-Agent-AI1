from crewai import Task, Crew, Process
from agents import AIAgentTeam

# Initialize the Team
team = AIAgentTeam()

# Define the Agents
researcher = team.researcher()
writer = team.writer()
email_agent = team.communicator()

# Set the Topic
topic_input = "Agentic Workflows in Python 2026"

# Define Tasks
research_task = Task(
    description=f'Research the latest breakthroughs in {topic_input}. Focus on Python frameworks.',
    expected_output='A report with 5 key insights and list of top 3 tools.',
    agent=researcher
)

blog_task = Task(
    description=f'Create a professional blog post in Markdown based on the research for {topic_input}.',
    expected_output='A complete blog post with H1, H2 headers and a conclusion.',
    agent=writer
)

email_task = Task(
    description=f'Draft a professional summary email for management regarding {topic_input}.',
    expected_output='A clean email draft with a subject line and key bullet points.',
    agent=email_agent
)

# Form the Crew
ai_crew = Crew(
    agents=[researcher, writer, email_agent],
    tasks=[research_task, blog_task, email_task],
    process=Process.sequential,
    verbose=True
)

# Execution
if __name__ == "__main__":
    print(f"### Kicking off the AI Agent System for: {topic_input} ###")
    result = ai_crew.kickoff()
    
    print("\n\n########################")
    print("## FINAL PROJECT OUTPUT ##")
    print("########################\n")
    print(result)
    # Save the final output to a file
with open("agent_output.txt", "w", encoding="utf-8") as file:
    file.write(str(result))

print("\n[SUCCESS] Final report saved to agent_output.txt")