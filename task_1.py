def convert_to_uah(amount, rate=41.5):
    result_in_UAH = amount * rate
    return result_in_UAH
print(convert_to_uah(int(input("Введіть скільки доларів бажаєте перевести в грн за стандартним курсом 1$/41.5грн"))))
print(convert_to_uah(int(input("Введіть скільки доларів бажаєте перевести в грн за новим курсом 1$/38грн")), rate=38))
