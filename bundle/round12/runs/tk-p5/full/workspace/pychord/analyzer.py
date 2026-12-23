from .chord import Chord
from .quality import QualityManager
from .utils import note_to_val


def find_chords_from_notes(notes: list[str]) -> list[Chord]:
    """
    Find possible chords consisting of the given notes.

    :param notes: List of notes arranged from lower note, e.g. ``["C", "Eb", "G"]``.
    """
    if not notes:
        raise ValueError("Please specify notes which consist a chord.")
    root = notes[0]
    root_and_positions = []
    for rotated_notes in get_all_rotated_notes(notes):
        rotated_root = rotated_notes[0]
        root_and_positions.append(
            (rotated_root, notes_to_positions(rotated_notes, rotated_notes[0]))
        )
    chords: list[Chord] = []
    for temp_root, positions in root_and_positions:
        quality = QualityManager().find_quality_from_components(positions)
        if quality is None:
            continue
        if temp_root == root:
            chord_str = f"{root}{quality.quality}"
        else:
            chord_str = f"{temp_root}{quality.quality}/{root}"
        chords.append(Chord(chord_str))
    # Deduplicate chords while preserving order – repeated pitch classes can lead
    # to the same chord being discovered multiple times (e.g. when the input
    # contains an octave duplication of the root). The source specification does
    # not require duplicate entries.
    seen = set()
    unique_chords: list[Chord] = []
    for ch in chords:
        s = str(ch)
        if s not in seen:
            seen.add(s)
            unique_chords.append(ch)
    return unique_chords


def notes_to_positions(notes: list[str], root: str) -> list[int]:
    """Convert a list of notes to semitone offsets from ``root``.

    The original implementation kept every note, which meant that octave
    doublings (identical pitch classes) produced duplicate offsets.  The
    documentation for :func:`find_chords_from_notes` explicitly states that
    *"Notes repeating a pitch that already appeared (e.g. octave doublings) are
    ignored."*  To obey the source we filter out duplicate pitch‑class offsets
    while preserving the order of first occurrence.

    >>> notes_to_positions(["C", "E", "G"], "C")
    [0, 4, 7]

    :param notes: List of note strings.
    :param root: Root note string.
    :return: List of unique offsets (in semitones) from ``root``.
    """
    root_pos = note_to_val(root)
    current_pos = root_pos
    raw_positions: list[int] = []
    for note in notes:
        note_pos = note_to_val(note)
        # Ensure monotonic increase relative to the previous note.
        if note_pos < current_pos:
            note_pos += 12 * ((current_pos - note_pos) // 12 + 1)
        raw_positions.append(note_pos - root_pos)
        current_pos = note_pos
    # Remove duplicate pitch‑class offsets while keeping the first occurrence.
    seen = set()
    positions: list[int] = []
    for off in raw_positions:
        if off % 12 not in seen:
            seen.add(off % 12)
            positions.append(off)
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
