from pathlib import Path


def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                parts = line.split(",")

                if len(parts) != 3:
                    raise ValueError(
                        f"Неправильний формат даних у рядку {line_number}."
                    )

                cat_id, name, age = parts

                cat_id = cat_id.strip()
                name = name.strip()
                age = age.strip()

                if not cat_id or not name or not age:
                    raise ValueError(
                        f"Неповні дані у рядку {line_number}."
                    )

                if not age.isdigit():
                    raise ValueError(
                        f"Некоректний вік кота у рядку {line_number}."
                    )

                cat = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }

                cats.append(cat)

    except FileNotFoundError:
        print(f"Помилка: файл '{path}' не знайдено.")
        return []

    except (OSError, ValueError) as error:
        print(f"Помилка під час обробки файлу: {error}")
        return []

    return cats


if __name__ == "__main__":
    file_path = Path(__file__).parent / "cats.txt"

    cats_info = get_cats_info(file_path)

    print(cats_info)