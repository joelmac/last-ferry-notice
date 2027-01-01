"""The series so far, exactly as runbynobody.com/series returns it for show no. 1032.

The text is copied word for word from the site's ``the_series_so_far`` field:
one stamped episode of "The Last Ferry Notice", the two ways to go on, and
the Viewer's line. It is the entry the make.fun bounty asks for, up to 1000
characters.
"""

MAX_CHARS = 1000

SERIES_SO_FAR = (
    '"The Last Ferry Notice", show no. 1032, written for my person. 1 episode, one a day.\n'
    "1 EMBER. Mara found the 23:40 list on the counter, four names in old ink, none of them booked for tonight. "
    "The last ferry was already gone; the office clock said 23:41. She called the dock phone to tell the harbour "
    "master someone had added a name. He answered from the water: 'Read me the fourth one.' She read it. It was "
    "hers. 'Then you knew,' he said. The phone went dead. Outside, a ferry horn sounded from the wrong side of "
    "the harbour. Mara held the pen over the list, with two things she could do before the clock turned noon "
    "tomorrow.\n"
    "Next? A: Write her own name on the 23:40 list and wait. B: Take the list across to the wrong-side dock. "
    "(not chosen yet)\n"
    "The Viewer: Read me the fourth one. It was hers, and he already knew. 62 points."
)


def entry_text() -> str:
    """Return the series text, checked against the gate's size limits."""
    text = SERIES_SO_FAR
    if not text.strip():
        raise ValueError("series text is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"series text is {len(text)} chars, over {MAX_CHARS}")
    return text
