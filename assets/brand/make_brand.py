# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
# ruff: noqa: E501  (the translated strings of the pictures are long lines on purpose)
"""Draw the README pictures as code, in the five languages of the READMEs, light and dark.

Every number in a picture is read from ``output/results.json``, the sealed results file of this
package; none is typed here. The same numbers are anchored in the paper and checked by
``tests/test_numeros_do_paper.py``.

Claim map (no picture without a claim)
--------------------------------------
- ``banner-<lang>-{light,dark}.svg``: the title and the thesis. The headline number is the share of
  datasets in which the default gap stitching rejects a true null when the gap is next to a change
  of mayor, in the panel of 5,468 municipalities
  (``ado_escala.celulas.na_troca_N5468.taxa_pct``).
- ``cards-<lang>-{light,dark}.svg``: the same cell at three panel sizes (50, 1,000 and 5,468
  municipalities; ``ado_escala.celulas.na_troca_N*.taxa_pct``) and with the package's own
  `nostitch` option (``ado_juizes.celulas.na_troca_nostitch_N5468.taxa_pct``).

The English README uses the files without a language code; the other four (``pt-BR``, ``es``,
``it``, ``he``) have their own. Hebrew pictures are drawn mirrored, right to left. Text is converted
to outlines and the SVG hash salt is fixed, so the pictures look the same without any installed
font and do not change between runs. Bidirectional text needs matplotlib 3.11 or newer.

Inputs
------
- ``output/results.json`` (read only).

Outputs
-------
- Deterministic SVG files in ``assets/brand/``; one summary line is printed.

Usage
-----
    PYTHONDONTWRITEBYTECODE=1 python assets/brand/make_brand.py

Status
------
Presentation tooling for the READMEs; it is not an analysis, and no number is computed here that is
not already in the sealed results.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/rifle-gap-bias
"""

import json
import logging
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

REPO = "rifle-gap-bias"
ACCENT = ("#B42318", "#FF7B72")
SECOND = ("#0F766E", "#2DD4BF")
RESULTS = Path(__file__).resolve().parents[2] / "output" / "results.json"


def numbers(lang):
    """Read the numbers of the pictures from the sealed results file.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.

    Returns
    -------
    dict
        ``hero`` and ``sub`` for the banner and ``cards`` for the card row, formatted for ``lang``.
    """
    r = json.loads(RESULTS.read_text(encoding="utf-8"))
    cells = r["ado_escala"]["celulas"]
    cell = {n: cells[f"na_troca_N{n}"] for n in (50, 1000, 5468)}
    nostitch = r["ado_juizes"]["celulas"]["na_troca_nostitch_N5468"]

    def pct(c):
        """Format one cell: its rejection rate as text and as a bar length."""
        return {"value": localize(f"{c['taxa_pct']:.1f}", lang) + "%", "bar": c["taxa"]}

    return {
        "hero": pct(cell[5468]),
        "sub": {
            "n": localize(f"{cell[5468]['N']:,}", lang),
            "bases": cell[5468]["bases"],
            "rho": localize(f"{r['ado_escala']['rho']:.3f}", lang),
            "perm": localize(f"{r['escala_motor']['permutacoes']:,}", lang),
        },
        "cards": [pct(cell[50]), pct(cell[1000]), pct(cell[5468]), pct(nostitch)],
    }


def mark(c, t, x, y):
    """Draw the mark: a short series with one missing period next to a change of mayor.

    Parameters
    ----------
    c : Canvas
        Drawing surface.
    t : dict
        Theme colours.
    x, y : float
        Left end and height of the mark.
    """
    for i in range(9):
        px = x + 4 + i * 8
        if i == 4:
            c.dot(px, y, 2.4, fc="none", ec=t["accent"], lw=1.0)
        else:
            c.dot(px, y, 2.4, fc=t["muted"], ec="none")
    c.rect(x + 4 + 3.5 * 8 + 4, y - 9, 1.4, 18, fc=t["accent"], ec="none")


LANGS = {
    "en": {
        "dec": ".",
        "rtl": False,
        "kicker": "REPLICATION PACKAGE · RIFLE TEST, BERRY AND FOWLER",
        "title": ("Missing data at a change of mayor", "makes the test say the mayor matters"),
        "thesis": "Simulation, correlation {rho}, Python translation: a 5% test over-rejects in large panels.",
        "sub": "Panel of {n} municipalities · {bases} datasets per cell · {perm} permutations each",
        "hero": "of datasets reject a true null:\ngap next to a change of mayor,\ndefault stitching",
        "cards": (
            (
                "50 MUNICIPALITIES",
                "Gap next to a change of\nmayor, default stitching.\nNominal level: 5%.",
            ),
            ("1,000 MUNICIPALITIES", "The same gap and the same\ndefault, in a larger panel."),
            ("5,468 MUNICIPALITIES", "The same gap, in all the\nmunicipalities of the panel."),
            ("5,468, OPTION NOSTITCH", "Same gap, the package's own\noption nostitch."),
        ),
    },
    "pt-BR": {
        "dec": ",",
        "rtl": False,
        "kicker": "PACOTE DE REPLICAÇÃO · TESTE RIFLE, BERRY E FOWLER",
        "title": ("Dado faltando na troca de prefeito", "faz o teste dizer que o prefeito importa"),
        "thesis": "Simulação, correlação {rho}, tradução para Python: teste a 5% rejeita demais em painel grande.",
        "sub": "Painel de {n} municípios · {bases} bases por célula · {perm} permutações cada",
        "hero": "das bases rejeitam uma hipótese\nnula verdadeira: lacuna junto a\numa troca de prefeito, junção padrão",
        "cards": (
            (
                "50 MUNICÍPIOS",
                "Lacuna junto a uma troca de\nprefeito, junção padrão.\nNível nominal: 5%.",
            ),
            ("1.000 MUNICÍPIOS", "A mesma lacuna e o mesmo\npadrão, em um painel maior."),
            (
                "5.468 MUNICÍPIOS",
                "A mesma lacuna, em todos os\nmunicípios do painel.",
            ),
            ("5.468, OPÇÃO NOSTITCH", "A mesma lacuna, com a opção\nnostitch do próprio pacote."),
        ),
    },
    "es": {
        "dec": ",",
        "rtl": False,
        "kicker": "PAQUETE DE REPLICACIÓN · PRUEBA RIFLE, BERRY Y FOWLER",
        "title": (
            "Datos faltantes en el cambio de alcalde",
            "hacen decir a la prueba que él importa",
        ),
        "thesis": "Simulación, correlación {rho}, traducción a Python: una prueba al 5% rechaza de más en un panel grande.",
        "sub": "Panel de {n} municipios · {bases} bases por celda · {perm} permutaciones cada una",
        "hero": "de las bases rechazan una hipótesis\nnula verdadera: laguna junto a un cambio\nde alcalde, unión por defecto",
        "cards": (
            (
                "50 MUNICIPIOS",
                "Laguna junto a un cambio de\nalcalde, unión por defecto.\nNivel nominal: 5%.",
            ),
            (
                "1.000 MUNICIPIOS",
                "La misma laguna y el mismo\nvalor por defecto, en un panel mayor.",
            ),
            (
                "5.468 MUNICIPIOS",
                "La misma laguna, en todos\nlos municipios del panel.",
            ),
            (
                "5.468, OPCIÓN NOSTITCH",
                "La misma laguna, con la opción\nnostitch del propio paquete.",
            ),
        ),
    },
    "it": {
        "dec": ",",
        "rtl": False,
        "kicker": "PACCHETTO DI REPLICAZIONE · TEST RIFLE, BERRY E FOWLER",
        "title": ("Dati mancanti al cambio di sindaco", "fanno dire al test che il sindaco conta"),
        "thesis": "Simulazione, correlazione {rho}, traduzione in Python: un test al 5% rifiuta troppo in panel ampi.",
        "sub": "Panel di {n} comuni · {bases} basi per cella · {perm} permutazioni ciascuna",
        "hero": "delle basi rifiuta un'ipotesi nulla\nvera: lacuna accanto a un cambio\ndi sindaco, unione predefinita",
        "cards": (
            (
                "50 COMUNI",
                "Lacuna accanto a un cambio di\nsindaco, unione predefinita.\nLivello nominale: 5%.",
            ),
            ("1.000 COMUNI", "La stessa lacuna e la stessa\nimpostazione, in un panel più grande."),
            (
                "5.468 COMUNI",
                "La stessa lacuna, in tutti\ni comuni del panel.",
            ),
            ("5.468, OPZIONE NOSTITCH", "La stessa lacuna, con l'opzione\nnostitch del pacchetto."),
        ),
    },
    "he": {
        "dec": ".",
        "rtl": True,
        "kicker": "חבילת שחזור · מבחן RIFLE, ברי ופאולר",
        "title": ("נתונים חסרים בהחלפת ראש עיר", "גורמים למבחן לומר שראש העיר משנה"),
        "thesis": "סימולציה, מתאם {rho}, תרגום ל-Python: מבחן ברמה של 5% דוחה יתר על המידה בפאנל גדול.",
        "sub": "פאנל של {n} רשויות · {bases} מערכי נתונים בכל תא · {perm} תמורות בכל אחד",
        "hero": "ממערכי הנתונים דוחים השערת אפס נכונה:\nפער לצד החלפת ראש עיר,\nתפירה כברירת מחדל",
        "cards": (
            ("50 רשויות", "פער לצד החלפת ראש עיר,\nתפירה כברירת מחדל.\nרמה נומינלית: 5%."),
            ("1,000 רשויות", "אותו פער ואותה ברירת מחדל,\nבפאנל גדול יותר."),
            ("5,468 רשויות", "אותו פער, בכל הרשויות\nשל הפאנל."),
            ("5,468, האפשרות NOSTITCH", "אותו פער, עם האפשרות\nnostitch של החבילה עצמה."),
        ),
    },
}


# ---------------------------------------------------------------------------------------------
# Drawing engine (shared by the repositories; the content above it is the only difference)
# ---------------------------------------------------------------------------------------------
OUT = Path(__file__).resolve().parent


def themes():
    """Return the light and dark colour sets, built from the accent colours of this repository.

    Returns
    -------
    dict
        Theme name -> colours.
    """
    base = {
        "light": {
            "bg": "#F6F8FA",
            "ink": "#0B1B2B",
            "muted": "#5B6B7B",
            "line": "#D8DEE4",
            "card": "#FFFFFF",
        },
        "dark": {
            "bg": "#0D1117",
            "ink": "#E6EDF3",
            "muted": "#9BA7B4",
            "line": "#30363D",
            "card": "#161B22",
        },
    }
    for i, name in enumerate(("light", "dark")):
        base[name]["accent"] = ACCENT[i]
        base[name]["second"] = SECOND[i]
    return base


def setup():
    """Fix the backend, the font list and the SVG hash salt, so the output does not vary."""
    matplotlib.use("Agg")
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    fonts = globals().get("FONTS", ["DejaVu Sans"])
    plt.rcParams.update({"font.family": fonts, "svg.fonttype": "path", "svg.hashsalt": REPO})


def localize(value, lang):
    """Write a number in the format of one language.

    Parameters
    ----------
    value : str
        The number as English writes it (``,`` for thousands, ``.`` for decimals).
    lang : str
        Language key of ``LANGS``.

    Returns
    -------
    str
        The same number with the separators of ``lang``.
    """
    if LANGS[lang]["dec"] == ".":
        return value
    return value.translate(str.maketrans({",": ".", ".": ","}))


class Canvas:
    """A figure whose axes span the whole canvas in points, drawn from the left or the right.

    With ``rtl`` true every x coordinate is mirrored and the horizontal alignment flips, so one
    layout serves Hebrew too.

    Parameters
    ----------
    width, height : int
        Canvas size in points (one unit is one point, so font sizes share the scale).
    color : str
        Background colour.
    rtl : bool
        Draw mirrored, right to left.
    """

    def __init__(self, width, height, color, rtl=False):
        """Create the figure and its full-canvas axes (see the class docstring)."""
        self.fig = plt.figure(figsize=(width / 72, height / 72), facecolor=color)
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        self.ax.set_xlim(0, width)
        self.ax.set_ylim(0, height)
        self.ax.axis("off")
        self.width, self.rtl = width, rtl

    def _x(self, x, w=0):
        """Return the left edge of a box that starts at ``x`` in the left-to-right layout."""
        return self.width - x - w if self.rtl else x

    def box(self, x, y, w, h, radius, **kw):
        """Draw a rounded rectangle, mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Lower-left corner in the left-to-right layout.
        w, h : float
            Width and height.
        radius : float
            Corner radius.
        **kw
            Passed to ``FancyBboxPatch``.
        """
        style = f"round,pad=0,rounding_size={radius}"
        self.ax.add_patch(FancyBboxPatch((self._x(x, w), y), w, h, boxstyle=style, **kw))

    def rect(self, x, y, w, h, **kw):
        """Draw a plain rectangle, mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Lower-left corner in the left-to-right layout.
        w, h : float
            Width and height.
        **kw
            Passed to ``Rectangle``.
        """
        self.ax.add_patch(Rectangle((self._x(x, w), y), w, h, **kw))

    def dot(self, x, y, r, **kw):
        """Draw a circle centred at (x, y), mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Centre in the left-to-right layout.
        r : float
            Radius.
        **kw
            Passed to ``Circle``.
        """
        self.ax.add_patch(Circle((self._x(x), y), r, **kw))

    def text(self, x, y, s, maxw=None, ha="left", **kw):
        """Write ``s`` at (x, y); shrink the font if it is wider than ``maxw`` points.

        Parameters
        ----------
        x, y : float
            Anchor point in the left-to-right layout.
        s : str
            Text.
        maxw : float, optional
            Maximum width in points; translations differ in length and must not overflow.
        ha : str
            Horizontal alignment (``left``, ``right`` or ``center``), flipped when ``rtl``.
        **kw
            Passed to ``Axes.text``.
        """
        if self.rtl:
            x, ha = self.width - x, {"left": "right", "right": "left"}.get(ha, ha)
            # A line that starts with a Latin word would be laid out from left to right.
            s = "\n".join("\u200f" + line for line in s.split("\n"))
        t = self.ax.text(x, y, s, ha=ha, **kw)
        if maxw:
            width = t.get_window_extent(self.fig.canvas.get_renderer()).width * 72 / self.fig.dpi
            if width > maxw:
                factor = maxw / width * 0.98
                t.set_fontsize(t.get_fontsize() * factor)
                if factor < 0.9:
                    print(f"warning: text shrunk to {factor:.0%}: {s!r}")

    def save(self, path, color):
        """Write the SVG with no date in its metadata and close the figure.

        Parameters
        ----------
        path : pathlib.Path
            Output file.
        color : str
            Background colour.
        """
        self.fig.savefig(path, facecolor=color, metadata={"Date": None})
        plt.close(self.fig)


def stem(piece, lang, theme):
    """Name one brand picture: English keeps ``<piece>-<theme>.svg``, the others add the language.

    Parameters
    ----------
    piece : str
        ``banner`` or ``cards``.
    lang : str
        Language key of ``LANGS``.
    theme : str
        ``light`` or ``dark``.

    Returns
    -------
    pathlib.Path
        The output path.
    """
    return OUT / (f"{piece}-{theme}.svg" if lang == "en" else f"{piece}-{lang}-{theme}.svg")


def banner(lang, theme, t, nums):
    """Draw the README banner: kicker, two-line title, thesis, subtitle and one headline number.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.
    theme : str
        Theme name, used in the file name.
    t : dict
        Theme colours.
    nums : dict
        Output of ``numbers()``.
    """
    L = LANGS[lang]
    c = Canvas(1280, 320, t["bg"], L["rtl"])
    c.rect(0, 312, 1280, 8, fc=t["accent"], ec="none")
    mark(c, t, 64, 268)
    c.text(150, 266, L["kicker"], maxw=700, color=t["muted"], fontsize=13, va="center")
    hero = nums.get("hero")
    wide = 820 if hero else 1150
    bold = {"color": t["ink"], "fontsize": 40, "fontweight": "bold"}
    c.text(64, 206, L["title"][0], maxw=wide, **bold)
    c.text(64, 150, L["title"][1], maxw=wide, **bold)
    c.text(64, 92, L["thesis"].format(**nums["sub"]), maxw=wide, color=t["accent"], fontsize=17)
    c.text(64, 52, L["sub"].format(**nums["sub"]), maxw=wide, color=t["muted"], fontsize=13)
    if hero:
        c.box(930, 52, 286, 216, 10, fc=t["card"], ec=t["line"], lw=1)
        c.text(954, 196, hero["value"], maxw=240, color=t["accent"], fontsize=54, fontweight="bold")
        c.text(954, 150, L["hero"], maxw=240, color=t["ink"], fontsize=14, va="top")
        if hero.get("bar") is not None:
            c.box(954, 72, 238, 14, 4, fc=t["line"], ec="none")
            c.box(954, 72, max(238 * hero["bar"], 8), 14, 4, fc=t["accent"], ec="none")
    c.save(stem("banner", lang, theme), t["bg"])


def cards(lang, theme, t, nums):
    """Draw the row of finding cards: a number, what it counts and a short reading.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.
    theme : str
        Theme name, used in the file name.
    t : dict
        Theme colours.
    nums : dict
        Output of ``numbers()``.
    """
    L = LANGS[lang]
    n = len(L["cards"])
    gap, margin = 20, 30
    w = (1280 - 2 * margin - gap * (n - 1)) / n
    c = Canvas(1280, 300, t["bg"], L["rtl"])
    for i, ((label, note), card) in enumerate(zip(L["cards"], nums["cards"], strict=True)):
        x = margin + i * (w + gap)
        c.box(x, 24, w, 252, 10, fc=t["card"], ec=t["line"], lw=1)
        c.rect(x + 22, 246, 36, 4, fc=t["accent"] if i % 2 == 0 else t["second"], ec="none")
        c.text(x + 22, 222, label, maxw=w - 44, color=t["muted"], fontsize=12, va="center")
        c.text(
            x + 22, 160, card["value"], maxw=w - 44, color=t["ink"], fontsize=46, fontweight="bold"
        )
        if card.get("bar") is not None:
            c.box(x + 22, 128, w - 44, 10, 3, fc=t["line"], ec="none")
            c.box(x + 22, 128, max((w - 44) * card["bar"], 6), 10, 3, fc=t["accent"], ec="none")
        note = note.format(**card.get("fmt", {}))
        c.text(
            x + 22, 108, note, maxw=w - 44, color=t["ink"], fontsize=13, va="top", linespacing=1.4
        )
    c.save(stem("cards", lang, theme), t["bg"])


def main():
    """Draw every banner and every card row, in every language, light and dark."""
    setup()
    nums_by_lang = {lang: numbers(lang) for lang in LANGS}
    for lang in LANGS:
        for theme, t in themes().items():
            banner(lang, theme, t, nums_by_lang[lang])
            if globals().get("CARDS", True):
                cards(lang, theme, t, nums_by_lang[lang])
    write_sheet = globals().get("sheet")
    if write_sheet:
        write_sheet()
    per_language = 4 if globals().get("CARDS", True) else 2
    print(f"drew {len(LANGS) * per_language} pictures in {OUT}")


if __name__ == "__main__":
    main()
