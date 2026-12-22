"""2015 - Day 11 Part 2: Corporate Policy."""

from dataclasses import dataclass
from string import ascii_lowercase
from typing import Any
from typing import Self

TO_INT: dict[str, int] = {x: i for i, x in enumerate(ascii_lowercase)}
TO_STR = dict(enumerate(ascii_lowercase))
BANNED = {8, 11, 14}


@dataclass
class Number:
    digits: list[int]

    @classmethod
    def from_line(cls, line: str) -> Self:
        return cls([TO_INT[x] for x in line][::-1])

    def incr(self, start_idx: int = 0) -> None:
        for digit_idx in range(start_idx):
            self.digits[digit_idx] = 0

        digit_idx = start_idx
        carry_over = 1

        while carry_over and digit_idx < len(self.digits):
            digit = (self.digits[digit_idx] + carry_over) % 26

            if digit in BANNED:
                digit += 1

            self.digits[digit_idx] = digit
            carry_over = self.digits[digit_idx] == 0
            digit_idx += 1

        if carry_over:
            self.digits.append(1)

    def rotate_banned(self):
        for digit_idx in range(len(self.digits) - 1, -1, -1):
            digit = self.digits[digit_idx]

            if digit in BANNED:
                for i in range(digit_idx):
                    self.digits[i] = 0
                self.digits[digit_idx] += 1
                return

    @property
    def has_two_pairs(self) -> bool:
        seen_pair = -1

        for i in range(7):
            a = self.digits[i]
            b = self.digits[i + 1]

            if a == b:
                if seen_pair != -1 and a != seen_pair:
                    return True
                seen_pair = a

        return False

    @property
    def has_pair_in_six_most_significant(self):
        for i in range(7, 2, -1):
            if self.digits[i] == self.digits[i - 1]:
                return True
        return False

    @property
    def has_banned(self) -> bool:
        for x in self.digits:
            if x in BANNED:
                return True
        return False

    @property
    def has_straight(self) -> bool:
        for i in range(len(self.digits) - 2):
            a = self.digits[i]
            b = self.digits[i + 1] + 1
            c = self.digits[i + 2] + 2

            if a == b == c:
                return True
        return False

    def __str__(self) -> str:
        return "".join(TO_STR[x] for x in self.digits)[::-1]

    def __add__(self, other: Any) -> Self:
        assert isinstance(other, int)
        assert other > 0

        if self.has_banned:
            self.rotate_banned()

            if self.has_two_pairs and self.has_straight:
                other -= 1

        while other != 0:
            if not self.has_pair_in_six_most_significant:
                self.incr(start_idx=2)
            elif not self.has_straight and self.digits[2] + 1 != self.digits[1]:
                self.incr(start_idx=1)
            else:
                self.incr()

            if self.has_two_pairs and self.has_straight:
                other -= 1

        return self


def solve(task: str) -> str:
    return str(Number.from_line(task) + 2)
