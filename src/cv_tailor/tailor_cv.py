import os
import json
from typing import List, Optional
from pypdf import PdfReader
from fpdf import FPDF
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate

class CVTailor:
    def __init__(self, api_key: str):
        self.llm_pro = ChatGoogleGenerativeAI(
            model="gemini-1.5-pro",
            google_api_key=api_key,
            temperature=0.2
        )
        self.llm_flash = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=api_key,
            temperature=0.1
        )

    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extracts text from the master CV PDF."""
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

    def tailor_cv_logic(self, master_cv_text: str, job_description: str) -> dict:
        """Uses Gemini 1.5 Pro to tailor the CV content."""
        prompt = ChatPromptTemplate.from_template("""
        You are an expert career coach and technical recruiter. 
        Your task is to tailor a CV based on a Master CV and a Job Description.
        
        Master CV Content:
        {master_cv}
        
        Job Description:
        {job_description}
        
        Objective:
        Focus heavily on the candidate's logistics data experience, specifically Snowflake and SQL from their time at SiCepat.
        Adjust the summary, highlights, and experience descriptions to align with the JD while maintaining honesty.
        
        Output format:
        Return a JSON object with the following structure:
        {{
            "name": "...",
            "contact": {{ "email": "...", "phone": "...", "linkedin": "..." }},
            "summary": "...",
            "experience": [
                {{
                    "company": "...",
                    "role": "...",
                    "period": "...",
                    "points": ["...", "..."]
                }}
            ],
            "skills": ["...", "..."]
        }}
        """)
        
        chain = prompt | self.llm_pro
        response = chain.invoke({
            "master_cv": master_cv_text,
            "job_description": job_description
        })
        
        # Simple extraction logic (assuming LLM returns JSON)
        try:
            return json.loads(response.content)
        except:
            # Fallback if LLM output isn't clean JSON
            print("Error parsing JSON from Gemini, attempting cleanup...")
            # Note: In production, robust JSON parsing or Pydantic output parsers should be used.
            content = response.content.replace("```json", "").replace("```", "").strip()
            return json.loads(content)

    def generate_pdf(self, cv_data: dict, output_path: str):
        """Generates a professional PDF from the tailored CV data."""
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        
        # Header
        pdf.cell(0, 10, cv_data["name"], ln=True, align="C")
        pdf.set_font("Arial", "", 10)
        contact = cv_data["contact"]
        contact_str = f"{contact['email']} | {contact['phone']} | {contact['linkedin']}"
        pdf.cell(0, 10, contact_str, ln=True, align="C")
        pdf.ln(5)
        
        # Summary
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Professional Summary", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, cv_data["summary"])
        pdf.ln(5)
        
        # Experience
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Professional Experience", ln=True)
        for exp in cv_data["experience"]:
            pdf.set_font("Arial", "B", 11)
            pdf.cell(0, 8, f"{exp['company']} - {exp['role']} ({exp['period']})", ln=True)
            pdf.set_font("Arial", "", 10)
            for point in exp["points"]:
                pdf.multi_cell(0, 5, f"• {point}")
            pdf.ln(2)
            
        # Skills
        pdf.ln(5)
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 10, "Skills", ln=True)
        pdf.set_font("Arial", "", 10)
        pdf.multi_cell(0, 5, ", ".join(cv_data["skills"]))
        
        pdf.output(output_path)

if __name__ == "__main__":
    # Example usage / Test
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Please set GOOGLE_API_KEY")
    else:
        tailor = CVTailor(api_key)
        # Placeholder for actual testing logic
        print("CVTailor initialized.")
