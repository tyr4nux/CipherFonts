import unicodedata

# Vowels are changed for other vowels for accent compatibility
# Letter 'N' stays the same for displaying 'Ñ' correctly
ALPHABET = {
    'A': 'E',
    'B': 'V',
    'C': 'M',
    'D': 'S',
    'E': 'A',
    'F': 'G',
    'G': 'Y',
    'H': 'T',
    'I': 'O',
    'J': 'X',
    'K': 'P',
    'L': 'D',
    'M': 'W',
    'N': 'N',
    'O': 'I',
    'P': 'B',
    'Q': 'Z',
    'R': 'L',
    'S': 'R',
    'T': 'H',
    'U': 'U',
    'V': 'K',
    'W': 'C',
    'X': 'J',
    'Y': 'F',
    'Z': 'Q',
}

# Add accentuated vowels
for vowel in 'AEIOU':
    for name in (
        "LATIN CAPITAL LETTER {} WITH GRAVE",
        "LATIN CAPITAL LETTER {} WITH ACUTE",
        "LATIN CAPITAL LETTER {} WITH CIRCUMFLEX",
        "LATIN CAPITAL LETTER {} WITH DIAERESIS"
    ):
        accent_vowel = unicodedata.lookup(name.format(vowel))
        ALPHABET[accent_vowel] = unicodedata.lookup(name.format(ALPHABET[vowel]))

# Add lowercase letters
for key, value in ALPHABET.copy().items():
    ALPHABET[key.lower()] = value.lower()

REV_ALPHABET = {value: key for key, value in ALPHABET.items()}
def prep4substitution(text: str):
    template = ''.join(REV_ALPHABET.get(char, char) for char in text)
    return template
