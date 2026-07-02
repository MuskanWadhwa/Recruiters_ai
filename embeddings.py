import numpy as np

from sentence_transformers import SentenceTransformer

# Load model only once
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_candidate_text(profile):

    text = f"""
Name:
{profile['name']}

Headline:
{profile['headline']}

Summary:
{profile['summary']}

Experience:
{profile['experience']} Years

Skills:
{' '.join(profile['skills'])}

Education:
{' '.join(profile['education'])}

Career:
{profile['career']}
"""

    return text


def candidate_embedding(profile):

    text = create_candidate_text(profile)

    embedding = model.encode(
        text,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embedding.astype("float32")


def job_embedding(job_description):

    embedding = model.encode(
        job_description,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embedding.astype("float32")