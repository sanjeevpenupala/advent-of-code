import math
from typing import TypedDict


class Monkey(TypedDict):
    items: list[int]
    op: str
    op_num: int
    d_test: int
    t_monkey: int
    f_monkey: int
    inspect_count: int


monkeys: dict[int, Monkey] = {
    0: {
        "items": [84, 66, 62, 69, 88, 91, 91],
        "op": "*",
        "op_num": 11,
        "d_test": 2,
        "t_monkey": 4,
        "f_monkey": 7,
        "inspect_count": 0,
    },
    1: {
        "items": [98, 50, 76, 99],
        "op": "**",
        "op_num": 2,
        "d_test": 7,
        "t_monkey": 3,
        "f_monkey": 6,
        "inspect_count": 0,
    },
    2: {
        "items": [72, 56, 94],
        "op": "+",
        "op_num": 1,
        "d_test": 13,
        "t_monkey": 4,
        "f_monkey": 0,
        "inspect_count": 0,
    },
    3: {
        "items": [55, 88, 90, 77, 60, 67],
        "op": "+",
        "op_num": 2,
        "d_test": 3,
        "t_monkey": 6,
        "f_monkey": 5,
        "inspect_count": 0,
    },
    4: {
        "items": [69, 72, 63, 60, 72, 52, 63, 78],
        "op": "*",
        "op_num": 13,
        "d_test": 19,
        "t_monkey": 1,
        "f_monkey": 7,
        "inspect_count": 0,
    },
    5: {
        "items": [89, 73],
        "op": "+",
        "op_num": 5,
        "d_test": 17,
        "t_monkey": 2,
        "f_monkey": 0,
        "inspect_count": 0,
    },
    6: {
        "items": [78, 68, 98, 88, 66],
        "op": "+",
        "op_num": 6,
        "d_test": 11,
        "t_monkey": 2,
        "f_monkey": 5,
        "inspect_count": 0,
    },
    7: {
        "items": [70],
        "op": "+",
        "op_num": 7,
        "d_test": 5,
        "t_monkey": 1,
        "f_monkey": 3,
        "inspect_count": 0,
    },
}
LCM = math.lcm(*[monkeys[monkey_num]["d_test"] for monkey_num in monkeys])


def parse(data: str) -> dict[int, tuple]:
    lines = data.strip().splitlines()
    return {1: (lines,), 2: (lines,)}


def calculate(num1: int, op: str, num2: int) -> int:
    if op == "+":
        return num1 + num2
    if op == "*":
        return num1 * num2
    if op == "**":
        return num1**num2
    raise ValueError(op)


def part1(_data: list[str]) -> int:
    for _ in range(20):
        for monkey in monkeys.values():
            for item in monkey["items"]:
                worry_level = calculate(item, monkey["op"], monkey["op_num"])
                worry_level = worry_level // 3

                if worry_level % monkey["d_test"] == 0:
                    new_monkey_owner = monkey["t_monkey"]
                else:
                    new_monkey_owner = monkey["f_monkey"]
                monkeys[new_monkey_owner]["items"].append(worry_level)

            monkey["inspect_count"] += len(monkey["items"])
            monkey["items"] = []

    top_inspection_counts = sorted(
        [monkeys[monkey_num]["inspect_count"] for monkey_num in monkeys], reverse=True
    )
    return top_inspection_counts[0] * top_inspection_counts[1]


def part2(_data: list[str]) -> int:
    for _ in range(10000):
        for monkey in monkeys.values():
            for item in monkey["items"]:
                worry_level = calculate(item, monkey["op"], monkey["op_num"])
                worry_level = worry_level % LCM

                if worry_level % monkey["d_test"] == 0:
                    new_monkey_owner = monkey["t_monkey"]
                else:
                    new_monkey_owner = monkey["f_monkey"]
                monkeys[new_monkey_owner]["items"].append(worry_level)

            monkey["inspect_count"] += len(monkey["items"])
            monkey["items"] = []

    top_inspection_counts = sorted(
        [monkeys[monkey_num]["inspect_count"] for monkey_num in monkeys], reverse=True
    )
    return top_inspection_counts[0] * top_inspection_counts[1]
