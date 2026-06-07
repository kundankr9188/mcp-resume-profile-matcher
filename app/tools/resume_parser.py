import re


class ResumeParser:
    SKILL_KEYWORDS = [
        "python",
        "java",
        "javascript",
        "react",
        "django",
        "flask",
        "sql",
        "excel",
        "html",
        "css",
        "aws",
        "docker",
        "kubernetes",
        "git",
    ]

    EDUCATION_KEYWORDS = [
        "bachelor",
        "master",
        "phd",
        "mba",
        "degree",
        "diploma",
        "bs",
        "ba",
        "ms",
    ]

    def parse(self, text: str) -> dict:
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return {
            "raw_text": text,
            "lines": lines,
            "skills": self.extract_skills(text),
            "experience": self.extract_experience(text),
            "education": self.extract_education(text),
        }

    def extract_skills(self, text: str) -> list[str]:
        lower = text.lower()
        skills = set()

        for line in text.splitlines():
            if "skills" in line.lower() or "technical skills" in line.lower():
                parts = re.split(r":|-|\|", line)
                if len(parts) > 1:
                    candidates = re.split(r",|;|\\s+", parts[1])
                    for candidate in candidates:
                        token = candidate.strip().lower()
                        if token:
                            skills.add(token)

        for keyword in self.SKILL_KEYWORDS:
            if keyword in lower:
                skills.add(keyword)

        return sorted(skills)

    def extract_experience(self, text: str) -> list[str]:
        matches = re.findall(r"(\d+\+?\s*(?:years|yrs|year)s?\s*(?:of\s*)?(?:experience)?)", text, flags=re.I)
        if matches:
            return [match.strip() for match in matches]

        lines = [line for line in text.splitlines() if "experience" in line.lower()]
        return [line.strip() for line in lines]

    def extract_education(self, text: str) -> list[str]:
        results = []
        for line in text.splitlines():
            normalized = line.strip().lower()
            if any(keyword in normalized for keyword in self.EDUCATION_KEYWORDS):
                results.append(line.strip())
        return results
