import os
from dotenv import load_dotenv
load_dotenv()

import fitz

from crewai.tools import BaseTool
from pydantic import BaseModel, Field

# 1) Schema for PDF reading
class PdfReadInput(BaseModel):
    file_path: str = Field(..., description="Path to PDF file")

# 2) Custom tool class
class PdfReaderTool(BaseTool):
    name: str = "pdf_reader"
    description: str = "Reads text content from a PDF file"
    args_schema: type[PdfReadInput] = PdfReadInput

    def _run(self, file_path: str) -> str:
        try:
            doc = fitz.open(file_path)
        except Exception as e:
            return f"Error opening PDF: {e}"

        text = ""
        for page in doc:
            raw = page.get_text()
            lines = [line.strip() for line in raw.splitlines() if line.strip()]
            text += "\n".join(lines) + "\n"
        doc.close()
        return text

    async def _arun(self, file_path: str) -> str:
        return self._run(file_path)

# 3) Create tool instance
pdf_reader_tool = PdfReaderTool()

