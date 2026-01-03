#!/usr/bin/env python3
"""
Скрипт для логирования тренировок.
Пользователь вводит тренировку в свободной форме,
скрипт преобразует её в структурированную запись и добавляет в CSV.
"""

import csv
import re
from datetime import datetime

def parse_training_input(user_input):
    """
    Парсит свободный ввод пользователя и извлекает данные о тренировке.
    """
    training_data = {
        "date": None,
        "sport": None,
        "distance_km": None,
        "duration": None,
        "avg_pace": None,
        "avg_hr": None,
        "elevation_gain": None,
        "elevation_gain_per_km": None,
        "terrain_type": None,
        "downhill_stress": None,
        "feeling": None,
        "notes": None
    }

    # Поиск даты
    date_pattern = r"(\d{2}\.\d{2}\.\d{4}|\d{4}-\d{2}-\d{2}|сегодня|вчера)"
    date_match = re.search(date_pattern, user_input, re.IGNORECASE)
    if date_match:
        date_str = date_match.group(1)
        if date_str.lower() == "сегодня":
            training_data["date"] = datetime.now().strftime("%Y-%m-%d")
        elif date_str.lower() == "вчера":
            training_data["date"] = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        else:
            training_data["date"] = date_str

    # Поиск вида спорта
    sport_keywords = {
        "бег": ["бег", "пробежка", "трейл", "асфальт"],
        "велосипед": ["велосипед", "вело", "байк"],
        "плавание": ["плавание", "бассейн"]
    }
    for sport, keywords in sport_keywords.items():
        if any(keyword in user_input.lower() for keyword in keywords):
            training_data["sport"] = sport
            break

    # Поиск дистанции
    distance_pattern = r"(\d+(\.\d+)?)\s*(км|километр)"
    distance_match = re.search(distance_pattern, user_input, re.IGNORECASE)
    if distance_match:
        training_data["distance_km"] = float(distance_match.group(1))

    # Поиск времени
    duration_pattern = r"(\d+(\.\d+)?)\s*(час|часов|ч|мин|минут)"
    duration_match = re.search(duration_pattern, user_input, re.IGNORECASE)
    if duration_match:
        value = float(duration_match.group(1))
        unit = duration_match.group(3).lower()
        if unit in ["час", "часов", "ч"]:
            training_data["duration"] = f"{value}:00:00"
        else:
            training_data["duration"] = f"0:{int(value)}:00"

    # Поиск среднего пульса
    hr_pattern = r"(средний пульс|пульс)\s*[:=]?\s*(\d+)"
    hr_match = re.search(hr_pattern, user_input, re.IGNORECASE)
    if hr_match:
        training_data["avg_hr"] = int(hr_match.group(2))

    # Поиск набора высоты
    elevation_pattern = r"(набор|подъем)\s*[:=]?\s*(\d+)\s*(м|метр)"
    elevation_match = re.search(elevation_pattern, user_input, re.IGNORECASE)
    if elevation_match:
        training_data["elevation_gain"] = int(elevation_match.group(2))

    # Поиск набора высоты на км
    if training_data["elevation_gain"] and training_data["distance_km"]:
        training_data["elevation_gain_per_km"] = training_data["elevation_gain"] / training_data["distance_km"]

    # Поиск типа покрытия
    terrain_keywords = {
        "трейл": ["трейл", "горный", "тропа"],
        "асфальт": ["асфальт", "дорога", "шоссе"],
        "смешанный": ["смешанный", "разный"]
    }
    for terrain, keywords in terrain_keywords.items():
        if any(keyword in user_input.lower() for keyword in keywords):
            training_data["terrain_type"] = terrain
            break

    # Поиск нагрузки на спусках
    downhill_keywords = {
        "low": ["лёгкий", "мало", "незначительный"],
        "medium": ["средний", "умеренный"],
        "high": ["тяжёлый", "много", "значительный"]
    }
    for stress, keywords in downhill_keywords.items():
        if any(keyword in user_input.lower() for keyword in keywords):
            training_data["downhill_stress"] = stress
            break

    # Поиск субъективного самочувствия
    feeling_keywords = {
        "отлично": ["отлично", "супер", "превосходно"],
        "хорошо": ["хорошо", "нормально", "ок"],
        "усталость": ["устал", "усталость", "тяжело"],
        "плохо": ["плохо", "ужасно", "очень тяжело"]
    }
    for feeling, keywords in feeling_keywords.items():
        if any(keyword in user_input.lower() for keyword in keywords):
            training_data["feeling"] = feeling
            break

    # Остальное в заметки
    training_data["notes"] = user_input

    return training_data

def log_training(training_data):
    """
    Добавляет запись о тренировке в CSV-файл.
    """
    csv_file = "/Users/kadimagomedov/Documents/Training/training-tracker/myoldtrainig.csv"
    
    with open(csv_file, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=training_data.keys())
        writer.writerow(training_data)

def main():
    print("Введите описание тренировки в свободной форме:")
    user_input = input(">>> ")
    
    training_data = parse_training_input(user_input)
    
    print("\nСтруктурированные данные:")
    for key, value in training_data.items():
        print(f"{key}: {value}")
    
    confirm = input("\nДобавить эту запись в лог? (y/n): ")
    if confirm.lower() == "y":
        log_training(training_data)
        print("Запись добавлена!")
    else:
        print("Запись отменена.")

if __name__ == "__main__":
    main()
