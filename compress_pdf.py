
"""
Скрипт для сжатия PDF файлов.
Использует Ghostscript для максимального сжатия.

Установка:
    Linux:   sudo apt install ghostscript
    Mac:     brew install ghostscript
    Windows: скачать с https://www.ghostscript.com/download/gsdnld.html

Использование:
    python compress_pdf.py input.pdf output.pdf
    python compress_pdf.py input.pdf output.pdf --quality screen   # максимальное сжатие (72 DPI)
    python compress_pdf.py input.pdf output.pdf --quality ebook    # среднее сжатие (150 DPI)
    python compress_pdf.py input.pdf output.pdf --quality dpi200   # сжатие 200 DPI
    python compress_pdf.py input.pdf output.pdf --quality dpi250   # сжатие 250 DPI
    python compress_pdf.py input.pdf output.pdf --quality dpi295   # сжатие 295 DPI
    python3 compress_pdf.py input.pdf output.pdf
    python3 compress_pdf.py input.pdf output.pdf --quality screen   # максимальное сжатие (72 DPI)
    python3 compress_pdf.py input.pdf output.pdf --quality ebook    # среднее сжатие (150 DPI)
    python3 compress_pdf.py input.pdf output.pdf --quality dpi200   # сжатие 200 DPI
    python3 compress_pdf.py input.pdf output.pdf --quality dpi250   # сжатие 250 DPI
    python3 compress_pdf.py input.pdf output.pdf --quality dpi295   # сжатие 295 DPI
"""

import subprocess
import sys
import os
import argparse


QUALITY_SETTINGS = {
    "screen":   72,
    "ebook":    150,
    "dpi200":   200,
    "dpi250":   250,
    "dpi295":   295,
}

CUSTOM_DPI_MODES = {"dpi200", "dpi250", "dpi295"}


def compress_pdf(input_path: str, output_path: str, quality: str = "ebook") -> None:
    if not os.path.exists(input_path):
        print(f"Ошибка: файл '{input_path}' не найден")
        sys.exit(1)

    if quality not in QUALITY_SETTINGS:
        print(f"Ошибка: неверное качество '{quality}'. Доступные: {', '.join(QUALITY_SETTINGS)}")
        sys.exit(1)

    input_size = os.path.getsize(input_path)
    dpi = QUALITY_SETTINGS[quality]

    if quality in CUSTOM_DPI_MODES:
        gs_command = [
            "gs",
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            "-dDownsampleColorImages=true",
            "-dDownsampleGrayImages=true",
            "-dDownsampleMonoImages=true",
            "-dColorImageDownsampleType=/Bicubic",
            "-dGrayImageDownsampleType=/Bicubic",
            "-dMonoImageDownsampleType=/Bicubic",
            f"-dColorImageResolution={dpi}",
            f"-dGrayImageResolution={dpi}",
            f"-dMonoImageResolution={dpi}",
            "-dColorImageDownsampleThreshold=1.0",
            "-dGrayImageDownsampleThreshold=1.0",
            "-dMonoImageDownsampleThreshold=1.0",
            f"-sOutputFile={output_path}",
            input_path,
        ]
    else:
        gs_command = [
            "gs",
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            f"-dPDFSETTINGS=/{quality}",
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            f"-sOutputFile={output_path}",
            input_path,
        ]

    try:
        subprocess.run(gs_command, check=True)
    except FileNotFoundError:
        print("Ошибка: Ghostscript не установлен.")
        print("Linux:   sudo apt install ghostscript")
        print("Mac:     brew install ghostscript")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при сжатии: {e}")
        sys.exit(1)

    output_size = os.path.getsize(output_path)
    ratio = (1 - output_size / input_size) * 100

    print(f"Готово!")
    print(f"  Исходный размер:  {input_size / 1024 / 1024:.2f} MB")
    print(f"  Итоговый размер:  {output_size / 1024 / 1024:.2f} MB")
    print(f"  Сжатие:           {ratio:.1f}%")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Сжатие PDF файлов")
    parser.add_argument("input", help="Путь к исходному PDF")
    parser.add_argument("output", help="Путь к сжатому PDF")
    parser.add_argument(
        "--quality",
        default="ebook",
        choices=QUALITY_SETTINGS.keys(),
        help="Качество сжатия (default: ebook)",
    )
    args = parser.parse_args()
    compress_pdf(args.input, args.output, args.quality)
