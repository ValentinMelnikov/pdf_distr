# PDF Tools

Набор локальных скриптов для работы с PDF файлами. Все данные обрабатываются локально — ничего не отправляется на внешние серверы.

---

## Установка

### Windows

**1. Установить Python**
- Скачать с https://www.python.org/downloads/
- При установке обязательно поставить галочку **"Add Python to PATH"**
- Проверить установку: открыть `cmd` и написать `python --version`

**2. Установить Ghostscript** (нужен только для `compress_pdf.py`)
- Скачать с https://www.ghostscript.com/download/gsdnld.html
- Выбрать версию для Windows (32 или 64 bit)
- Установить как обычную программу
- После установки перезапустить `cmd`

**3. Установить библиотеки Python**

Открыть `cmd` и выполнить:
```
pip install pypdf Pillow
```

---

### Mac

**1. Установить Python**
- Скачать с https://www.python.org/downloads/
- Или через Homebrew: `brew install python`
- Проверить: `python3 --version`

**2. Установить Homebrew** (если не установлен)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**3. Установить Ghostscript** (нужен только для `compress_pdf.py`)
```bash
brew install ghostscript
```

**4. Установить библиотеки Python**
```bash
pip3 install pypdf Pillow
```

---

### Linux

```bash
sudo apt install ghostscript
pip install pypdf Pillow
```

---

## Как запускать скрипты

### Windows
Открыть `cmd`, перейти в папку со скриптами:
```
cd C:\Users\ИМЯ\Downloads\pdf-tools
```

### Mac / Linux
Открыть `Терминал`, перейти в папку со скриптами:
```bash
cd ~/Downloads/pdf-tools
```

---

## compress_pdf.py — Сжатие PDF

| Режим | DPI | Описание |
|-------|-----|----------|
| `screen` | 72 | Максимальное сжатие, низкое качество |
| `ebook` | 150 | Среднее сжатие, среднее качество |
| `dpi200` | 200 | Сжатие 200 DPI |
| `dpi250` | 250 | Сжатие 250 DPI |
| `dpi295` | 295 | Сжатие 295 DPI |

**Windows:**
```
python compress_pdf.py input.pdf output.pdf
python compress_pdf.py input.pdf output.pdf --quality screen
python compress_pdf.py input.pdf output.pdf --quality ebook
python compress_pdf.py input.pdf output.pdf --quality dpi200
python compress_pdf.py input.pdf output.pdf --quality dpi250
python compress_pdf.py input.pdf output.pdf --quality dpi295
```

**Mac / Linux:**
```bash
python3 compress_pdf.py input.pdf output.pdf
python3 compress_pdf.py input.pdf output.pdf --quality screen
python3 compress_pdf.py input.pdf output.pdf --quality ebook
python3 compress_pdf.py input.pdf output.pdf --quality dpi200
python3 compress_pdf.py input.pdf output.pdf --quality dpi250
python3 compress_pdf.py input.pdf output.pdf --quality dpi295
```

---

## merge_pdf.py — Склейка PDF

Объединяет несколько PDF файлов в один. Порядок файлов соответствует порядку страниц.

**Windows:**
```
python merge_pdf.py file1.pdf file2.pdf -o output.pdf
python merge_pdf.py anketa.pdf check.pdf -o result.pdf
python merge_pdf.py doc1.pdf doc2.pdf doc3.pdf -o result.pdf
```

**Mac / Linux:**
```bash
python3 merge_pdf.py file1.pdf file2.pdf -o output.pdf
python3 merge_pdf.py anketa.pdf check.pdf -o result.pdf
python3 merge_pdf.py doc1.pdf doc2.pdf doc3.pdf -o result.pdf
```

---

## photo_to_pdf.py — Фото на документы

Обрезает фото до соотношения 3.5×4.5 (портрет) и конвертирует в PDF с ограничением по размеру.

| Параметр | Описание | По умолчанию |
|----------|----------|--------------|
| `--limit` | Максимальный размер файла в КБ | 100 |

**Windows:**
```
python photo_to_pdf.py photo.jpg output.pdf
python photo_to_pdf.py photo.jpg output.pdf --limit 100
```

**Mac / Linux:**
```bash
python3 photo_to_pdf.py photo.jpg output.pdf
python3 photo_to_pdf.py photo.jpg output.pdf --limit 100
```

---

## Частые проблемы

**Windows: `python` не найден**
> Переустановить Python с галочкой "Add Python to PATH"

**Windows: `ghostscript` не найден после установки**
> Перезапустить `cmd` после установки Ghostscript

**Mac: `pip3` не найден**
> Использовать `pip install` или `python3 -m pip install pypdf Pillow`

**Ошибка `No module named 'pypdf'` или `No module named 'PIL'`**
> Выполнить `pip install pypdf Pillow` (Windows) или `pip3 install pypdf Pillow` (Mac/Linux)