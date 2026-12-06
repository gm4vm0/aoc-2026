from aoc_2026.utils import parse_lines


def part_one(raw_barcodes: str):
    barcodes = parse_lines(raw_barcodes)

    instruction_count = 0

    for barcode in barcodes:
        instruction = [barcode[0]]
        i = 1
        while i < len(barcode):
            color = barcode[i]
            instruction_i = i % len(instruction)
            instruction_color = instruction[instruction_i]
            if color == instruction_color or color == "?":
                i += 1
                continue
            if instruction_color == "?":
                instruction[instruction_i] = color
                continue
            instruction = list(barcode[: len(instruction) + 1])
            i = len(instruction)
        instruction_count += len(instruction)

    return instruction_count


def part_two(raw_barcode: str):
    barcode = raw_barcode.replace("\n", "")
    return part_one(barcode)
