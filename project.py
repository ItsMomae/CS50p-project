from fpdf import FPDF # type: ignore
from pdf2image import convert_from_path # type: ignore
from os import path, listdir, makedirs

try:
    with open("__cache.txt", "r") as f:
        index = int(f.read())
except (FileNotFoundError, ValueError):
    index = 0
drctry = path.join('output', f"Shirts_{index}")

def updtimes():
    with open("__cache.txt", "w") as f:
        f.write(f"{index + 1}")


def img_maker(shirts):
    for n in range(shirts):
        print(f"Image {n + 1}")
        make_shirt(input("Name: ").strip().title(), font_selector())
    convertQ = input("Do you want to convert PDF into PNG?(y or n) ").strip()
    while convertQ.lower() != 'y' and convertQ.lower() != 'n':
        convertQ = input("Please enter either Yes(y) or No(n).")
    if convertQ.lower() == "y":
        images = list(map(image_converter, listdir(drctry)))
        return images
        

def font_selector():
    font = input("Enter the font you want or keep default?(Font name / d) ")
    if font.strip().lower() == "d":
        return "Helvetica"
    return font.strip()


def make_shirt(nm, fnt):
    pdf = FPDF()
    pdf.add_page()
    if fnt != "Helvetica":
        try:
            pdf.add_font(fnt, style="", fname=path.join('Fonts',f'{fnt}.ttf'))
            pdf.set_font(fnt, size=32)
        except (RuntimeError, OSError, ValueError):
            print("Font does not exist or isn't supported, switching to default font.")
            pdf.set_font("Helvetica",style="B", size=32)
    else:
       pdf.set_font("Helvetica",style="B", size=32) 
    pdf.ln(25)
    pdf.cell(0,0, 'CS50 Shirtificate', align="C")
    pdf.image("shirtificate.png", 0, 75)
    pdf.ln(125)
    pdf.cell(0, 0, f'{nm} took CS50', align="C")
    pdf.output(path.join(drctry,shirt_filename(nm)))


def image_converter(nm):
    if nm.endswith(".pdf"):
        image = convert_from_path(path.join(drctry, nm))
        for i in image:
            i.save(path.join(drctry, png_name(nm)), 'png')


def main():
    nOShirts = int(input("N.O shirts: "))
    makedirs(drctry, exist_ok=True)
    updtimes()
    img_maker(nOShirts)



def png_name(pdf_name):
    return pdf_name.removesuffix(".pdf") + ".png"


def shirt_filename(name):
    filename = f"Shirtificate_{name}.pdf"
    shirtnameindex = 1
    while path.exists(path.join(drctry,filename)):
        shirtnameindex += 1
        filename = f"Shirtificate_{name} {shirtnameindex}.pdf"
    return filename

if __name__ == "__main__":
    main()
