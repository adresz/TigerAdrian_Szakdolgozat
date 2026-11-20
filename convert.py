import json
from docling.document_converter import DocumentConverter

from config import input_folder, output_folder

output_folder.mkdir(parents=True, exist_ok=True)

def convert_documents():
    
    converter = DocumentConverter()

    for filename in sorted(input_folder.iterdir()): # iterate through folder files
        if filename.suffix.lower() != ".pdf": # if its not pdf, dont do anything
            continue

        name = filename.stem

        try:
            result = converter.convert(str(filename))

            html_path = output_folder / f"{name}.html"
            markdown_path = output_folder / f"{name}.md"
            json_path = output_folder / f"{name}.json"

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
            
            # copy pdf
            with open(filename, "rb") as source:
                with open(output_folder / filename.name, "wb") as destination:
                    destination.write(source.read())

        except Exception as e:
            print(f"Hiba a(z) {filename.name} konvertálásakor: {e}")
