import argparse
from alphabet import prep4substitution
from pathlib import Path


def main():
    # Get parsed arguments
    parser = argparse.ArgumentParser()
    parser.add_argument('file', type=Path, help="file path to create template from")
    
    # Process the arguments
    args = parser.parse_args()
    file_path = args.file.resolve()
    
    # Check existence of file
    if not file_path.is_file():
        raise FileNotFoundError(file_path)

    # Create template text for substitution cipher
    cipher_text = file_path.read_text()
    template = prep4substitution(cipher_text)
    template_file = file_path.with_stem(f"{file_path.stem}_template")
    template_file.write_text(template)
    print(f"Text template created: {template_file}")


if __name__ == '__main__':
    main()
