# pychord 1.4.1: API reference, `pychord.chord`

The documentation of release 1.4.1 for the public names defined in `pychord/chord.py`, as the project's documentation page gives it: the docstrings of that release.

## class Chord(chord: str)

A chord, made up of two or more notes.

:param chord: Name of the chord, e.g. ``"C"``, ``"Am7"``, ``"F#m7-5/A"``.

### classmethod Chord.from_note_index(note: int, quality: str, scale: str, diatonic: bool=False, chromatic: int=0) -> 'Chord'

Create a :class:`Chord` from a note index in a scale.

- ``Chord.from_note_index(1, "", "Cmaj")`` returns I of C major => Chord("C")
- ``Chord.from_note_index(3, "m7", "Fmaj")`` returns IIImin of F major => Chord("Am7")
- ``Chord.from_note_index(5, "7", "Amin")`` returns Vmin of A minor => Chord("E7")
- ``Chord.from_note_index(2, "", "Cmaj")`` returns II of C major => Chord("D")
- ``Chord.from_note_index(2, "m", "Cmaj")`` returns IImin of C major => Chord("Dm")
- ``Chord.from_note_index(2, "", "Cmaj", diatonic=True)`` returns IImin of C major => Chord("Dm")
- ``Chord.from_note_index(2, "", "Cmin", chromatic=-1)`` returns bII of C minor => Chord("Db")

:param note: Scale degree of the chord's root, ``1`` to ``7``.
:param quality: Quality of the chord, e.g. ``"m7"``, ``"sus4"``.
:param scale: Base scale, e.g. ``"Cmaj"``, ``"Amin"``, ``"F#maj"``, ``"Ebmin"``.
:param diatonic: If True, chord quality is determined using the base scale (overrides ``quality``).
:param chromatic: Lower or raise the scale degree (and all notes of the chord) by semitone(s).

### property Chord.chord -> str

The name of the chord, e.g. ``"C"``, ``"Am7"``, ``"F#m7-5/A"``.

### property Chord.root -> str

The root note of the chord, e.g. ``"C"``, ``"A"``, ``"F#"``.

### property Chord.quality -> Quality

The quality of the chord, e.g. ``"maj"``, ``"m7"``, ``"m7-5"``.

### property Chord.on -> str

The bass note of a slash chord.

### Chord.info() -> str

Return information of chord to display.

### Chord.transpose(trans: int, scale: str='C') -> None

Transpose the chord.

:param trans: The number of semitones.
:param scale: Key scale.

### Chord.components(visible: bool=True) -> list[str] | list[int]

Return the component notes of the chord.

:param visible: Returns the note names if ``True``, the note pitches otherwise.

### Chord.components_with_pitch(root_pitch: int) -> list[str]

Return the component notes of chord formatted like ``["C4", "E4", "G4"]``.

:param root_pitch: The pitch of the root note.
