import random
import string

from cipher_cracker import crack, decode, encode, letter_frequencies


class TestLetterFrequencies:
    def test_counts_each_letter_ignoring_case_and_non_letters(self):
        assert letter_frequencies("aAbbbc!!") == {"a": 2, "b": 3, "c": 1}


class TestEncodeDecode:
    def test_decode_is_the_exact_inverse_of_encode(self):
        mapping = {"a": "x", "b": "y", "c": "z"}
        encoded = encode("abc ABC", mapping)
        assert encoded == "xyz XYZ"
        assert decode(encoded, mapping) == "abc ABC"

    def test_a_round_trip_with_a_full_random_mapping_recovers_the_original(self):
        rng = random.Random(1)
        letters = list(string.ascii_lowercase)
        shuffled = letters[:]
        rng.shuffle(shuffled)
        mapping = dict(zip(letters, shuffled))
        text = "the quick brown fox jumps over the lazy dog many times today"
        assert decode(encode(text, mapping), mapping) == text


class TestCrack:
    LONG_TEXT = (
        "it is a truth universally acknowledged that a single man in "
        "possession of a good fortune must be in want of a wife. however "
        "little known the feelings or views of such a man may be on his "
        "first entering a neighborhood this truth is so well fixed in the "
        "minds of the surrounding families that he is considered as the "
        "rightful property of some one or other of their daughters."
    ) * 3

    def test_correctly_identifies_the_single_most_frequent_letter(self):
        """The strongest reliable correctness check for frequency
        analysis: the single most common letter in long English
        text is 'e' by a wide margin, so this is the one guess
        frequency analysis should get right almost every time,
        regardless of which random substitution was used."""
        rng = random.Random(1)
        letters = list(string.ascii_lowercase)
        shuffled = letters[:]
        rng.shuffle(shuffled)
        mapping = dict(zip(letters, shuffled))

        cipher_text = encode(self.LONG_TEXT, mapping)
        guessed_mapping, _ = crack(cipher_text)

        e_cipher_letter = mapping["e"]
        assert guessed_mapping[e_cipher_letter] == "e"

    def test_gets_a_meaningful_fraction_of_letters_right_on_long_text(self):
        rng = random.Random(1)
        letters = list(string.ascii_lowercase)
        shuffled = letters[:]
        rng.shuffle(shuffled)
        mapping = dict(zip(letters, shuffled))

        cipher_text = encode(self.LONG_TEXT, mapping)
        guessed_mapping, _ = crack(cipher_text)

        correct = sum(
            1 for plain in letters
            if guessed_mapping.get(mapping[plain]) == plain
        )
        assert correct >= 6

    def test_crack_on_an_empty_string_returns_empty_results_without_error(self):
        mapping, decoded = crack("")
        assert mapping == {}
        assert decoded == ""
