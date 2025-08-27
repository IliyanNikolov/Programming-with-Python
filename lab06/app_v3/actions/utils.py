"""
the module utils contains the methods read_notes and write_notes 
which help with the IO operations
"""

import json
import os

def read_notes():
    """
    the method read_notes reads all notes written up to this point in the file notes.json
    and returns a dictionary with the appropriate information
    """
    result = None
    if os.path.exists("notes.json"):
        with open("notes.json", "r", encoding="UTF8") as notes_file:
            try:
                result = json.load(notes_file)
            except json.JSONDecodeError as exc:
                print(exc)
                result = {}
    else:
        result = {}
    return result

def write_notes(notes):
    """
    the method write_notes rewrites the file notes.json 
    with all the information given in the notes parameter
    """
    with open("notes.json", "w", encoding="UTF8") as notes_file:
        notes_file.write(json.dumps(notes))
