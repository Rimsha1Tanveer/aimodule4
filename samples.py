
# Language Detective
# Words used to recognize languages

LANGUAGE_WORDS = {

    "English": [
        "the", "is", "are", "hello", "good",
        "school", "water", "morning", "friend","love"
    ],

    "Spanish": [
        "hola", "como", "estas", "donde",
        "gracias", "amigo", "escuela", "agua"
    ],

    "Italian": [
        "ciao", "buongiorno", "grazie", "amico",
        "scuola", "acqua", "buona", "mattina"
    ],

    "French": [
        "bonjour", "merci", "comment", "vous",
        "ecole", "ami", "maison", "matin"
    ],

    "German": [
        "hallo", "guten", "morgen", "danke",
        "schule", "wasser", "freund", "ich"
    ],

    "Hindi": [
        "नमस्ते", "पानी", "स्कूल", "मेरा",
        "अच्छा", "दोस्त", "सुबह", "धन्यवाद"
    ],

    "Hinglish": [
        "yaar", "kaise", "hoon", "hai",
        "mera", "paani", "dost", "accha"
    ]
}


# Messages for the guessing game

CASE_FILES = [
    ("Hello, how are you?", "English"),
    ("Hola, como estas?", "Spanish"),
    ("Ciao, buongiorno amico!", "Italian"),
    ("Bonjour, comment allez vous?", "French"),
    ("Guten Morgen, mein Freund!", "German"),
    ("नमस्ते, मेरा दोस्त", "Hindi"),
    ("Yaar, kaise ho?", "Hinglish")
]
