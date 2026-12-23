# pychord 1.4.2: API reference, `pychord.progression`

The documentation of release 1.4.2 for the public names defined in `pychord/progression.py`, as the project's documentation page gives it: the docstrings of that release.

## class ChordProgression(initial_chords: str | Chord | list[str] | list[Chord] | None=None)

A chord progression, which is a sequence of :class:`Chord` instances.

:param initial_chords: Initial chord or chords of the chord progression.

### property ChordProgression.chords -> list[Chord]

The component chords of the chord progression.

### ChordProgression.append(chord: str | Chord) -> None

Append a chord to the chord progression.

:param chord: A chord to append.

### ChordProgression.insert(index: int, chord: str | Chord) -> None

Insert a chord into the chord progression.

:param index: Index to insert a chord.
:param chord: A chord to insert.

### ChordProgression.pop(index: int=-1) -> Chord

Pop a chord from the chord progression.

:param index: Index of the chord to pop (default: -1).

### ChordProgression.transpose(trans: int) -> None

Transpose the whole chord progression.

:param trans: The number of semitones.
