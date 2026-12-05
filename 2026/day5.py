def apply(number: int, raw_button: str) -> int:
    # remove brackets
    button = raw_button[1:-1]

    if button.startswith("*"):  # [*A]
        return number * int(button[1:])

    if button.startswith("/"):  # [/A]
        return number // int(button[1:])

    if "->" in button:  # [A->B]
        a, _, b = button.partition("->")
        return int(str(number).replace(a, b))

    if button == "oct":
        return int(oct(number)[2:])

    if button == "bksp":
        return int(backspaced) if (backspaced := str(number)[:-1]) else 0

    # [A]
    return int(str(number) + button)


def all_numbers_presses(
    buttons: list[str], presses: int, acc: set[int] | None = None
) -> set[int]:

    if acc is None:
        acc = {0}

    if presses:
        for number in acc.copy():
            for button in buttons:
                acc.add(apply(number, button))

        all_numbers_presses(buttons, presses - 1, acc)

    return acc


with open("input_day5.txt") as f:
    buttons = f.read().strip().split()

print(sum(all_numbers_presses(buttons, 3)))


# Part 2


def all_numbers_infinite(buttons: list[str], acc: set[int] | None = None) -> set[int]:

    if acc is None:
        acc = {0}

    added = False

    for number in acc.copy():
        for button in buttons:
            if (updated := apply(number, button)) > 9999 or updated in acc:
                continue

            acc.add(updated)
            added = True

    if added:
        all_numbers_infinite(buttons, acc)

    return acc


print(sum(all_numbers_infinite(buttons)))
