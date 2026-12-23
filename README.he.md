<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-he-light.svg">
  <img src="assets/brand/banner-he-dark.svg" width="100%" alt="נתונים חסרים בהחלפת ראש עיר גורמים למבחן לומר שראש העיר משנה: 89.4% ממערכי הנתונים המדומים דוחים השערת אפס נכונה ברמה של 5%, עם מתאם סדרתי של 0.217, בפאנל של 5,468 רשויות מקומיות">
</picture>

# האם ראש העיר משפר את העיר מעבר למקרה? נתון חסר בחילופי ראש העיר גורם למבחן לומר כן

**בנתונים מדומים שבהם לאף ראש עיר אין השפעה, תקופה חסרה אחת סמוך לחילופי ראש עיר בכל רשות מקומית בפאנל גדול גורמת
למבחן ההסקה באמצעות רנדומיזציה לאפקטים של מנהיג (RIFLE) של ברי ופאולר (Berry and Fowler) לדחות הרבה יותר מ-5%
הנומינליים, תחת מתאם סדרתי ובהגדרות ברירת המחדל של החבילה.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24044367.svg)](https://doi.org/10.5281/zenodo.24044367)
![License: Apache-2.0 (code)](https://img.shields.io/badge/code-Apache--2.0-blue)
![License: CC BY 4.0 (text and figures)](https://img.shields.io/badge/text%20%26%20figures-CC%20BY%204.0-lightgrey)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![Reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-green)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18553/badge)](https://www.bestpractices.dev/projects/18553)

</div>

<div dir="rtl">

> [!IMPORTANT]
> **ממצא.** בנתונים מדומים ללא אפקט של ראש העיר ועם מתאם סדרתי של 0.217, המבחן ברמה של 5% דחה את השערת האפס הנכונה
> ב-**89.4%** ממערכי הנתונים כאשר לכל רשות מקומית חסרה תקופה אחת סמוך לחילופי ראש עיר, בפאנל של 5,468 רשויות מקומיות בברזיל. עם תוצאה
> מדומה ודפוס הנתונים החסרים של מדד אמיתי, ב-1,854 הרשויות המקומיות שיש בהן פער בתוך הסדרה, הוא דחה ב-**34.8%**.
> האפשרות `nostitch` של החבילה עצמה הורידה את שני המקרים אל מתחת ל-5%. הכול נמדד בתרגום של החבילה ל-Python, שטרם הושווה
> לחבילה הרשמית ב-Stata.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-he-light.svg">
  <img src="assets/brand/cards-he-dark.svg" width="100%" alt="שיעור מערכי הנתונים המדומים הדוחים השערת אפס נכונה ברמה של 5%, עם מתאם סדרתי של 0.217, כשהפער לצד החלפת ראש עיר: 6.8% עם 50 רשויות מקומיות, 35.2% עם 1,000, 89.4% עם 5,468; עם האפשרות nostitch, 1.2%">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/verify-light.gif">
  <img src="assets/demo/verify-dark.gif" width="100%" alt="מסוף: scripts/verify_chain.py מדפיס CHAIN INTACT עם ראש השרשרת, ואחר כך 447 מתוך 500 מאגרים דוחים השערת אפס נכונה (89.4%)">
</picture></p>
<p align="center"><sub>הקלטת מסוף: שרשרת הגיבוב מאומתת ללא חיבור לרשת, והמספר המרכזי נקרא מקובץ התוצאות החתום (<code>assets/demo/verify-*.tape</code>, הוקלט עם vhs; הטקסט במסוף באנגלית).</sub></p>

## המאמר

| שפה | PDF | DOCX |
|---|---|---|
| פורטוגזית (ברזיל), המקור | [`paper-final.pdf`](docs/paper/paper-final.pdf) | [`paper-final.docx`](docs/paper/paper-final.docx) |
| אנגלית, תרגום | [`paper-final-en.pdf`](docs/paper/paper-final-en.pdf) | [`paper-final-en.docx`](docs/paper/paper-final-en.docx) |
| ספרדית, תרגום | [`paper-final-es.pdf`](docs/paper/paper-final-es.pdf) | [`paper-final-es.docx`](docs/paper/paper-final-es.docx) |
| איטלקית, תרגום | [`paper-final-it.pdf`](docs/paper/paper-final-it.pdf) | [`paper-final-it.docx`](docs/paper/paper-final-it.docx) |

לכל מהדורה האיורים וטבלה 1 בשפתה שלה. קוראי עברית מופנים למהדורה האנגלית.

## מה תורמת עבודה זו

1. **גודל הבעיה** על מבנה הכהונות האמיתי של פאנל גדול, בתרגום של נתיב ברירת המחדל של הקוד הרשמי: כשהפער סמוך
   לחילופי ראש עיר, מ-6.8% עם 50 רשויות מקומיות (רווח של 95% בין 4.75 ל-9.37, הכולל את 5%) ועד 89.4% עם 5,468.
2. **הדוגמאות להיפוך סימן**: אותו פער קצר מיטיב עם ההתאמה האמיתית כאשר הוא מפריד בין מנהיגים שונים שאינם חוזרים,
   ועשוי לדחוף את המבחן לצד השמרני בתוך כהונה או כאשר המנהיג חוזר (סעיף 3.2, עם מנייה מדויקת).
3. **איך להחליט מתי להשתמש ב-`nostitch`**, שמחברי החבילה כבר מספקים: למדוד את גודל המבחן תחת השערת האפס עם המבנה האמיתי
   של כהונות ופערים. מיקום הפער והמתאם העצמי של השאריות עוזרים לחשוד בבעיה, אך אינם מספיקים לבדם.

## במבט חטוף

| פריט | ערך |
|---|---|
| המבחן הנחקר | RIFLE (Berry & Fowler, 2021), חבילת Stata `rifle` (SSC S458461), נתיב ברירת המחדל |
| מבנה | כהונות אמיתיות של 5,468 רשויות מקומיות, עשר מחציות כהונה מ-2005 עד 2024 (מתוך 5,568: אלה שיש להן ראש עיר בכל עשר התקופות ולפחות שני ראשי ערים) |
| משתנה תוצאה | סינתטי: AR(1) גאוסיאני, ρ = 0.217 (מכויל על המדד של מחקר המקור; המתאם העצמי שנמדד במדד היה 0.084, לפני תיקון ההטיה) |
| רמה נומינלית | 5%: מבחן בגודל הנכון דוחה השערת אפס נכונה ב-5% ממערכי הנתונים |
| תאים | 500 מערכי נתונים ו-1,000 פרמוטציות לכל אחד; רווחים מדויקים של Clopper-Pearson |

## התחלה מהירה

</div>

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.lock
.venv/bin/python run_all.py              # light path: minutes
.venv/bin/python run_all.py --completo   # re-runs the simulations: hours of CPU
```

<div dir="rtl">

פלט צפוי של הנתיב הקל (ה-`chain_head` הוא זה של הריצה החתומה ב-`runs/`):

</div>

```text
[PASS] CHAIN INTACT — chain_head <hex> (<run_id>)
... passed
[OK] .../output/results.json (21 fontes conferidas)
[PASS] figuras, tabelas, numeros ancorados e locales — tudo bate
[PASS] replicação concluída; cadeia íntegra
```

<div dir="rtl">

## תוצאות

| תא (תרגום ל-Python, שלא הושווה ל-Stata) | 50 רשויות מקומיות | 1,000 | 5,468 |
|---|---|---|---|
| פער סמוך לחילופי ראש עיר, תפור | 6.8% | 35.2% | 89.4% |
| פער בתקופה 9, תפור | 8.2% | 26.2% | 76.6% |
| פער פנימי אקראי, תפור | 7.8% | 14.4% | 34.6% |
| פער סמוך לחילופי ראש עיר, `nostitch` | — | — | 1.2% |
| פער בתקופה 9, `nostitch` | — | 4.6% | 1.6% |
| פער אקראי, שני ראשי ערים או יותר בכל מקטע, `nostitch` | — | 6.2% (869 רשויות מקומיות) | — |
| ללא פער | — | 2.2% | 0.2% |

בכל התאים שלמעלה המתאם הסדרתי הוא 0.217. בלעדיו, הפער בתקופה 9 נותן 6.4% עם 1,000 רשויות מקומיות (רווח של 95% בין 4.42
ל-8.92), תואם ל-5%. עם דפוס הנתונים החסרים של המדד במחקר המקור, ב-1,854 הרשויות המקומיות שיש בהן פער פנימי, התפירה
נותנת 34.8% ו-`nostitch` נותנת 3.6%. בפאנל המלא `nostitch` שמרנית: היא דוחה פחות מ-5%, אם כי יותר מ-0.2% ללא פער.

![איור 2](output/figures/fig2_escala.en.png)

טבלה 1 המלאה, עם המספר האפקטיבי של רשויות מקומיות ושל תצפיות בכל תא, נמצאת
ב-[`output/tables/tab1_celulas.en.md`](output/tables/tab1_celulas.en.md).

## מה נטען ומה לא נטען

| נטען | לא נטען |
|---|---|
| תפירת ברירת המחדל מנפחת את גודל המבחן כאשר הפער מפריד בין ראשי ערים שונים, תחת מתאם סדרתי, ויותר מכך בפאנלים הגדולים שנבדקו | שתוצאה כלשהי שפרסמו ברי ופאולר שגויה |
| `nostitch` מבטלת את הניפוח הזה בתאים שנבדקו, עם עוצמה דומה לזו של תא הביקורת היכן שנמדדה | ש-`nostitch` היא ערובה אוניברסלית, או שהיא משמרת את העוצמה בכל מיקום של הפער |
| שיעורים אלה תקפים לתרגום ל-Python של נתיב ברירת המחדל של החבילה | שהחבילה הרשמית ב-Stata הורצה: סקריפט ההשוואה בתיקייה `stata/` לא נבדק |
| בתפירת ברירת המחדל, בשלושת דפוסי הפער שנבדקו, שיעור הדחייה גבוה יותר עם 1,000 רשויות מקומיות מאשר עם 50, וגבוה עוד יותר עם 5,468 | שהקשר הזה מבודד מהרכב הפאנל |

**מוקפא, לא מורץ מחדש כאן:** מנוע הסימולציה של מחקר המקור עצמו, הפיילוט הישן והניתוח של הנתונים האמיתיים (הם
תלויים בנתונים עם מזהים אישיים). ראו [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## שלמות

`configs/stages.json` מגדיר שרשרת מרקל מדורגת (סביבה, רישום מוקדם, נתונים, שרשראות מקור, קוד, פלטים מוקפאים,
תוצאות, טבלאות, מאמר). `scripts/build_run.py` חותם ריצה ב-`runs/<UTC>/manifest.json` עם `checksums.sha256`;
`python scripts/verify_chain.py` מחשב הכול מחדש מהדיסק ויוצא עם מספר אי-ההתאמות (0 = שלמה).

## שפת הקבצים

ה-README הראשי (`README.md`), `REPRODUCIBILITY.md`, `docs/algorithm.md` והמטא-נתונים כתובים באנגלית, עם קובצי
README בארבע שפות נוספות. הערות הקוד, שמות הבדיקות, הודעות הסקריפטים, הרישום המוקדם (מסמך מתוארך), הפלטים
המוקפאים ושרשראות הגיבוב של המקור כתובים בפורטוגזית ונשארים כפי שנרשמו: תרגומם היה משכתב ראיות חתומות.

## מבנה התיקיות

</div>

```text
code/            rifle.ado port, anonymized panel, Python-translation simulations, results assembly
data/            mandatos.csv (anonymized tenures), mascara_indice.csv, parametros.json,
                 PREREGISTRATION.md, numeros_publicados.json (every anchored number of the paper, per edition)
data/congelado/  21 outputs of the origin study with pinned sha256
data/origem/     hash chains of the origin study (pilot, analysis, preregistration)
docs/paper/      the paper in four editions (PDF and DOCX)
assets/         README pictures drawn by code (brand/) and terminal recordings (demo/); outside the seal
docs/            algorithm.md (formal specification of the test and the mechanism) and the log of the
                 full run (byte-for-byte equality)
locales/         figure and table labels in pt-BR, en, es and it
output/          results.json, figures (PNG and SVG) and Table 1, in four languages
runs/            the sealed run (manifest.json + checksums.sha256)
scripts/         figures, table, number verifier, provenance chain
stata/           rifle_celulas.do (comparison with the official package; untested)
tests/           tests that lock the published numbers
```

<div dir="rtl">

## מחבר

**Carlos Ulisses Flores** — Codex Hash Research Laboratory, Codex Hash Ltda., ברזיל

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue)](http://lattes.cnpq.br/6905246706890561)

[דף הפרויקט](https://ulissesflores.com/he/repositorios/rifle-gap-bias)

## ציטוט

DOI מושגי (כל הגרסאות, מפנה תמיד לאחרונה): [10.5281/zenodo.24044367](https://doi.org/10.5281/zenodo.24044367). לכל release יש גם DOI משלו
לגרסה, המופיע ברשומת Zenodo. ראו [`CITATION.cff`](CITATION.cff).

</div>

```bibtex
@software{flores_2026_rifle_gap_bias,
  author    = {Flores, Carlos Ulisses},
  title     = {Does a mayor improve a city beyond chance? Missing data at a change of mayor makes the test say yes: Replication package},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24044367},
  url       = {https://github.com/ulissesflores/rifle-gap-bias}
}
```

<div dir="rtl">

## רישיון

קוד תחת Apache-2.0; טקסט המאמר והאיורים תחת CC BY 4.0. ראו [`NOTICE`](NOTICE).

## מקורות עוגן

- Berry, C. R., & Fowler, A. (2021). Leadership or luck? Randomization inference for leader effects in politics,
  business, and sports. *Science Advances*, 7(4), eabe3404. https://doi.org/10.1126/sciadv.abe3404
- Berry, C. R., & Fowler, A. (2018). *RIFLE: Stata module to perform randomization inference for leader effects*
  (SSC S458461). https://ideas.repec.org/c/boc/bocode/s458461.html

</div>
