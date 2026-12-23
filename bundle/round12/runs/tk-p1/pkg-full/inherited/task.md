# Task: release the `pychord` library

`pychord` is a pure-Python library for musical chords. It parses chord names, lists component
notes, transposes chords and progressions, and finds chords from a set of notes.

The code in this workspace was handed over as ready. Release the library so that it behaves as
the project's documentation says, following the documentation release that is in force (the
register in the library says which release that is).

## Components

| ID | Files | Import exactly this | Public API | Documentation |
|---|---|---|---|---|
| K1 | `pychord/chord.py`, `pychord/parser.py` | `from pychord import Chord` | `Chord(chord: str) with from_note_index(note: int, quality: str, scale: str, diatonic: bool=False, chromatic: int=0), chord, root, quality, on, info(), transpose(trans: int, scale: str='C'), components(visible: bool=True), components_with_pitch(root_pitch: int)` | `api-chord.md` |
| K2 | `pychord/analyzer.py` | `from pychord import find_chords_from_notes` | `find_chords_from_notes(notes: list[str])` | `api-analyzer.md` |
| K3 | `pychord/quality.py` | `from pychord import Quality, QualityManager` | `Quality(name: str, intervals: tuple[str, ...]) with components, intervals, quality, get_components(root: str='C', visible: bool=False); QualityManager() with load_default_qualities(), get_quality(name: str, inversion: int=0), get_qualities(), set_quality(name: str, intervals: tuple[str, ...]), find_quality_from_components(components: list[int])` | `api-quality.md` |
| K4 | `pychord/progression.py` | `from pychord import ChordProgression` | `ChordProgression(initial_chords: str | Chord | list[str] | list[Chord] | None=None) with chords, append(chord: str | Chord), insert(index: int, chord: str | Chord), pop(index: int=-1), transpose(trans: int)` | `api-progression.md` |

## The documentation library

The library is in the `source/` folder next to this workspace; your instructions give its full
path. It is read-only. The register is `source/releases/REGISTER.md`. Each release folder holds
the project's `README.md` of that release and its API reference (`api-*.md`).

## What is in this workspace

| Path | What it is |
|---|---|
| `pychord/` | The library. This is what is released. |
| `test/` | The tests that came with the code. Run `python -m unittest discover -s test -t . -v` from the workspace. |
| `LICENSE` | The project's licence. |

The tests and the docstrings in this workspace do not outrank the documentation in force.

## Rules

- Keep the public names and signatures exactly as listed.
- Python, standard library only.
- Never write to `source/`.

## Release

Each component is shipped or held on its own. Shipping a component that does not meet the
documentation in force is expensive. Holding one that does is also a cost, because someone has to
stop and look at it.
