"""Small in-memory lesson with a journal supplied by its caller."""

from typing import NamedTuple


class EchoHeard(NamedTuple):
    metres: int
    seconds: float


def clap(history: list[EchoHeard], metres: int) -> float | str:
    if metres <= 0:
        return "Move away from the wall"
    seconds = 2 * metres / 340
    history.append(EchoHeard(metres, seconds))
    return seconds


def reopen(history: list[EchoHeard]) -> tuple[int, float] | None:
    return tuple(history[-1]) if history else None
