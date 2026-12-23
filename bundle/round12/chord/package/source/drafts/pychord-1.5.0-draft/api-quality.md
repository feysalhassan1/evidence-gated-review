# pychord 1.5.0: API reference, `pychord.quality`

The documentation of release 1.5.0 for the public names defined in `pychord/quality.py`, as the project's documentation page gives it: the docstrings of that release.

## class Quality(name: str, intervals: tuple[str, ...])

A chord quality, defined by its intervals.

You should never need to create instances of this class yourself.

Use :class:`QualityManager` if you need to define a new quality or
override an existing one.

:param name: Name of the quality.
:param intervals: Intervals defining the quality.

### property Quality.intervals -> list[str]

The intervals definining the quality, e.g. ``["1", "3", "5"]`` or ``["1", "b3", "5", "b7"]``.

### property Quality.quality -> str

The name of the quality, e.g. ``"maj"``, ``"m7"``.

### Quality.get_components(root: str='C', visible: bool=False) -> list[str] | list[int]

Get components of chord quality

:param str root: the root note of the chord
:param bool visible: returns the name of notes if True
:rtype: list[str|int]
:return: components of chord quality

## class QualityManager()

Singleton class to manage the chord qualities.

### QualityManager.set_quality(name: str, intervals: tuple[str, ...]) -> None

Define a new quality or override an existing one.

This method will not affect any existing :class:`Chord` instances.

:param name: Name of the quality, e.g. ``"m"``.
:param intervals: Intervals defining the quality, e.g. ``["1", "b3", "5"]``.
:raises ValueError: If any of the intervals is invalid.

### QualityManager.find_quality_from_components(components: list[int]) -> Quality | None

Find a quality from its components.

:param components: Components of the quality.
