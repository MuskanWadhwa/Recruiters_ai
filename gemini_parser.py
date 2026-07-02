import json
import google.generativeai as genai

from config import GEMINI_API_KEY


genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")


def extract_job_information(job_description):

    prompt = f"""
You are an expert AI Recruiter.

Read the Job Description.

Extract ONLY valid JSON.

Return exactly this format.

{{
    "job_title":"",
    "must_have_skills":[],
    "good_to_have_skills":[],
    "soft_skills":[],
    "minimum_experience":0,
    "preferred_domains":[],
    "education":[],
    "keywords":[]
}}

Job Description

{job_description}

"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")

    return json.loads(text)