# pychord 1.2.3: API reference, `pychord.chord`

The documentation of release 1.2.3 for the public names defined in `pychord/chord.py`, as the project's documentation page gives it: the docstrings of that release.

## class Chord(chord: str)

Class to handle a chord.

Attributes:
    _chord: Name of the chord. (e.g. C, Am7, F#m7-5/A)
    _root: The root note of chord. (e.g. C, A, F#)
    _quality: The quality of chord. (e.g. maj, m7, m7-5)
    _appended: The appended notes on chord.
    _on: The base note of slash chord.

### classmethod Chord.from_note_index(note: int, quality: str, scale: str, diatonic: bool=False, chromatic: int=0) -> 'Chord'

Create a Chord from note index in a scale

Chord.from_note_index(1, "", "Cmaj") returns I of C major => Chord("C")
Chord.from_note_index(3, "m7", "Fmaj") returns IIImin of F major => Chord("Am7")
Chord.from_note_index(5, "7", "Amin") returns Vmin of A minor => Chord("E7")
Chord.from_note_index(2, "", "Cmaj") returns II of C major => Chord("D")
Chord.from_note_index(2, "m", "Cmaj") returns IImin of C major => Chord("Dm")
Chord.from_note_index(2, "", "Cmaj", diatonic=True) returns IImin of C major => Chord("Dm")
Chord.from_note_index(2, "", "Cmin", chromatic=-1) returns bII of C minor => Chord("Db")

:param note: Scale degree of the chord's root (1-7)
:param quality: Quality of the chord (e.g. m7, sus4)
:param scale: Base scale (e.g. Cmaj, Amin, F#maj, Ebmin)
:param diatonic: If True, chord quality is determined using the base scale (overrides :param quality)
:param chromatic: Lower or raise the scale degree (and all notes of the chord) by semitone(s)

### property Chord.chord

The name of chord 

### property Chord.root

The root note of chord 

### property Chord.quality

The quality of chord 

### property Chord.appended

The appended notes on chord 

### property Chord.on

The base note of slash chord 

### Chord.info()

Return information of chord to display 

### Chord.transpose(trans: int, scale: str='C') -> None

Transpose the chord

:param trans: Transpose key
:param scale: key scale

### Chord.components(visible: bool=True) -> Union[List[str], List[int]]

Return the component notes of chord

:param visible: returns the name of notes if True else list of int
:return: component notes of chord

### Chord.components_with_pitch(root_pitch: int) -> List[str]

Return the component notes of chord formatted like ["C4", "E4", "G4"]

:param root_pitch: the pitch of the root note
:return: component notes of chord
