import re


class MatchingModel:
    def _normalize_skill(self, skill: str) -> str:
        return re.sub(r"[^a-z0-9+#]+", " ", skill.lower()).strip()

    def _parse_skill_list(self, skills: list[str]) -> list[str]:
        normalized = []
        for item in skills:
            parts = re.split(r",|;|\||\/|\\", item)
            for part in parts:
                candidate = self._normalize_skill(part)
                if candidate:
                    normalized.extend(candidate.split())
        return sorted(set(normalized))

    def _extract_job_description_skills(self, text: str) -> list[str]:
        lower_text = text.lower()
        lines = [line.strip() for line in lower_text.splitlines() if line.strip()]
        for line in lines:
            if "skill" in line:
                parts = re.split(r":|-|\|", line)
                if len(parts) > 1:
                    return self._parse_skill_list([parts[1]])
        tokens = re.findall(r"[a-z0-9+#]+", lower_text)
        return sorted(set(tokens))

    def score_match(self, resume: dict, job_description: str) -> dict:
        resume_skill_items = resume.get("skills", [])
        resume_skills = self._parse_skill_list(resume_skill_items)
        jd_skills = self._extract_job_description_skills(job_description)

        matched_skills = [skill for skill in resume_skills if skill in jd_skills]
        missing_skills = [skill for skill in jd_skills if skill not in resume_skills]

        score = 0
        if jd_skills:
            score = round(len(matched_skills) / len(jd_skills) * 100)

        return {
            "score": score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
        }
