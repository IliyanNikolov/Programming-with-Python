"""
the module add contains only the method add which
adds a new note with the given information
"""
from actions.utils import read_notes
from actions.utils import write_notes


def add(title, content, due_date):
    """
    the method add adds a new note with the given information
    """
    notes = read_notes()

    if title == "":
        print("No title, can't add note.")
    elif content == "":
        print("No content, can't add note.")
    elif title in notes:
        print("Already exists, won't overwrite.")
    else:
        if due_date:
            notes[title] = {
                "content": content,
                "due_date": due_date
            }
        else:
            notes[title] = {
                "content": content,
            }
        write_notes(notes)
        print("Added new note", title)
