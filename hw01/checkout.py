# Консольная касса

items = []  # список позиций: [название, цена, количество]

print("Вводите позиции: название цена количество (пустая строка — конец)")

while True:
    line = input("> ").strip()
    if line == "":
        break

    parts = line.split()
    if len(parts) < 3:
        print("Ошибка: нужны три части: название цена количество")
        continue

    # название может быть из нескольких слов, цена и количество — последние две части
    name = " ".join(parts[:-2])

    try:
        price = float(parts[-2].replace(",", "."))
        quantity = float(parts[-1].replace(",", "."))
    except ValueError:
        print("Ошибка: цена и количество должны быть числами")
        continue

    if not price >= 0:
        print("Ошибка: цена не может быть отрицательной")
        continue
    if not quantity > 0:
        print("Ошибка: количество должно быть больше нуля")
        continue
    if price > 1000000000 or quantity > 1000000000:
        print("Ошибка: слишком большое число")
        continue

    items.append([name, price, quantity])

if len(items) == 0:
    print("Позиций нет, чек не сформирован.")
else:
    print()
    total = 0
    for item in items:
        name = item[0]
        price = item[1]
        quantity = item[2]

        line_sum = round(price * quantity, 2)
        total = total + line_sum

        if len(name) > 16:
            name = name[:15] + "…"

        # 2.0 показываем как 2, а 0.5 оставляем как есть
        if quantity == int(quantity):
            qty_text = str(int(quantity))
        else:
            qty_text = str(quantity)

        left = f"{name:<16} {qty_text} x {price:.2f} = "
        right = f"{line_sum:.2f}"
        print(left + right.rjust(39 - len(left)))

    if total >= 30000:
        percent = 10
    elif total >= 10000:
        percent = 5
    else:
        percent = 0

    discount = round(total * percent / 100, 2)
    to_pay = total - discount

    print("-" * 40)
    print("Итого:" + f"{total:.2f}".rjust(39 - len("Итого:")))
    print("Скидка:" + f"{discount:.2f}".rjust(39 - len("Скидка:")))
    print("К оплате:" + f"{to_pay:.2f}".rjust(39 - len("К оплате:")))
