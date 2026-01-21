
# Financial Document Analyzer - Debug Assignment Solution

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents.

Demo: API Running
Health check:
GET http://127.0.0.1:8000/
Example response:
{"message": "Financial Document Analyzer API is running"}

 Bugs Found and Fixes
•	main.py

1.	Issue: API Handler Function Name Collision
Description:
The route handler was named analyze_financial_document, which conflicted with the imported task function of the same name from task.py and prevented proper task execution.
Fix:
Renamed the route function to analyze_financial_document_api to avoid shadowing and allow the original task function to be used.

2.	Issue: Missing Document Data in Crew Input
Description:
Only the query string was being passed to the Crew workflow. The file path was omitted, so the agents never received the PDF content.
Fix:
Updated the API to include the file_path of the uploaded PDF in the input passed to financial_crew.kickoff.


3.	Issue: Blocking Async Event Loop

Description:
The run_crew(...) call was blocking inside the async endpoint, causing FastAPI to hang while processing.
Fix:
Wrapped the blocking call with await asyncio.to_thread(...) using functools.partial to keep the async event loop responsive.

•	task.py

1.	Issue: Task Prompt Encouraged Hallucination
Description:
Original tasks included instructions that encouraged made-up content (random URLs, contradictions). This produced outputs that were neither grounded nor useful.
Fix:
Rewrote task descriptions to focus the model on reading and analyzing the actual PDF content.

2.	Issue: Task Did Not Use Uploaded PDF Path
Description:
Although the API passed file_path, the task definitions never referenced it.
Fix:
Updated tasks to explicitly include {file_path} and instruct the model to extract and analyze the document.

3.	Issue: No Expected Output Format
Description:
Original tasks didn’t specify any output structure, leading to free-form text responses.
Fix:
Added a strict JSON schema requirement with keys:
•	summary
•	key_metrics
•	investment_recommendation
•	risk_assessment
•	important_findings

4.	Issue: Multiple Redundant Tasks
Description:
There were several unclear or unused task definitions that didn’t align with the actual workflow.
Fix:
Focused on a single main task with clear responsibilities and structured output.

•	agents.py

1.	Issue: Agent Didn’t Use PDF Content
Description:
Original prompt didn’t instruct the agent to extract and interpret PDF content, leading to meaningless outputs.
Fix:
Rewrote agent definitions to explicitly use the PDF reader tool and generate structured JSON output.

•	tools.py

1.	Issue: Undefined/Incorrect Tool Reference
Description:
The original tools.py referenced an undefined class Pdf and could not extract real PDF content, making analysis impossible.
Fix:
Rewrote the PDF reader tool using PyMuPDF (fitz) and created a valid tool object that reads PDF text into a structured dictionary form.




Setup & Installation
Follow these steps to run the project locally:
1.	Clone the repository
git clone https://github.com/<your-username>/<your-repo>.git
cd financial-document-analyzer-debug

2.	Create a Python 3.11 virtual environment
python3.11 -m venv env

3.	Activate the environment
Windows (PowerShell):
.\env\Scripts\Activate
macOS / Linux:
source env/bin/activate

4.	Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

5.	Create a .env file in project root
.env
Add your OpenAI key:
OPENAIKEY_REMOVEDYOUR_OPENAI_API_KEY

6.	Start the server
uvicorn main:app --reload

API Documentation
 GET /
Description: Health check endpoint
Response:
{"message":"Financial Document Analyzer API is running"}

POST /analyze
Description: Analyze uploaded financial document
Form Data:
Field	Type	Description
file	file	PDF to analyze
query	string	Instruction or question about the document
Example (cURL):
curl -X POST http://127.0.0.1:8000/analyze \
  -F "file=@/path/to/TSLA-Q2-2025-Update.pdf" \
  -F "query=Summarize key metrics and investment insights"

Expected Response:
{
  "status": "success",
  "query": "Summarize key metrics and investment insights",
  "analysis": {
    "summary": "...",
    "key_metrics": { ... },
    "investment_recommendation": "...",
    "risk_assessment": "...",
    "important_findings": "..."
  },
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}

Folder Structure
financial-document-analyzer-debug/
├── agents.py
├── main.py
├── task.py
├── tools.py
├── requirements.txt
├── .env
├── data/                     # stored upload files
├── env/                      # Python venv
└── README.md


# Debug-Challenge

