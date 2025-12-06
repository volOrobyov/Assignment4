def get_grade(score):
    if 90 <= score < 100:
        return "A"
    elif 80 <= score < 90:
        return "B"
    elif 70 <= score < 80:
        return "C"
    elif 65 <= score < 70:
        return "D"
    elif 60 <= score < 65:
        return "E"
    elif 35 <= score < 60:
        return "FX"
    elif 0 <= score < 35:
        return "F"
    else:
        return "Оцінка за межами існуючих"
scores = [36, 67, 83, 78, 31, 23, 96]
letters = []
for i in scores:
    letters.append(get_grade(i))
print(f"Переведено журнал з цифрового варіанту: {scores} в буквенний: {letters}")

