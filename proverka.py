def check_dlina(p):
    if p < 8:
        ball = "Слабый"
    elif 8 <= p <= 11:
        ball = "Средний"
    else:
        ball = "Сильный"
    return ball