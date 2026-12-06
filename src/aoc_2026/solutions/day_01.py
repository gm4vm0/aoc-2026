from collections import Counter
from functools import reduce

from aoc_2026.utils import parse_ints


def part_one(raw_ids: str):
    ids = parse_ints(raw_ids)

    counts = Counter(ids).items()
    top_ids = sorted(counts, key=lambda id: id[1], reverse=True)[:3]

    id_product = reduce(lambda product, id: product * id[0], top_ids, 1)

    return id_product


def part_two(raw_ids: str):
    ids = parse_ints(raw_ids)

    counts = Counter(ids).items()
    top_ids = sorted(counts, key=lambda id: id[1])[:3]

    id_product = reduce(lambda product, id: product * id[0], top_ids, 1)

    return id_product
