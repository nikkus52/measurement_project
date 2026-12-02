from pathlib import Path

def read_numbers(file_path: Path):
    numbers: list[float] = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            stripped = line.strip()
            if stripped:
                numbers.append(float(stripped))
    return numbers

def validate_numbers(numbers: list[float]) -> None:
    if len(numbers) == 0:
        raise ValueError("Список измерений пуст")