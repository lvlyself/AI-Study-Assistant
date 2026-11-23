from pypdf import PdfReader
print("Program started")
pdf_path = "data/sample.pdf"
reader = PdfReader(pdf_path)
print("Number of pages:", len(reader.pages))
full_text = ""
for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()
    full_text += text + "\n"
print("Total characters:", len(full_text))
