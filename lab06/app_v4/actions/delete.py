"""
the module delete contains only the method delete which
erases the note with the given title
"""

from actions.utils import read_notes
from actions.utils import write_notes

def delete(title):
    """
    the method delete erases the note with the given title
    """
    notes = read_notes()

    if title == "":
        print("Need title.")
    elif title not in notes:
        print("Doesn't exist, can't delete.")
    else:
        del notes[title]
        write_notes(notes)
        print("Deleted.")
