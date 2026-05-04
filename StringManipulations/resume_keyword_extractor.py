def extract_keywords(resume_text, keywords):
    found_keywords = []
    resume_lower = resume_text.lower()

    for keyword in keywords:
        if keyword.lower() in resume_lower:
            found_keywords.append(keyword)

    return found_keywords


if __name__ == "__main__":
    resume = "John has experience in Python, Django, and React."
    required_keywords = ["Python", "Django"]
    print(extract_keywords(resume, required_keywords))
