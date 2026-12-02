import json
import logging
from pathlib import Path

from utils.reader import read_numbers, validate_numbers
from utils.statistics import calculate_average, find_max, find_min

def load_config(config_path: Path):
    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)

def main():
    config = load_config(Path("config.json"))
    file_path = Path(config["input_file"])
    log_path = Path(config["log_file"])

    log_path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=log_path,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
    )
    
    current_dir = Path.cwd()
    print(f"Текущий рабочий каталог: {current_dir}")
    print(f"Путь к файлу: {file_path}")
    

    try:
         array = read_numbers(file_path)
         validate_numbers(array)
    except FileNotFoundError:
        message = f"Файл '{file_path}' не найден"
        logging.error(message)
        print(f"Ошибка: файл '{file_path}' не найден.")
    except ValueError as error:
        message = f"Ошибка данных в файле '{file_path}': {error}"
        logging.error(message)
        print(f"Ошибка данных: {error}")
    else:
        count = len(array)
        min_val = find_min(array)
        max_val = find_max(array)
        avg_val = calculate_average(array)

        logging.info("Файл '%s' успешно прочитан. Количество значений: %d", file_path, count)
        logging.info("Результаты: min=%.2f, max=%.2f, avg=%.2f", min_val, max_val, avg_val)

        print(count)
        print(min_val)
        print(max_val)
        print(avg_val)
    finally:
        print("Операция обработки файла завершена.")


if __name__ == "__main__":
    main()