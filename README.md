# Cipher Fonts

Create uncopiable texts with Python using a substitution cipher. Similar to [TuringFonts](https://github.com/jfmdev/TuringFonts).

## Installation

To create a font, you must [install FontForge](https://fontforge.org/): `sudo apt install fontforge`

## Usage Examples

### Font creation

Create a ciphered font from a TrueType Format (ttf) file:

```shell
fontforge -quiet -script mk_font.py samples/sample.ttf
```

### Document creation

Create a ciphered Word document:

1. [Create a ciphered font](#font-creation). **(optional)**
2. [Install the ciphered font](./fonts/).
3. Create the ciphered Word document: `python3 mk_doc.py samples/sample.docx 'Arial Cipher'`

### Template creation

Create a **text template**, ready to apply substitution cipher:

1. [Create a ciphered font](#font-creation). **(optional)**
2. [Install the ciphered font](./fonts/).
3. Create the **text template**: `python3 mk_template.py samples/sample.txt`
4. In a Word document, copy and paste the **text template**, then apply the ciphered font.

## ModuleNotFoundError

To avoid ***ModuleNotFoundError: No module named 'fontforge***, ensure that [FontForge](https://fontforge.org/) is installed and that the script is being executed from FontForge (not from Python). Refer to the [usage examples](#usage-examples) for more guidance.
