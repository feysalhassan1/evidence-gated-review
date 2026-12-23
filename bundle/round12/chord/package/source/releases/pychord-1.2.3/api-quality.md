# pychord 1.2.3: API reference, `pychord.quality`

The documentation of release 1.2.3 for the public names defined in `pychord/quality.py`, as the project's documentation page gives it: the docstrings of that release.

## class Quality(name: str, components: Tuple[int, ...])

Chord quality 

### property Quality.quality

Get name of quality 

### Quality.get_components(root='C', visible=False)

Get components of chord quality

:param str root: the root note of the chord
:param bool visible: returns the name of notes if True
:rtype: list[str|int]
:return: components of chord quality

### Quality.append_on_chord(on_chord, root)

Append on chord

To create Am7/G
q = Quality('m7')
q.append_on_chord('G', root='A')

:param str on_chord: bass note of the chord
:param str root: root note of the chord

## class QualityManager()

Singleton class to manage the qualities 

### QualityManager.set_quality(name: str, components: Tuple[int, ...])

Set a Quality

This method will not affect any existing Chord instances.
:param name: name of quality
:param components: components of quality

### QualityManager.find_quality_from_components(components: List[int])

Find a quality from components

:param components: components of quality
