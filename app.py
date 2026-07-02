from utils import read_docx

from config import JOB_DESCRIPTION

from gemini_parser import extract_job_information

from candidate_loader import load_candidates

from candidate_parser import build_candidate_profile

from embedding import candidate_embedding
from embedding import job_embedding

from faiss_db import CandidateVectorDB


def main():

    print("=" * 60)
    print("READING JOB DESCRIPTION")
    print("=" * 60)

    job_text = read_docx(JOB_DESCRIPTION)

    requirements = extract_job_information(job_text)

    print(requirements)

    print()

    print("=" * 60)
    print("GENERATING JOB EMBEDDING")
    print("=" * 60)

    job_vector = job_embedding(job_text)

    print("Embedding Shape :", job_vector.shape)

    print()

    print("=" * 60)
    print("LOADING CANDIDATES")
    print("=" * 60)

    candidates = load_candidates()

    print(f"Total Candidates : {len(candidates)}")

    print()

    print("=" * 60)
    print("BUILDING VECTOR DATABASE")
    print("=" * 60)

    vector_db = CandidateVectorDB()

    candidate_profiles = {}

    for candidate in candidates:

        profile = build_candidate_profile(candidate)

        candidate_profiles[profile["candidate_id"]] = profile

        embedding = candidate_embedding(profile)

        vector_db.add(
            profile["candidate_id"],
            embedding
        )

    print("Vector Database Created")

    print()

    print("=" * 60)
    print("SEARCHING TOP MATCHES")
    print("=" * 60)

    top_candidates = vector_db.search(
        job_vector,
        top_k=10
    )

    for rank, result in enumerate(top_candidates, start=1):

        profile = candidate_profiles[result["candidate_id"]]

        print()

        print(f"Rank : {rank}")

        print("Candidate :", profile["name"])

        print("Experience :", profile["experience"])

        print("Score :", round(result["semantic_score"], 4))

        print("Skills :", profile["skills"])


if __name__ == "__main__":
    main()