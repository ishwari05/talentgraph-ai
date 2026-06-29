def skill_to_text(skill):
    return (
        f"{skill.get('name', '')} "
        f"{skill.get('proficiency', '')} "
        f"{skill.get('duration_months', 0)} months "
        f"{skill.get('endorsements', 0)} endorsements"
    )


def job_to_text(job):
    return (
        f"{job.get('title', '')} at {job.get('company', '')}. "
        f"{job.get('industry', '')}. "
        f"{job.get('description', '')}"
    )


def build_candidate_text(candidate):
    profile = candidate.get("profile", {})

    parts = [
        profile.get("headline", ""),
        profile.get("summary", ""),
        profile.get("current_title", ""),
        profile.get("current_industry", ""),
    ]

    skills = candidate.get("skills", [])
    parts.append("Skills: " + " | ".join(skill_to_text(s) for s in skills))

    career = candidate.get("career_history", [])
    parts.append("Career History: " + " | ".join(job_to_text(j) for j in career))

    education = candidate.get("education", [])
    edu_text = " | ".join(
        f"{e.get('degree', '')} {e.get('field_of_study', '')} {e.get('tier', '')}"
        for e in education
    )
    parts.append("Education: " + edu_text)

    return "\n".join(parts)