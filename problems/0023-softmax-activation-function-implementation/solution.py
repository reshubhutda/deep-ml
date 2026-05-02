import math

def softmax(scores: list[float]) -> list[float]:
    max_score = max(scores)
    exp_value = [math.exp(i-max_score) for i in scores]
    total = sum(exp_value)
    result = [round(i/total,4) for i in exp_value]
    return result