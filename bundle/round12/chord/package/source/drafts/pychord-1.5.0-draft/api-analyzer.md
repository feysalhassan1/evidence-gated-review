# pychord 1.5.0: API reference, `pychord.analyzer`

The documentation of release 1.5.0 for the public names defined in `pychord/analyzer.py`, as the project's documentation page gives it: the docstrings of that release.

### find_chords_from_notes(notes: list[str]) -> list[Chord]

Find possible chords consisting of the given notes.

Notes repeating a pitch that already appeared (e.g. octave doublings) are ignored.

:param notes: List of notes arranged from lower note, e.g. ``["C", "Eb", "G"]``.
