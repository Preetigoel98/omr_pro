ANSWER_KEY = ["A","B","C","D","A","B","C","D","A","B"] * 10

def evaluate(answers):
    score = 0
    report = []

    for i, ans in enumerate(answers):
        correct = ANSWER_KEY[i]
        status = ans == correct
        if status:
            score += 1

        report.append({
            "q": i+1,
            "marked": ans,
            "correct": correct,
            "status": status
        })

    return score, report
