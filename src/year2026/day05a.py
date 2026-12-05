"""2026 - Day 5 Part 1: Rhythmic Factory"""

import enum
from dataclasses import dataclass
from typing import Self


class Operation(enum.Enum):
    NUM = 1  # [A]
    MUL = 2  # [*A]
    DIV = 3  # [/A]
    CHG = 4  # [A->B]
    OCT = 5  # [oct]
    BKS = 6  # [bksp]


@dataclass
class Button:
    operation: Operation
    data: list[int]

    @classmethod
    def from_text(cls, text: str) -> Self:
        text = text[1:-1]

        if "*" in text:
            a = text[1:]
            button = cls(Operation.MUL, [int(a)])
        elif "/" in text:
            a = text[1:]
            button = cls(Operation.DIV, [int(a)])
        elif ">" in text:
            a, b = text.split("->")
            button = cls(Operation.CHG, [int(a), int(b)])
        elif text == "oct":
            button = cls(Operation.OCT, [])
        elif text == "bksp":
            button = cls(Operation.BKS, [])
        else:
            button = cls(Operation.NUM, [int(text)])

        return button

    def apply_to(self, display: int) -> int:
        result = 0

        match self.operation:
            case Operation.NUM:
                a = self.data[0]
                result = display * 10 + a

            case Operation.MUL:
                a = self.data[0]
                result = display * a

            case Operation.DIV:
                a = self.data[0]
                result = display // a

            case Operation.CHG:
                a, b = self.data
                result = int(str(display).replace(str(a), str(b)))

            case Operation.OCT:
                result = int(f"{display:o}")

            case Operation.BKS:
                result = display // 10

            case _:
                raise ValueError("unknown operation")

        return result


def process_data(task: str) -> list[Button]:
    return [Button.from_text(x) for x in task.split(" ")]


def apply(buttons: list[Button]) -> int:
    display = 0

    for button in buttons:
        display = button.apply_to(display)

    return display


def get_permutation_nums(size: int, buttons: list[Button]) -> set[int]:
    result = set[int]()

    buttons_pressed: list[Button] = []

    def rec(i: int = 0) -> None:
        if len(buttons_pressed) == size or i == len(buttons):
            result.add(apply(buttons_pressed))
            return

        current_button = buttons[i]

        # press current button
        buttons_pressed.append(current_button)
        rec()
        buttons_pressed.pop()

        # skip current button
        rec(i + 1)

    rec()

    return result


def solve(task: str) -> int:
    buttons = process_data(task)
    return sum(get_permutation_nums(3, buttons))
