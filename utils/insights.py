def generate_insights(data):

    strengths = []
    improvements = []

    # CGPA
    if data["CGPA"] >= 8:
        strengths.append("Excellent academic performance.")
    else:
        improvements.append("Improve your CGPA to strengthen your placement profile.")

    # Internships
    if data["Internships"] >= 2:
        strengths.append("Good internship experience.")
    else:
        improvements.append("Gain additional internship experience.")

    # Projects
    if data["Projects"] >= 4:
        strengths.append("Strong project portfolio.")
    else:
        improvements.append("Build more real-world projects.")

    # Soft Skills
    if data["SoftSkillsRating"] >= 8:
        strengths.append("Strong communication and teamwork skills.")
    else:
        improvements.append("Improve communication and soft skills.")

    # Placement Training
    if data["PlacementTraining"] == 1:
        strengths.append("Completed placement training.")
    else:
        improvements.append("Consider joining placement training.")

    return strengths, improvements