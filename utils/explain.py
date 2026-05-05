def get_explanation(score, attendance, study_hours, sleep_hours, tutoring):

    reasons = []

    if attendance < 75:
        reasons.append("Low attendance is affecting performance")

    if study_hours < 5:
        reasons.append("Insufficient study hours")

    if sleep_hours < 6:
        reasons.append("Poor sleep may reduce concentration")

    if tutoring < 2:
        reasons.append("Lack of tutoring support")

    if score >= 70:
        reasons.append("Overall performance indicators are strong")

    if not reasons:
        reasons.append("Balanced performance across all factors")

    return "\n".join(reasons)