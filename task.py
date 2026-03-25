from crewai import Task

class AIAgentTasks:
    def research_task(self, agent, topic):
        return Task(
            description=f'Search for the latest 2026 breakthroughs in {topic}. Focus on technical architecture and industry impact.',
            expected_output='A comprehensive 4-paragraph research summary with verified sources.',
            agent=agent
        )

    def blog_task(self, agent, topic):
        return Task(
            description=f'Convert the research into a technical blog post for {topic}. Include a "Why it matters" section.',
            expected_output='A 600-word blog post in Markdown format with a professional H1 title.',
            agent=agent
        )

    def email_task(self, agent, topic):
        return Task(
            description=f'Write a summary email regarding the {topic} research for the management team.',
            expected_output='A professional email draft with a clear subject line and bulleted insights.',
            agent=agent
        )