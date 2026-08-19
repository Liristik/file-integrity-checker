import os
import zlib

# Укажи путь к своей папке
folder = os.path.join(os.path.dirname(__file__), "my files")
output = "inventory.txt"

# 1. Открываем файл 'inventory.txt' для записи (буква 'w')
with open(output, 'w') as f:
    for filename in os.listdir(folder):

        # 2. Делаем полный путь к файлу
        path = os.path.join(folder, filename)

        # 3. Проверяем, что это файл
        if os.path.isfile(path):
            # 4. Открываем файл для чтения (буква 'rb')
            with open(path, 'rb') as file_to_hash:
                # 5. Читаем байты и считаем хэш
                file_hash = format(zlib.crc32(file_to_hash.read()) & 0xFFFFFFFF, '08x')

            # 6. Записываем в отчет "Путь | Хэш"
            f.write(f"{path}|{file_hash}\n")

            print(f"Записал {filename} в отчет")
