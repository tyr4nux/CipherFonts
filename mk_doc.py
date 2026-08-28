import argparse
from alphabet import prep4substitution
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from pathlib import Path


def font2ciphered(doc_path: str, output_path: str, font_name: str):
    
    def process_runs(runs):
        for run in runs:
            if run.text.strip() != '':
                # Transform cipher text and change font settings
                run.text = prep4substitution(run.text)
                rPr = run._element.get_or_add_rPr()
                rFonts = OxmlElement("w:rFonts")
                rFonts.set(qn("w:ascii"), font_name)
                rFonts.set(qn("w:hAnsi"), font_name)
                rFonts.set(qn("w:cs"), font_name)
                rPr.append(rFonts)
                run.font.size = Pt(12)

    # Load the document
    doc = Document(doc_path)

    # Process all paragraphs
    for paragraph in doc.paragraphs:
        process_runs(paragraph.runs)

    # Process all tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    process_runs(paragraph.runs)

    # Save the updated document
    doc.save(output_path)
    return output_path


def main():
    # Get parsed arguments
    parser = argparse.ArgumentParser()
    parser.add_argument('file', type=Path, help="path of Word document to cipher")
    parser.add_argument('fontname', help="'Arial Cipher', 'Times New Roman Cipher', etc")
    
    # Process the arguments
    args = parser.parse_args()
    word_file = args.file.resolve()
    font_name = args.fontname
    
    # Check existence of file
    if not word_file.is_file():
        raise FileNotFoundError(word_file)

    # Create ciphered document
    ciphered_file = word_file.with_stem(f"{word_file.stem}_ciphered")
    ciphered_file = font2ciphered(str(word_file), str(ciphered_file), font_name)
    print(f"Ciphered document created: {ciphered_file}")


if __name__ == '__main__':
    main()
