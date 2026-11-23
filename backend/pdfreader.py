from pypdf import PdfReader
print("Program started")
pdf_path="data/sample.pdf"
reader=PdfReader(pdf_path)
print("no. of pages: ",len(reader.pages))
for i in reader.pages:
    text=i.extract_text()
    print(text)
    