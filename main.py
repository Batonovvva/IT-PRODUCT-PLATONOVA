#!/usr/bin/env python3
from __future__ import annotations

import argparse
import random
import string
import sys


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI-утилита для генерации случайных паролей.",
    )
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        required=True,
        help="Длина пароля (целое число > 0).",
    )
    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Исключить цифры из пароля.",
    )
    parser.add_argument(
        "--no-letters",
        action="store_true",
        help="Исключить латинские буквы из пароля.",
    )
    parser.add_argument(
        "--no-specials",
        action="store_true",
        help="Исключить спецсимволы из пароля.",
    )
    return parser


def build_alphabet(args: argparse.Namespace) -> str:
    alphabet_parts: list[str] = []
    if not args.no_digits:
        alphabet_parts.append(string.digits)
    if not args.no_letters:
        alphabet_parts.append(string.ascii_letters)
    if not args.no_specials:
        # Базовый набор спецсимволов, без пробела
        alphabet_parts.append("!@#$%^&*()-_=+[]{};:,.?/\\|")
    return "".join(alphabet_parts)


def generate_password(length: int, alphabet: str) -> str:
    if length <= 0:
        raise ValueError("Длина пароля должна быть положительным числом.")
    if not alphabet:
        raise ValueError("Алфавит пуст: выберите хотя бы один тип символов.")

    rng = random.SystemRandom()
    return "".join(rng.choice(alphabet) for _ in range(length))


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    alphabet = build_alphabet(args)

    try:
        password = generate_password(args.length, alphabet)
    except ValueError as exc:
        parser.error(str(exc))

    print(password)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
