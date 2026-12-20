"""One-minute recaps: the long version of each chapter's recap.

Stored on each chapter as recapLong = {text, by}, next to the short recap,
so a reader's own edits and 'used' ticks on the short version are never touched.
The hook line is shared with the short recap.
"""
LONG = {}


def LR(cid, text):
    assert cid not in LONG, cid
    LONG[cid] = " ".join(text.split())
