#!/usr/bin/env python3
"""
Скрипт для подготовки фото на документы.
- Обрезает до соотношения 3.5x4.5 (портрет)
- Конвертирует в PDF
- Сжимает до указанного лимита (по умолчанию 100 КБ)

Установка:
    pip install Pillow pypdf

Использование:
    python photo_to_pdf.py photo.jpg output.pdf
    python photo_to_pdf.py photo.jpg output.pdf --limit 100   # лимит в КБ
    python photo_to_pdf.py photo.jpg output.pdf
    python photo_to_pdf.py photo.jpg output.pdf --limit 100   # лимит в КБ
"""

import sys
import os
import io
import argparse
from PIL import Image


def crop_to_ratio(img: Image.Image, ratio_w: float, ratio_h: float) -> Image.Image:
    """Обрезает изображение до нужного соотношения сторон по центру."""
    w, h = img.size
    target_ratio = ratio_w / ratio_h
    current_ratio = w / h

    if current_ratio > target_ratio:
        # слишком широкое — обрезаем по ширине
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    elif current_ratio < target_ratio:
        # слишком высокое — обрезаем по высоте
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        img = img.crop((0, top, w, top + new_h))

    return img


def photo_to_pdf(input_path: str, output_path: str, limit_kb: int = 100) -> None:
    if not os.path.exists(input_path):
        print(f"Ошибка: файл '{input_path}' не найден")
        sys.exit(1)

    img = Image.open(input_path).convert("RGB")
    print(f"Исходный размер: {img.size[0]}x{img.size[1]} px")

    # обрезаем до 3.5x4.5
    img = crop_to_ratio(img, 3.5, 4.5)
    print(f"После обрезки:   {img.size[0]}x{img.size[1]} px")

    limit_bytes = limit_kb * 1024
    quality = 95

    # подбираем качество чтобы уложиться в лимит
    while quality >= 10:
        buf = io.BytesIO()
        img.save(buf, format="PDF", quality=quality)
        size = buf.tell()
        if size <= limit_bytes:
            break
        quality -= 5

    if size > limit_bytes:
        # если качество не помогло — уменьшаем разрешение
        scale = 0.9
        while size > limit_bytes and scale > 0.1:
            new_w = int(img.size[0] * scale)
            new_h = int(img.size[1] * scale)
            resized = img.resize((new_w, new_h), Image.LANCZOS)
            buf = io.BytesIO()
            resized.save(buf, format="PDF", quality=quality)
            size = buf.tell()
            scale -= 0.1

    with open(output_path, "wb") as f:
        f.write(buf.getvalue())

    final_size = os.path.getsize(output_path)
    print(f"\nГотово!")
    print(f"  Размер файла: {final_size / 1024:.1f} КБ (лимит: {limit_kb} КБ)")
    print(f"  Файл:         {output_path}")

    if final_size > limit_bytes:
        print(f"  ⚠ Предупреждение: не удалось уложиться в {limit_kb} КБ")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Фото на документы в PDF")
    parser.add_argument("input", help="Путь к фото (jpg, png)")
    parser.add_argument("output", help="Путь к выходному PDF")
    parser.add_argument("--limit", type=int, default=100, help="Лимит размера в КБ (default: 100)")
    args = parser.parse_args()

    photo_to_pdf(args.input, args.output, args.limit)
