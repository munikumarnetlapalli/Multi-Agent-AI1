# Multi-Agent AI Orchestration System 🤖

An advanced Multi-Agent AI system that orchestrates autonomous **Researcher**, **Writer**, and **Communicator** agents using **CrewAI** and **Google Gemini 1.5 Flash**. This system automates the full lifecycle of information management—transforming raw internet data into polished professional content and executive reports.

## 📄 Project Description

This project demonstrates a sophisticated **Agentic Workflow** where specialized AI personas collaborate sequentially to solve complex tasks. Unlike standard chatbots, this system mimics a corporate department:

1.  **Research:** The *Senior Research Analyst* performs real-time web scraping to find verified facts and technical breakthroughs.
2.  **Creation:** The *Tech Content Strategist* processes the research into SEO-optimized Markdown blog posts.
3.  **Communication:** The *Internal Communications Lead* summarizes the output into high-impact executive emails.

### 🛠️ Key Engineering Highlights
- **Type-Safe Architecture:** Built with CrewAI 1.x and Pydantic validation for robust agent-to-agent communication.
- **Firewall Optimization:** Configured to bypass restricted networks (DNS Errno 11001) by disabling non-essential telemetry.
- **Role-Based Intelligence:** Each agent is assigned a specific backstory and goal to minimize hallucinations and maximize accuracy.

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- [Google AI Studio Key](https://aistudio.google.com/) (Gemini API)
- [Serper.dev Key](https://serper.dev/) (Search API)

### 2. Installation
```bash
# Clone the repository
git clone [https://github.com/yourusername/ai-agent-orchestration.git](https://github.com/yourusername/ai-agent-orchestration.git)
cd ai-agent-orchestration

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
.\venv\Scripts\activate   # Windows

# Install dependencies
pip install crewai crewai-tools langchain-google-genai python-dotenv
3. Configuration
Create a .env file in the root directory:

Code snippet
GOOGLE_API_KEY=your_gemini_key_here
SERPER_API_KEY=your_serper_key_here
OTEL_SDK_DISABLED=true
###4. Usage
Bash
python main.py
###📈 Technical Implementation Details
Framework: CrewAI (Multi-agent orchestration)

Model: Google Gemini 3.0  (via crewai.LLM)

Search Engine: Serper.dev API

Process Flow: Sequential (Researcher ➡️ Writer ➡️ Communicator)
###📈 Technical Stack
Orchestration Framework: CrewAI 1.x

Inference Engine: Google Gemini 3.0 Flash (via crewai.LLM)

Search Tool: Serper.dev API

Execution Logic: Sequential Process Management


