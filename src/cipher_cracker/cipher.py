"""A substitution cipher cracker - built from scratch - breaks a
simple letter-for-letter substitution cipher using frequency
analysis: it counts how often each ciphertext letter appears, lines
that ranking up against the well-known frequency ranking of letters
in ordinary English text, and uses that alignment as its best guess
for the substitution mapping.

## Why letter frequency is a usable signal at all

In any reasonably long passage of English, 'e' shows up far more
often than 'z', and that overall ranking of letters by frequency
("ETAOIN SHRDLU...") stays roughly stable across most ordinary text
- a substitution cipher scrambles *which* symbol stands for each
letter, but it can't change *how often* the real underlying letter
occurs. So whichever ciphertext symbol appears most often is very
likely standing in for 'e', the second-most-often symbol is very
likely standing in for 't', and so on down the ranking.

## Why this is a guess, not a guaranteed crack

Frequency analysis only works well when there's enough ciphertext
for the letter counts to approximate the real English distribution
- a short message can easily have, say, more 'z's than 'e's just by
chance, which would throw off the ranking-based guess. `crack`
always returns *some* mapping and decoded guess, but on short or
unusual text that guess can be wrong for some letters; this module
makes no claim beyond "this is frequency analysis's best guess."

## Why encode/decode use the same mapping format

`encode` and `decode` are each other's exact inverse given the same
`{plain_letter: cipher_letter}` mapping - decoding re-derives the
`{cipher_letter: plain_letter}` lookup by inverting it, so a round
trip through `decode(encode(text, mapping), mapping)` always
reconstructs the original text exactly, which is what the tests
use as a ground-truth check on the cipher mechanics themselves,
separate from how good any particular frequency-based guess is.
"""

from __future__ import annotations

from collections import Counter

__all__ = ["letter_frequencies", "encode", "decode", "crack"]

# Standard English letter frequency ranking, most common first.
_ENGLISH_FREQUENCY_ORDER = "etaoinshrdlcumwfgypbvkjxqz"


def letter_frequencies(text):
    """Returns a `{letter: count}` map of how often each lowercase
    letter appears in `text`, ignoring non-letters."""
    counts = Counter(ch for ch in text.lower() if ch.isalpha())
    return dict(counts)


def encode(text, mapping):
    """Returns `text` with every letter replaced according to
    `mapping` (a `{plain_letter: cipher_letter}` dict), preserving
    case and leaving non-letters untouched."""
    result = []
    for ch in text:
        lower = ch.lower()
        if lower in mapping:
            replacement = mapping[lower]
            result.append(replacement.upper() if ch.isupper() else replacement)
        else:
            result.append(ch)
    return "".join(result)


def decode(text, mapping):
    """Returns `text` decoded using `mapping` (a
    `{plain_letter: cipher_letter}` dict) - the inverse of
    `encode` with the same mapping."""
    inverse = {cipher: plain for plain, cipher in mapping.items()}
    return encode(text, inverse)


def crack(ciphertext):
    """Returns `(mapping, decoded_guess)`: a best-guess
    `{cipher_letter: plain_letter}` mapping built by ranking
    ciphertext letters by frequency and aligning that ranking with
    standard English letter frequency, plus the resulting decoded
    text."""
    frequencies = letter_frequencies(ciphertext)
    ranked_cipher_letters = sorted(
        frequencies, key=lambda letter: frequencies[letter], reverse=True
    )

    mapping = {}
    for cipher_letter, plain_letter in zip(ranked_cipher_letters, _ENGLISH_FREQUENCY_ORDER):
        mapping[cipher_letter] = plain_letter

    decoded = []
    for ch in ciphertext:
        lower = ch.lower()
        if lower in mapping:
            replacement = mapping[lower]
            decoded.append(replacement.upper() if ch.isupper() else replacement)
        else:
            decoded.append(ch)

    return mapping, "".join(decoded)
