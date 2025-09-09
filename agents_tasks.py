# agents_tasks.py
from crewai import Agent, Task
from config import llm, search_tool

# Define streamlined agents
research_agent = Agent(
    role="Research Agent",
    goal="Research company industry, offerings, and competitors.",
    backstory="Expert in market and competitor analysis using web searches.",
    tools=[search_tool],
    llm=llm,
    verbose=False
)

use_case_agent = Agent(
    role="Use Case Agent",
    goal="Generate 3 AI/ML use cases for the company.",
    backstory="Specialist in AI/ML trends and use case creation.",
    tools=[search_tool],
    llm=llm,
    verbose=False
)

report_agent = Agent(
    role="Report Agent",
    goal="Compile a concise report with research, use cases, and resources.",
    backstory="Organizes information into a structured report.",
    llm=llm,
    verbose=False
)

# Define tasks with reformatted expected_output
def create_tasks(company):
    research_task = Task(
        description=f"Research {company}'s industry, key offerings, and two competitors using Tavily Search API. Format trends, challenges, opportunities, competitive landscape, role of AI, and competitor AI strategies with numbered lists and bullet-point subtopics.",
        expected_output=f"""
{company} Overview

Industry
Brief industry description.

Offerings
Core products/services.

Current Trends
1. Trend 1
   - Description of trend 1.
2. Trend 2
   - Description of trend 2.
3. Trend 3
   - Description of trend 3.
4. Trend 4
   - Description of trend 4.
5. Trend 5
   - Description of trend 5.

Challenges
1. Challenge 1
   - Description of challenge 1.
2. Challenge 2
   - Description of challenge 2.
3. Challenge 3
   - Description of challenge 3.
4. Challenge 4
   - Description of challenge 4.
5. Challenge 5
   - Description of challenge 5.

Opportunities
1. Opportunity 1
   - Description of opportunity 1.
2. Opportunity 2
   - Description of opportunity 2.
3. Opportunity 3
   - Description of opportunity 3.
4. Opportunity 4
   - Description of opportunity 4.
5. Opportunity 5
   - Description of opportunity 5.

Competitive Landscape
1. Landscape point 1
   - Description of point 1.
2. Landscape point 2
   - Description of point 2.
3. Landscape point 3
   - Description of point 3.
4. Landscape point 4
   - Description of point 4.

Role of AI
1. AI role 1
   - Description of AI role 1.
2. AI role 2
   - Description of AI role 2.
3. AI role 3
   - Description of AI role 3.
4. AI role 4
   - Description of AI role 4.
5. AI role 5
   - Description of AI role 5.

AI Strategies of Competitors
1. Competitor 1
   - AI strategy description.
2. Competitor 2
   - AI strategy description.
""",
        agent=research_agent
    )

    use_case_task = Task(
        description=f"Generate 3 AI/ML use cases for {company} based on its industry. Each use case should include objective, AI application, and benefit. Use numbered lists with bullet-point subtopics.",
        expected_output=f"""
AI/ML Use Cases
1. Use Case 1: Personalized Recommendations
   - Objective: Describe objective.
   - AI Application: Describe AI application.
   - Benefit: Describe benefit.
2. Use Case 2: Enhanced Voice Assistant
   - Objective: Describe objective.
   - AI Application: Describe AI application.
   - Benefit: Describe benefit.
3. Use Case 3: Advanced Image Processing
   - Objective: Describe objective.
   - AI Application: Describe AI application.
   - Benefit: Describe benefit.
""",
        agent=use_case_agent,
        context=[research_task]
    )

    report_task = Task(
        description=f"Compile a concise report for {company} with industry overview, 3 use cases, and one dataset per use case from Kaggle, Hugging Face, or GitHub. Use numbered lists and make dataset links clickable with blue color styling.",
        expected_output=f"""
AI Use Case Report for {company}

Industry Overview
<Output from research_task>

AI/ML Use Cases
<Output from use_case_task>

1. Use Case 1
   - https://www.kaggle.com/datasets/example-dataset (clickable, blue)
   - https://huggingface.co/datasets/example-dataset (clickable, blue)
   - https://github.com/example/dataset (clickable, blue)
2. Use Case 2
   - https://www.kaggle.com/datasets/example-dataset (clickable, blue)
   - https://huggingface.co/datasets/example-dataset (clickable, blue)
   - https://github.com/example/dataset (clickable, blue)
3. Use Case 3
   -  https://www.kaggle.com/datasets/example-dataset (clickable, blue)
   - https://huggingface.co/datasets/example-dataset (clickable, blue)
   - https://github.com/example/dataset (clickable, blue)
""",
        agent=report_agent,
        context=[research_task, use_case_task]
    )

    return [research_task, use_case_task, report_task]