# pyrefly: ignore [missing-import]
from docx import Document

doc = Document(
    "/Users/ishwaripandit05/Documents/projects/talentgraph-ai/data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/job_description.docx"
)

text = "\n".join(
    p.text
    for p in doc.paragraphs
    if p.text.strip()
)

print(text)