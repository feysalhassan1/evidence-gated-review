# pychord 1.2.3: API reference, `pychord.progression`

The documentation of release 1.2.3 for the public names defined in `pychord/progression.py`, as the project's documentation page gives it: the docstrings of that release.

## class ChordProgression(initial_chords: Union[str, Chord, List[Union[str, Chord]]]=[])

Class to handle chord progressions.

Attributes:
    _chords: component chords of chord progression.

### property ChordProgression.chords -> List[Chord]

Get component chords of chord progression 

### ChordProgression.append(chord: Union[str, Chord]) -> None

Append a chord to chord progressions

:param chord: A chord to append

### ChordProgression.insert(index: int, chord: Union[str, Chord]) -> None

Insert a chord to chord progressions

:param index: Index to insert a chord
:param chord: A chord to insert

### ChordProgression.pop(index: int=-1) -> Chord

Pop a chord from chord progressions

:param index: Index of the chord to pop (default: -1)

### ChordProgression.transpose(trans: int) -> None

Transpose whole chord progressions

:param trans: Transpose key
