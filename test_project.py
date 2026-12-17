from project import png_name, shirt_filename, updtimes

def test_png_name():
    assert png_name("lala") == "lala.png"
    assert png_name("123") == "123.png"
    assert png_name(" ") == " .png"

def test_shirt_filename():
    assert shirt_filename("lala") == "Shirtificate_lala.pdf"
    assert shirt_filename("123") == "Shirtificate_123.pdf"
    assert shirt_filename(" ") == "Shirtificate_ .pdf"

def test_updtimes():
    with open("__cache.txt") as f:
        index = int(f.readline())
        updtimes()
    with open("__cache.txt") as f:
        assert index == int(f.readline())-1
    with open("__cache.txt", "w") as f:
        f.write(str(index))
