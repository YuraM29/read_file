import os

def count_lines(filename):
    """Подсчет количества строк в файле."""
    with open(filename, 'r', encoding='utf-8') as f:
        lines = len(f.readlines())
    return lines

def merge_files(input_filenames, output_filename):
    """Объединение файлов в один с соблюдением условий задачи."""
    # Шаг 1: Подсчёт количества строк в каждом файле
    files_with_lines = [(filename, count_lines(filename)) for filename in input_filenames]

    # Шаг 2: Сортируем файлы по количеству строк
    sorted_files = sorted(files_with_lines, key=lambda x: x[1])

    # Шаг 3: Записываем содержимое в итоговый файл
    with open(output_filename, 'w', encoding='utf-8') as out_file:
        for filename, num_lines in sorted_files:
            # Записываем служебную информацию
            out_file.write(f"{filename}\n")
            out_file.write(f"{num_lines}\n")

            # Читаем и записываем содержимое файла
            with open(filename, 'r', encoding='utf-8') as current_file:
                content = current_file.read()
                out_file.write(content)
                out_file.write("\n")  # Дополнительно добавляем пустую строку для удобства просмотра

# Пример использования
input_filenames = ["1.txt", "2.txt"]  # Названия файлов для объединения
output_filename = "result.txt"  # Выходной файл

merge_files(input_filenames, output_filename)