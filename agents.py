from crewai import Agent
from crewai.llm import LLM
from tools import pdf_reader_tool


llm = LLM(model="gpt-4.1", temperature=0.2)

financial_analyst = Agent(
    role="Financial Document Analyst",
    backstory=(
        "You are an expert financial analyst..."
    ),
    goal="""
Use pdf_reader tool to read the PDF at {file_path}, then analyze content relative to {query}
and produce JSON output.
""",
    llm=llm,
    tools=[pdf_reader_tool],  # use pdf_reader_tool
    verbose=True,
    memory=False,
    max_iter=3,
    max_rpm=20,
    allow_delegation=True
)

