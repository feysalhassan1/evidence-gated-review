# pychord 1.5.0: API reference, `pychord.progression`

The documentation of release 1.5.0 for the public names defined in `pychord/progression.py`, as the project's documentation page gives it: the docstrings of that release.

## class ChordProgression(initial_chords: str | Chord | list[str] | list[Chord] | None=None)

A chord progression, which is a sequence of :class:`Chord` instances.

:class:`Chord` instances passed to the progression are copied, so later
changes to them do not affect the progression and vice versa.

:param initial_chords: Initial chord or chords of the chord progression.

### property ChordProgression.chords -> list[Chord]

A copy of the list of component chords.

Modifying the returned list does not change the progression; use
:meth:`append`, :meth:`insert`, :meth:`pop` or item assignment instead.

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

### ChordProgression.transpose(trans: int, scale: str='C') -> None

Transpose the whole chord progression.

:param trans: The number of semitones.
:param scale: Key scale used to spell the transposed notes.
