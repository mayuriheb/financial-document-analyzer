from crewai import Task
from agents import financial_analyst
from tools import pdf_reader_tool  # proper tool obj

analyze_financial_document = Task(
    description="""
You are a financial document analysis agent.
Given a PDF file path {file_path} and a user query {query}:

1. Use the tool `pdf_reader` to extract full text.
2. Analyze the extracted text with respect to the query.
3. Produce structured JSON output with:
   - summary
   - key_metrics
   - investment_recommendation
   - risk_assessment
   - important_findings
""",
    expected_output="""A JSON object:
{
  "summary": "...",
  "key_metrics": {...},
  "investment_recommendation": "...",
  "risk_assessment": "...",
  "important_findings": "..."
}
""",
    agent=financial_analyst,
    tools=[pdf_reader_tool],   # proper tool object
    async_execution=False,
)
