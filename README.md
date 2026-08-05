Скрипт для сжатия PDF файлов. 
compress_pdf.py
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

========================================================================================================================
Скрипт для склейки PDF файлов. 
merge_pdf.py

Установка:
    pip install pypdf

Использование:
    python merge_pdf.py file1.pdf file2.pdf output.pdf
    python merge_pdf.py anketa.pdf check.pdf result.pdf
    python merge_pdf.py doc1.pdf doc2.pdf doc3.pdf -o result.pdf
    python3 merge_pdf.py file1.pdf file2.pdf output.pdf
    python3 merge_pdf.py anketa.pdf check.pdf result.pdf
    python3 merge_pdf.py doc1.pdf doc2.pdf doc3.pdf -o result.pdf

========================================================================================================================
Скрипт для подготовки фото на документы.
photo_to_pdf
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
    python3 photo_to_pdf.py photo.jpg output.pdf
    python3 photo_to_pdf.py photo.jpg output.pdf --limit 100   # лимит в КБ
    python3 photo_to_pdf.py photo.jpg output.pdf
    python3 photo_to_pdf.py photo.jpg output.pdf --limit 100   # лимит в КБ
