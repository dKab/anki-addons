from aqt import gui_hooks, mw
from aqt.utils import showInfo

def normalize(note):
    if "Artikel" not in note:
        return False

    artikel = note["Artikel"].strip().lower()
    farbe = note["Farbe"].strip()

    changed = False

    if ((not farbe) or (artikel in ["e", "s", "r", "-e", "-s", "-r"])):
        if artikel in ["der", "-r", "r"]:
            note["Artikel"] = "der"
            note["Farbe"] = "b"
            changed = True
        elif artikel in ["die", "-e", "e"]:
            note["Artikel"] = "die"
            note["Farbe"] = "r"
            changed = True
        elif artikel in ["das", "-s", "s"]:
            note["Artikel"] = "das"
            note["Farbe"] = "g"
            changed = True

    return changed

# ✅ FIXED: only ONE argument
def on_add_note(note):
    normalize(note)

def on_editor_did_unfocus_field(changed, note, current_field_idx):
    normalize(note)
    return changed

def fix_deck_on_startup():
    deck_name = "German"

    note_ids = mw.col.find_notes(f'deck:"{deck_name}"')

    total = len(note_ids)
    inspected = 0
    updated = 0

    for nid in note_ids:
        note = mw.col.get_note(nid)
        inspected += 1

        if normalize(note):
            note.flush()
            updated += 1

    showInfo(
        f"Deck: {deck_name}\n"
        f"Total found: {total}\n"
        f"Inspected: {inspected}\n"
        f"Updated: {updated}"
    )

# Hooks
gui_hooks.add_cards_did_add_note.append(on_add_note)
gui_hooks.editor_did_unfocus_field.append(on_editor_did_unfocus_field)
gui_hooks.main_window_did_init.append(lambda: fix_deck_on_startup())