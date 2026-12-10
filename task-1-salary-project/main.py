from pathlib import Path


def total_salary(path: str | Path) -> tuple[int, float]:
    total = 0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                parts = line.split(",")

                if len(parts) != 2:
                    raise ValueError(
                        f"Неправильний формат даних у рядку {line_number}."
                    )

                name, salary_text = parts

                if not name.strip() or not salary_text.strip():
                    raise ValueError(
                        f"Неповні дані у рядку {line_number}."
                    )

                try:
                    salary = int(salary_text.strip())
                except ValueError as error:
                    raise ValueError(
                        f"Зарплата у рядку {line_number} має бути цілим числом."
                    ) from error

                if salary < 0:
                    raise ValueError(
                        f"Зарплата у рядку {line_number} не може бути від'ємною."
                    )

                total += salary
                count += 1

    except FileNotFoundError:
        print(f"Помилка: файл '{path}' не знайдено.")
        return 0, 0.0

    except (OSError, ValueError) as error:
        print(f"Помилка під час обробки файлу: {error}")
        return 0, 0.0

    if count == 0:
        print("Файл порожній або не містить даних про розробників.")
        return 0, 0.0

    average = total / count

    return total, average


if __name__ == "__main__":
    file_path = Path(__file__).parent / "salaries.txt"

    total, average = total_salary(file_path)

    print(
        f"Загальна сума заробітної плати: {total}, "
        f"Середня заробітна плата: {average:g}"
    )