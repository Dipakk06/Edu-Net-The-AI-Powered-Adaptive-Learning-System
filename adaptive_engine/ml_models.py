def predict_failure_probability(quiz_scores, login_count, avg_watch_ratio):
    if not quiz_scores:
        return 0.55

    avg_score = sum(quiz_scores) / len(quiz_scores)
    risk = 0.5
    if avg_score < 50:
        risk += 0.25
    elif avg_score > 80:
        risk -= 0.2

    if login_count < 3:
        risk += 0.15
    if avg_watch_ratio < 0.6:
        risk += 0.1

    return max(0.01, min(0.99, round(risk, 2)))
