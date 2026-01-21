"""
Please implement this stub function to match the documentation.
As always, make sure to implement tests in the tests directory.
"""

from typing import Optional


def most_common_letter(s: str) -> Optional[str]:
    """Finds the most common letter in a given string.
   
    Parameters
    ----------
    s : str
        The input string
   
    Returns
    -------
    Optional[str]
        The most common letter in the string. If there is a tie, return the
        letter that comes first alphabetically.
        Ignore case -- 'a' is equal to 'A'. Non-letter characters should be ignored.
        If there are no letters in the string, return None.
    """
    counts: dict[str, int] = {}

    if len(s) == 0:
        return None
    for ch in s:
        if ch.isalpha():
            ch = ch.lower()
            counts[ch] = counts.get(ch, 0) + 1
    if not counts:
        return None

    best_letter: Optional[str] = None
    best_count = 0
    for letter, count in counts.items():
        if count > best_count:
            best_count = count
            best_letter = letter
        elif count == best_count and (best_letter is None or letter < best_letter):
            best_letter = letter
    return best_letter
