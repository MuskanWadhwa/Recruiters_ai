def safe_get(data, keys, default=None):

    current = data

    for key in keys:

        if isinstance(current, dict):

            current = current.get(key, default)

        else:

            return default

    return current


def extract_skills(candidate):

    skills = []

    for skill in candidate.get("skills", []):

        if isinstance(skill, dict):

            name = skill.get("name")

            if name:

                skills.append(name)

        elif isinstance(skill, str):

            skills.append(skill)

    return skills


def extract_career(candidate):

    career = []

    history = candidate.get("career_history", [])

    for job in history:

        title = job.get("title", "")

        company = job.get("company", "")

        description = job.get("description", "")

        career.append(
            f"{title} at {company}. {description}"
        )

    return "\n".join(career)


def extract_education(candidate):

    education = []

    for edu in candidate.get("education", []):

        degree = edu.get("degree", "")

        institute = edu.get("institution", "")

        education.append(f"{degree} {institute}")

    return education


def extract_signals(candidate):

    return candidate.get("redrob_signals", {})


def build_candidate_profile(candidate):

    profile = {}

    profile["candidate_id"] = candidate.get("candidate_id")

    profile["name"] = safe_get(candidate, ["profile", "name"], "")

    profile["headline"] = safe_get(candidate, ["profile", "headline"], "")

    profile["summary"] = safe_get(candidate, ["profile", "summary"], "")

    profile["experience"] = safe_get(
        candidate,
        ["profile", "years_of_experience"],
        0,
    )

    profile["skills"] = extract_skills(candidate)

    profile["education"] = extract_education(candidate)

    profile["career"] = extract_career(candidate)

    profile["signals"] = extract_signals(candidate)

    return profile