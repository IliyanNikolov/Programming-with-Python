import json, os


def edit(title, content, due_date):
    notes = None
    
    if os.path.exists("notes.json"):
        with open("notes.json", "r") as f:
            try:
                notes = json.load(f)
            except:
                notes = {}
    else:
        notes = {}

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
        with open("notes.json", "w") as f:
            f.write(json.dumps(notes))
        print("Note successfully edited.")