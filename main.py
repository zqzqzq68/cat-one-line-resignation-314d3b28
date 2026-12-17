"""Write the cat's one-line resignation letter to the output file."""

from pathlib import Path

LETTER = (
    "Dear human, I hereby resign: management calls the vet an errand, "
    "rations tuna like payroll, and expects my 6 a.m. yowling to count "
    "as enthusiasm."
)
OUTPUT_PATH = Path("/output/entry.txt")


def check_letter(text: str) -> None:
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"letter must hold 1 to 25 words, got {len(words)}")
    if "\n" in text or not 1 <= len(text) <= 200:
        raise ValueError("letter must be one line of 1 to 200 characters")


def main() -> None:
    check_letter(LETTER)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LETTER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
