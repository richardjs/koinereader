from os import environ
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles


MORPHGNT_DIR = Path(environ.get("MORPHGNT_DIR", "/usr/share/morphgnt"))

STRIP_CHARS = "⸀⸂⸃"


app = FastAPI()


def readable_pos(pos):
    return {
        "A-": "adjective",
        "C-": "conjunction",
        "D-": "adverb",
        "I-": "interjection",
        "N-": "noun",
        "P-": "preposition",
        "RA": "definite article",
        "RD": "demonstrative pronoun",
        "RI": "interrogative/indefinite pronoun",
        "RP": "personal pronoun",
        "RR": "relative pronoun",
        "V-": "verb",
        "X-": "particle",
    }[pos]


def readable_parse(parse):
    s = ""
    s += {"1": "1st person ", "2": "2nd person ", "3": "3rd person "}.get(parse[0], "")
    s += {
        "P": "present ",
        "I": "imperfect ",
        "F": "future ",
        "A": "aorist ",
        "X": "perfect ",
        "Y": "pluperfect ",
    }.get(parse[1], "")
    s += {"A": "active ", "M": "middle ", "P": "passive "}.get(parse[2], "")
    s += {
        "I": "indicative ",
        "D": "imperative ",
        "S": "subjunctive ",
        "O": "optative ",
        "N": "infinitive ",
        "P": "participle ",
    }.get(parse[3], "")
    s += {"N": "nominative ", "G": "genitive ", "D": "dative ", "A": "accusative "}.get(
        parse[4], ""
    )
    s += {"S": "singular ", "P": "plural "}.get(parse[5], "")
    s += {"M": "masculine ", "F": "feminine ", "N": "neuter "}.get(parse[6], "")
    s += {"C": "comparative ", "S": "superlative "}.get(parse[7], "")
    return s


# TODO these are stubs for more efficient retrieval methods


@app.get("/book/{book}/words")
def book_words(book):
    try:
        book_file = sorted(
            MORPHGNT_DIR.glob(f"*-{book}-morphgnt.txt", case_sensitive=False)
        )[0]
    except IndexError:
        return HTTPException(status_code=404, detail="book not found")

    data = []
    with open(book_file) as f:
        for line in f:
            for c in STRIP_CHARS:
                line = line.replace(c, "")

            _, _, _, text, _, _, _ = line.split()
            data.append(text)

    return data


@app.get("/book/{book}/word/{wordn}")
def book_word(book, wordn: int):
    try:
        book_file = sorted(
            MORPHGNT_DIR.glob(f"*-{book}-morphgnt.txt", case_sensitive=False)
        )[0]
    except IndexError:
        return HTTPException(status_code=404, detail="book not found")

    with open(book_file) as f:
        for n, line in enumerate(f):
            if n != wordn:
                continue

            for c in STRIP_CHARS:
                line = line.replace(c, "")

            verse, pos, parse, text, word, normalized, lemma = line.split()

            return {
                "verse": verse,
                "pos": readable_pos(pos),
                "parse": readable_parse(parse),
                "text": text,
                "word": word,
                "normalized": normalized,
                "lemma": lemma,
            }


app.mount("/", StaticFiles(directory="ui", html=True))
