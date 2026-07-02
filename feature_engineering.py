def feature_score(candidate, requirements):

    score=0

    candidate_skills=set(candidate["skills"])

    must_have=set(requirements["must_have_skills"])

    overlap=len(candidate_skills & must_have)

    score+=overlap*15

    score+=candidate["experience"]*2

    signals=candidate["signals"]

    if signals["open_to_work_flag"]:

        score+=15

    score+=signals["github_activity_score"]/10

    score+=signals["recruiter_response_rate"]*20

    score+=signals["interview_completion_rate"]*10

    return score