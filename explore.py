# import pypdf
# import pytesseract
# import PIL



# print("pypdf version:", pypdf.__version__)
# print("pytesseract version:", pytesseract.__version__)
# print("PIL version:", PIL.__version__)




# print(dir(pypdf))
# print(dir(pytesseract))
# print(dir(PIL))




# from pypdf import PdfReader
# from PIL import Image

# reader= PdfReader ("/Users/ayushkumarsingh/Desktop/gen Ai 8th/2-12/sample.pdf")
# print(len(reader.pages))

# for page in reader.pages:
#     text = page.extract_text()
#     print(text)




from pypdf import PdfReader
from PIL import Image
from pytesseract import pytesseract
from pathlib import Path

path = Path("/Users/ayushkumarsingh/Desktop/gen Ai 8th/2-12/sample.pdf")
output_folder = Path("output/images")
output_folder.mkdir(parents= True, exist_ok=True)

reader = PdfReader(path)
print((f"Number of pages in the PDF: {len(reader.pages)}"))
print((f"extracting image from {path} and saving to {output_folder}"))

with open(path, "w", encoding="utf-8") as file:
    for page in reader.pages:
        for images in page.images:
            text = pytesseract.image_to_string(images)
            print(text)
            file.write(text)



