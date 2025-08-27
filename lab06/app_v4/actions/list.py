"""
the module list contains only the method list_notes which
prints all notes written up to this point in the console
"""

from actions.utils import read_notes

def list_notes():
    """
    the method list_notes prints all notes written up to this point in the console
    """
    notes = read_notes()

    print("Listing notes...")
    if len(notes) == 0:
        print("Nothing to list.")
    else:
        for title in notes:
            print("- " + title + " (Due: " +
                  ("None" if notes[title].get("due_date") is None else notes[title]["due_date"]) +
                    ")")
