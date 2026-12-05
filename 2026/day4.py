from functools import reduce


def repeats(barcode: str, raw_instruction: str) -> str:
    instruction: list[str] = list(raw_instruction)

    for i, barcode_color in enumerate(barcode[len(instruction) :]):
        if barcode_color == "?":
            continue

        instruction_index: int = i % len(instruction)

        if instruction[instruction_index] == "?":
            instruction[instruction_index] = barcode_color
            continue

        if instruction[instruction_index] != barcode_color:
            return ""

    return "".join(instruction)


def get_instruction(barcode: str) -> str:
    for i, _ in enumerate(barcode):
        if result := repeats(barcode, barcode[: i + 1]):
            return result

    return barcode


# Part 1

with open("day4_input.txt") as f:
    barcodes = f.read()

sum_cost: int = reduce(
    lambda acc, barcode : acc + len(get_instruction(barcode)),
    barcodes.split(),
    0
)

print(sum_cost)

# Part 2

print(len(get_instruction(barcodes.replace("\n", ""))))
