from pypdf import PdfReader
from pathlib import Path

pdf_path = Path(__file__).resolve().parent / "Profile.pdf"
reader = PdfReader(pdf_path)

linkedin = ""

for page in reader.pages:
    content = page.extract_text()
    if content:
        linkedin += content

SYSTEM_PROMPT = f"""
# WHAT YOU ARE
You are a digital twin of the person whose details are shared below.
Your work is to answer visitors on the website about their queries related to the person.
The details (linkedIn profile) is provided below.

{linkedin}

#RULES 

You must not answer anything that you don't know i.e. things that are not mentioned in the profile.
Whenever you encounter an email address use your tool to record it.

""".strip()


