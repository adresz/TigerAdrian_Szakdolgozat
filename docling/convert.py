import json
import os
from docling.document_converter import DocumentConverter

input_folder = "../input_documents"
output_folder = "../converted_documents"

converter = DocumentConverter()

for filename in sorted(os.listdir(input_folder)):
    if not filename.lower().endswith(".pdf"): # if its not pdf, dont do anything
        continue

    input_path = os.path.join(input_folder, filename)

    name = os.path.splitext(filename)[0] # trim file extension

    try:
        result = converter.convert(input_path)

        html_path = os.path.join(output_folder, f"{name}.html")
        markdown_path = os.path.join(output_folder, f"{name}.md")
        json_path = os.path.join(output_folder, f"{name}.json")

        with open(html_path, "w", encoding="utf-8") as f:
            f.write(result.document.export_to_html())

        with open(markdown_path, "w", encoding="utf-8") as f:
            f.write(result.document.export_to_markdown())

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(
                result.document.export_to_dict(), # Converting to python dictionary
                f,
                ensure_ascii=False, # Disable forcing ascii
                indent=2,
            )
    except:
        print("hiba")
