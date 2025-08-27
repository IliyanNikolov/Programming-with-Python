"""
the module view contains only the method view which
prints the note with the given title
"""

from actions.utils import read_notes

def view(title):
    """
    the method view prints the note with the given title
    """
    notes = read_notes()

    if title == "":
        print("Need title.")
    elif title not in notes:
        print("Doesn't exist.")
    else:
        print(title)
        print("---")
        print(notes[title]["content"])
        print("---")
        if notes[title].get("due_date") is not None:
            print("Due:" + notes[title]["due_date"])
        else:
            print("No due date.")
