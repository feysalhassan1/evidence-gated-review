from .chord import Chord
from .quality import QualityManager
from .utils import note_to_val


def find_chords_from_notes(notes: list[str]) -> list[Chord]:
    """
    Find possible chords consisting of the given notes.

    Duplicate pitch notes (including an octave duplicate of the root) are ignored per documentation.
    """

    """
    Find possible chords consisting of the given notes.

    :param notes: List of notes arranged from lower note, e.g. ``["C", "Eb", "G"]``.
    """
    if not notes:
        raise ValueError("Please specify notes which consist a chord.")
    root = notes[0]
    root_and_positions = []
    for rotated_notes in get_all_rotated_notes(notes):
        # Remove duplicate pitch notes (including octave duplicates of the root)
        seen_vals = set()
        filtered_notes = []
        for n in rotated_notes:
            v = note_to_val(n) % 12
            if v not in seen_vals:
                seen_vals.add(v)
                filtered_notes.append(n)
        rotated_root = filtered_notes[0]
        root_and_positions.append(
            (rotated_root, notes_to_positions(filtered_notes, filtered_notes[0]))
        )
    chords = []
    for temp_root, positions in root_and_positions:
        # Skip chords whose root pitch duplicates the original root pitch (enharmonic equivalents),
        # but keep the chord when the spelling matches the original root.
        if temp_root != root and note_to_val(temp_root) % 12 == note_to_val(root) % 12:
            continue
        quality = QualityManager().find_quality_from_components(positions)
        if quality is None:
            continue
        if temp_root == root:
            chord_str = f"{root}{quality.quality}"
        else:
            chord_str = f"{temp_root}{quality.quality}/{root}"
        chords.append(Chord(chord_str))
    # Deduplicate chords preserving order
    seen = set()
    unique_chords = []
    for c in chords:
        rep = repr(c)
        if rep not in seen:
            seen.add(rep)
            unique_chords.append(c)
    return unique_chords


def notes_to_positions(notes: list[str], root: str) -> list[int]:
    """
    Get notes positions from the root note.

    >>> notes_to_positions(["C", "E", "G"], "C")
    [0, 4, 7]

    :param notes: List of notes.
    :param root: Root note.
    """
    root_pos = note_to_val(root)
    current_pos = root_pos
    positions = []
    for note in notes:
        note_pos = note_to_val(note)
        if note_pos < current_pos:
            note_pos += 12 * ((current_pos - note_pos) // 12 + 1)
        positions.append(note_pos - root_pos)
        current_pos = note_pos
    return positions


def get_all_rotated_notes(notes: list[str]) -> list[list[str]]:
    """
    Get all rotated notes.

    get_all_rotated_notes([A,C,E]) -> [[A,C,E],[C,E,A],[E,A,C]]
    """
    notes_list = []
    for x in range(len(notes)):
        notes_list.append(notes[x:] + notes[:x])
    return notes_list
