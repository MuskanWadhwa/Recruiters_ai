import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

JOB_DESCRIPTION = "data/job_description.docx"

CANDIDATE_DATA = "data/candidates.jsonl"

OUTPUT_FILE = "output/submission.csv"