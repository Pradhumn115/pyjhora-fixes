"""Regression tests for the pyjhora-fixes fork (run: python -m pytest tests/ or python tests/test_night_birth_fixes.py).

Reference values: jagannathahora.com (Lahiri ayanamsa, mean node, special lagnas from sunrise).
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from jhora import const  # noqa: E402

const.set_node_mode(False)
const.special_lagna_continuity = False
from jhora.panchanga import drik  # noqa: E402

drik.set_ayanamsa_mode("LAHIRI")
drik.set_planet_list(set_rahu_ketu_as_true_nodes=False, include_western_planets=False)
import swisseph as swe  # noqa: E402
from jhora import utils  # noqa: E402
from jhora.horoscope.chart import ashtakavarga, charts  # noqa: E402

SIGNS = ['Ar', 'Ta', 'Ge', 'Cn', 'Le', 'Vi', 'Li', 'Sc', 'Sg', 'Cp', 'Aq', 'Pi']
CASES = [
    # (label, (y, m, d, h, min), lat, lon, tz, expected)
    ("pre-sunrise", (2005, 1, 1, 4, 45), 26.22983, 78.17337, 5.5,
     {'Kl': "Sc 12°12'", 'Mr': "Ge 27°25'", 'Ap': "Cn 19°30'", 'Yg': "Le 11°53'", 'Gk': "Vi 16°15'",
      'Md': "Vi 27°40'", 'BL': "Sc 9°51'", 'HL': "Li 3°54'", 'GL': "Ge 16°04'", 'VL': "Sg 16°52'"}),
    ("post-sunset", (1985, 3, 21, 22, 45), 19.07283, 72.88261, 5.5,
     {'Kl': "Aq 23°20'", 'Mr': "Li 8°54'", 'Ap': "Li 29°19'", 'Yg': "Sc 19°20'", 'Gk': "Sg 20°20'",
      'Md': "Cp 1°30'", 'BL': "Sc 6°34'", 'HL': "Cn 6°25'", 'GL': "Cn 5°58'", 'VL': "Cn 3°40'"}),
]


def _fmt(v):
    return f"{SIGNS[v[0]]} {int(v[1])}°{int(v[1] % 1 * 60):02d}'"


def _elements(case):
    _, (y, m, d, h, mi), lat, lon, tz, _ = case
    jd = swe.julday(y, m, d, h + mi / 60)
    place = drik.Place('test', lat, lon, tz)
    return dict(charts.divisional_chart(jd, place, 1, exclude_non_planets=False))


def test_night_birth_upagrahas_and_special_lagnas():
    for case in CASES:
        el = _elements(case)
        got = {k: _fmt(el[k]) for k in case[-1]}
        assert got == case[-1], (case[0], {k: (got[k], v) for k, v in case[-1].items() if got[k] != v})


def test_sodhaya_pindas_does_not_modify_input():
    jd = swe.julday(2005, 1, 1, 4.75)
    pp = charts.divisional_chart(jd, drik.Place('test', 26.22983, 78.17337, 5.5), 1)
    h2p = utils.get_house_planet_list_from_planet_positions(pp)
    bav = ashtakavarga.get_ashtaka_varga(h2p)[0]
    before = copy.deepcopy(bav)
    ashtakavarga.sodhaya_pindas(bav, h2p)
    assert bav == before


if __name__ == '__main__':
    test_night_birth_upagrahas_and_special_lagnas()
    test_sodhaya_pindas_does_not_modify_input()
    print("all tests passed")
