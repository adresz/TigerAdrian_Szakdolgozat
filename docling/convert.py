from docling.document_converter import DocumentConverter

converter = DocumentConverter()
result = converter.convert("../input_documents/01.pdf")

with open("../converted_documents/01.html", "w", encoding="utf-8") as file:
    file.write(result.document.export_to_html())

with open("../converted_documents/01.md", "w", encoding="utf-8") as file:
    file.write(result.document.export_to_markdown())

with open("../converted_documents/01.json", "w", encoding="utf-8") as file:
    file.write(result.document.export_to_html())