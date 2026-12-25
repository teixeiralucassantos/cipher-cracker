"""Substitution cipher cracker via letter-frequency analysis, built from scratch."""

from .cipher import crack, decode, encode, letter_frequencies

__version__ = "0.1.0"

__all__ = ["letter_frequencies", "encode", "decode", "crack"]
