import faiss
import numpy as np


class CandidateVectorDB:

    def __init__(self, dimension=384):

        self.index = faiss.IndexFlatIP(dimension)

        self.candidate_ids = []

    def add(self, candidate_id, embedding):

        self.index.add(
            np.array([embedding]).astype("float32")
        )

        self.candidate_ids.append(candidate_id)

    def search(self, embedding, top_k=20):

        scores, indexes = self.index.search(
            np.array([embedding]).astype("float32"),
            top_k
        )

        results = []

        for score, idx in zip(scores[0], indexes[0]):

            if idx == -1:
                continue

            results.append({

                "candidate_id": self.candidate_ids[idx],

                "semantic_score": float(score)

            })

        return results