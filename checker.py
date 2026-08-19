import os
import zlib

# Путь к файлам и файл отчета
folder = os.path.join(os.path.dirname(__file__), "my files")
report = "inventory.txt"

# 1. Читаем отчет
with open(report, 'r') as f:
    for line in f:
        # Разделяем строку по знаку "|" (путь отдельно, хэш отдельно)
        stored_path, stored_hash = line.strip().split('|')

        # 2. Считаем хэш текущего файла
        if os.path.exists(stored_path):
            with open(stored_path, 'rb') as file_to_check:
                current_hash = format(zlib.crc32(file_to_check.read()) & 0xFFFFFFFF, '08x')

            # 3. Сравниваем
            if current_hash == stored_hash:
                print(f"OK: {os.path.basename(stored_path)} не изменился.")
            else:
                print(f"!!! ОШИБКА: {os.path.basename(stored_path)} был ИЗМЕНЕН!")
        else:
            print(f"Файл {stored_path} не найден!")