# Shirtificate but better

#### Video Demo: [Shirtificates but better( CS50P project)](https://youtu.be/-mA6WZQgGeU)

#### Description:

this a better version of shirtificate (yes the problem set) but adds more functionality to it.

Features:

1- Bulk create: allows you to create multiple tshirts in one go by the number you specify

2- saves every run in its own folder by using a simple cache system

3- adds the ability to convert the pdf file into png

4- allows you to add fonts and select them

## How it works

When you run `project.py`, it first asks how many shirts you want. Then it asks whether you want the PDFs converted into PNGs. For each shirt it asks for a name and a font. The program builds a PDF with the text "CS50 Shirtificate" at the top, the shirt image in the middle, and "[the name of the person] took CS50" on the shirt. All the shirts from one run are saved together in the same folder, and if you chose PNG conversion, every PDF in that folder is converted at the end (the pdfs don't get deleted).

## Design choices

**Cache file.** Every run is saved in its own folder, `output/Shirts_[number]`. To know which number comes next, the program stores a number in `__cache.txt`. I chose a plain text file because it is the simplest thing that survives between runs, and it needs no database or extra library. If the file is missing or broken, the counter starts again from 0, so a fresh copy of the project still works.

**Fonts.** Custom fonts are loaded from the `Fonts` folder, and you type the font's file name without `.ttf` (font must be ttf). If the font cannot be found or loaded, the program prints a message and falls back to Helvetica instead of crashing, so one typing mistake does not ruin a bulk run.

**Small functions.** I split the code into small functions that each do one job: `font_selector` asks for the font, `make_shirt` builds one PDF, `image_converter` turns one PDF into a PNG, `updtimes` updates the cache, and `png_name` and `shirt_filename` build file names. This keeps `main` short and makes the pieces easy to test with pytest.

**One folder per run.** The run folder is created and the counter is updated once in `main`, before any shirts are made. That way bulk creation can put many shirts in the same folder, and the next run always gets a fresh one.

**PNG conversion.** The PNG option is asked once at the start, so you are not interrupted after every shirt. The conversion runs at the end and only touches the PDF files in the current run's folder.

## Usage

```bash
python project.py
```

The program will ask you for:

1. `N.O shirts:` how many shirts to create
2. `Do you want to convert PDF into PNG?(y or n)`
3. For each shirt: `Name:` and the font (a font name, or `d` for the default)

Each run is saved in `output/Shirts_[number]/`.

## Fonts

Put your `.ttf` files in the `Fonts` folder, then type the font's file name (without `.ttf`) when asked.<br>
When using Linux, make sure the fonts are all lowercase letters.

## Requirements

```bash
pip install -r requirements.txt
```

`pdf2image` also needs [Poppler](https://poppler.freedesktop.org/) installed on your system.
- on Linux:
    ```bash
    sudo apt-get install -y poppler-utils
    ```

## Tests

```bash
python -m pytest test_project.py
```

## Project files

```
.
├── project.py         # main program
├── test_project.py    # tests
├── __cache.txt        # stores the number of the next run folder
├── shirtificate.png   # the shirt image
├── requirements.txt   # dependencies
├── Fonts/             # your .ttf fonts
└── output/            # one folder per run
```

**Made by Mohammed Hamad.**

**CS50p-Project**
