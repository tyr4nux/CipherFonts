import argparse
import fontforge
from alphabet import ALPHABET
from pathlib import Path


def cipher_ttf(ttf_file: str):
    """Transform a font file using a substitution cipher"""

    # Copy the font characters
    font = fontforge.open(ttf_file)
    font.selection.all()
    font.copy()

    # Paste them into a new font file
    tmp_font = fontforge.font()
    tmp_font.selection.all()
    tmp_font.paste()

    # Substitute characters in the font
    for key, value in ALPHABET.items():
        tmp_font.selection.select(value)
        tmp_font.copy()
        font.selection.select(key)
        font.paste()

    # Modify font metadata
    font.familyname += " Cipher"
    font.fullname += " Cipher"
    font.fontname += "Cipher"

    # Create the custom font file
    ttf_file = Path(ttf_file).resolve()
    ttf_file = ttf_file.with_stem(f"{ttf_file.stem}Cipher")
    ttf_file.unlink(True)
    font.generate(str(ttf_file))
    font.close()

    return ttf_file


def main():
    # Get parsed arguments
    parser = argparse.ArgumentParser(usage=f"fontforge -quiet -script {Path(__file__).name} file.ttf")
    parser.add_argument('file', type=Path, help="path to TTF font file")

    # Process the arguments
    args = parser.parse_args()
    ttf_file = args.file.resolve()

    # Check existence of font file
    if not ttf_file.is_file():
        raise FileNotFoundError(ttf_file)
    
    ciphered_font = cipher_ttf(str(ttf_file))
    print(f"Ciphered font created: {ciphered_font}")


if __name__ == '__main__':
    main()
