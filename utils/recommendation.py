def get_recommendation(score, attendance, study_hours, sleep_hours, tutoring):

    recommendations = []

    # Score-based
    if score < 60:
        recommendations.append("📉 Focus on improving overall performance.")
    elif score < 70:
        recommendations.append("⚠️ You can improve with more consistency.")
    else:
        recommendations.append("✅ Great job! Maintain your performance.")

    # Feature-based
    if attendance < 75:
        recommendations.append("📚 Attend classes regularly.")

    if study_hours < 5:
        recommendations.append("⏳ Increase daily study hours.")

    if sleep_hours < 6:
        recommendations.append("😴 Maintain a healthy sleep schedule.")

    if tutoring < 2:
        recommendations.append("👨‍🏫 Consider taking extra tutoring sessions.")

    return "\n".join(recommendations)