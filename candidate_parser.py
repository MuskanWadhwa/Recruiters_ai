def get_candidate_features(candidate):

    skills=[]

    for skill in candidate["skills"]:

        skills.append(skill["name"])

    return {

        "id":candidate["candidate_id"],

        "experience":candidate["profile"]["years_of_experience"],

        "skills":skills,

        "summary":candidate["profile"]["summary"],

        "headline":candidate["profile"]["headline"],

        "career":" ".join(
            [
                x["description"]
                for x in candidate["career_history"]
            ]
        ),

        "signals":candidate["redrob_signals"]

    }