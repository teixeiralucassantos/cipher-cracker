# cipher-cracker

A substitution cipher cracker - built entirely from scratch -
breaks a simple letter-for-letter substitution cipher using
frequency analysis: it counts how often each ciphertext letter
appears, lines that ranking up against the well-known frequency
ranking of letters in ordinary English text ("ETAOIN SHRDLU..."),
and uses that alignment as its best guess for the mapping.

## Decisions worth knowing

- **Letter frequency is a usable signal because a cipher can't
  change how often letters occur**: a substitution scrambles which
  symbol stands for each letter, but not how often the real
  underlying letter appears - so the most frequent ciphertext
  symbol is very likely standing in for 'e', the real most common
  English letter.
- **This is a best guess, not a guaranteed crack**: frequency
  analysis needs enough text for the counts to approximate the real
  English distribution. On the realistic-length demo passage below,
  it reliably nails 'e' (by far the most reliable single guess) and
  gets a meaningful minority of the other 25 letters right - it
  does not claim or attempt to guarantee a perfect decode.
- **`encode`/`decode` are exact inverses of each other**: decoding
  re-derives the reverse lookup by inverting the same mapping, so a
  round trip through both always reconstructs the original text
  exactly - this is checked separately from how good any particular
  frequency-based guess turns out to be.

## Usage

```python
from cipher_cracker import crack

mapping, decoded_guess = crack(ciphertext)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: encrypting and cracking
a substantial passage, showing the partial (not perfect) decode
result honestly, and confirming encode/decode stay exact inverses
through punctuation and digits.

- `test_correctly_identifies_the_single_most_frequent_letter` is
  the strongest reliable correctness check - 'e' is so dominant in
  English that frequency analysis should get this one guess right
  on long text regardless of which random substitution was used,
  unlike the full 26-letter mapping which only partially succeeds.

## Known limitations

- Frequency analysis does not reliably recover every letter,
  especially rare ones (q, z, x, j) whose counts are small enough
  that chance variation can outweigh the real English ranking - this
  is an inherent limitation of the technique, not a bug to fix.
- Only handles simple one-to-one letter substitution ciphers, not
  polyalphabetic ciphers (like Vigenère) or other cipher families.
