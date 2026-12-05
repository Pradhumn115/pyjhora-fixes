# pyjhora-fixes — community fork of PyJHora

This repository holds the **unmodified PyJHora 5.0.6 source** (from the PyPI sdist) on `main`, plus bug-fix
branches with pull requests. It exists because the original repository, `github.com/naturalstupid/pyjhora`,
is no longer available, so fixes have no upstream to go to.

- Original author: Sundar Sundaresan. License: AGPL-3.0-or-later (see `LICENSE`). All changes are marked
  in the source with `Modified <date> (pyjhora-fixes fork)` comments.
- Fixes are offered upstream: if the original repository returns, these will be sent there.

## Open fixes

- `fix/night-birth-calculations`: Gulika, Maandi and the other kaala-portion upagrahas for night births;
  Bhava, Hora, Ghati and Vighati lagna for births before sunrise; `sodhaya_pindas()` mutating its input.
  Includes regression tests.

## Settings needed to match Jagannatha Hora / jagannathahora.com

```python
from jhora import const
const.set_node_mode(False)                 # mean node (before importing drik)
const.special_lagna_continuity = False     # special lagnas from the Sun at sunrise
from jhora.panchanga import drik
drik.set_ayanamsa_mode("LAHIRI")           # default TRUE_PUSHYA also crashes on the true node
```
