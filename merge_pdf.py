#!/usr/bin/env python3
"""
Скрипт для склейки PDF файлов.

Установка:
    pip install pypdf

Использование:
    python merge_pdf.py file1.pdf file2.pdf output.pdf
    python merge_pdf.py anketa.pdf check.pdf result.pdf
    python merge_pdf.py doc1.pdf doc2.pdf doc3.pdf -o result.pdf
    python3 merge_pdf.py file1.pdf file2.pdf output.pdf
    python3 merge_pdf.py anketa.pdf check.pdf result.pdf
    python3 merge_pdf.py doc1.pdf doc2.pdf doc3.pdf -o result.pdf
"""

import sys
import os
import argparse
from pypdf import PdfWriter, PdfReader


def merge_pdfs(input_paths: list[str], output_path: str) -> None:
    writer = PdfWriter()

    for path in input_paths:
        if not os.path.exists(path):
            print(f"Ошибка: файл '{path}' не найден")
            sys.exit(1)
        reader = PdfReader(path)
        for page in reader.pages:
            writer.add_page(page)
        print(f"  Добавлено: {path} ({len(reader.pages)} стр.)")

    with open(output_path, "wb") as f:
        writer.write(f)

    final_size = os.path.getsize(output_path)
    print(f"\nГотово!")
    print(f"  Файл: {output_path}")
    print(f"  Размер: {final_size / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Склейка PDF файлов")
    parser.add_argument("inputs", nargs="+", help="Пути к PDF файлам (в нужном порядке)")
    parser.add_argument("-o", "--output", default="merged.pdf", help="Имя выходного PDF (default: merged.pdf)")
    args = parser.parse_args()

    merge_pdfs(args.inputs, args.output)
