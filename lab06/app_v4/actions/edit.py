"""
the module edit contains only the method edit which
changes the note with the given title
"""

from actions.utils import read_notes
from actions.utils import write_notes

def edit(title, content, due_date):
    """
    the method edit changes the note with the given title
    """
    notes = read_notes()

    if title == "":
        print("No title, can't edit note.")
    elif title not in notes:
        print(f"Note with title {title} does not exist.")
    elif content == "" and due_date == "":
        print("No content or due date provided - no changes made to the note.")
    else:
        if content == "":
            notes[title]["due_date"] = due_date
            if due_date == "none":
                notes[title].pop("due_date")
        else:
            notes[title]["content"] = content
            if due_date != "":
                notes[title]["due_date"] = due_date
            if due_date == "none":
                notes[title].pop("due_date")
        write_notes(notes)
        print("Note successfully edited.")
