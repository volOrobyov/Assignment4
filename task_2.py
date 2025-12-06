def get_grade():
    score = []
    while True:
        inp = input("Введіть оцінку або \"stop\" для завершення")
        if inp.lower() == "stop":
            break
        if inp.isdigit():
            input1 = int(inp)
            if 90 <= input1 < 100:
                score.append("A")
            elif 80 <= input1 < 90:
                score.append("B")
            elif 70 <= input1 < 80:
                score.append("C")
            elif 65 <= input1 < 70:
                score.append("D")
            elif 60 <= input1 < 65:
                score.append("E")
            elif 35 <= input1 < 60:
                score.append("FX")
            elif 0 <= input1 < 35:
                score.append("F")
            else:
                print("Ви вийшли за межі допустимих оцінок")
        else:
            print("Треба вводити числа")
    return score
print(f"Журнал в буквеному вигляді {get_grade()}")

