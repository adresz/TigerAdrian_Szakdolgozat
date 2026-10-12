import json
from docling.document_converter import DocumentConverter

converter = DocumentConverter()
result = converter.convert("../input_documents/01.pdf")

with open("../converted_documents/01.html", "w", encoding="utf-8") as file:
    file.write(result.document.export_to_html())

with open("../converted_documents/01.md", "w", encoding="utf-8") as file:
    file.write(result.document.export_to_markdown())

with open("../converted_documents/01.json", "w", encoding="utf-8") as file:
    json.dump(
        result.document.export_to_dict(), # Convert to python dictionary and saving that
        file,
        ensure_ascii=False, # Needed for non ascii characters
        indent=2, # Spacing for better reading
    )