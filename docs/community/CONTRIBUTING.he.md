<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# איך לתרום

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה על ההתעניינות. זהו מאגר מחקר שהמספרים שפורסמו בו חתומים בחותם, ולכן כמה כללים שונים מאלה של פרויקט רגיל.

## הכנה

```bash
pip install -r requirements.lock   # Python 3.12 only: the sealed run depends on numpy 2.5.4 and scipy 1.18.1
pip install ruff interrogate   # only for the lint step of the gate
```

## שער האיכות

כל שינוי חייב לעבור בהצלחה את כל הבדיקות הבאות (אלו הבדיקות שמערכת ה־CI מריצה):

```bash
python scripts/verify_chain.py && \
python run_all.py && \
ruff format --check . && ruff check . && \
interrogate .
```

## כללים

1. **כל מספר שפורסם מאומת באמצעות בדיקה.** אם מספר משתנה, שנו את הבדיקה והסבירו את הסיבה ב-pull request. פונקציונליות חדשה (סקריפט, שלב, איור) מגיעה עם בדיקה ב-`tests/`, שנוספה באותו pull request; ה-CI מריץ את הסוויטה בכל pull request.
2. **לעולם אל תערכו קובץ קפוא.** קפואים: `data/PREREGISTRATION.md`, `data/congelado/`, `data/origem/`, `data/mandatos.csv`, `data/mascara_indice.csv`, `data/parametros.json`, `output/`, `docs/paper/`, `runs/`, `requirements.lock`, `code/`, `scripts/`, `tests/`, `stata/`, `run_all.py`, `configs/stages.json`. יש לפרסם כל תיקון בהודעת תיקון מתוארכת (erratum) או בגרסה חדשה, בלי לשנות את המקור.
3. **בדקו את החותם לפני השינוי ואחריו** באמצעות `python scripts/verify_chain.py` (קוד היציאה הוא מספר אי־ההתאמות; הוא חייב להישאר 0). קבצים תחת החותם: 70, רשומים ב-`runs/20261107T213017Z/manifest.json`. תחת החותם: `data/PREREGISTRATION.md`, `data/congelado/`, `data/origem/`, `data/mandatos.csv`, `data/mascara_indice.csv`, `data/parametros.json`, `docs/paper/`, `requirements.lock`, `code/`, `scripts/`, `tests/`, `stata/`, `run_all.py`, `configs/stages.json`. קפואים לפי כלל זה בלבד, ולכן שינוי בהם לא יגרום לכישלון הבדיקה: `output/` (קבצים חתומים: 5 מתוך 29), `runs/` (קבצים חתומים: 0 מתוך 2); התיקייה `.github/` וקובצי הקהילה נמצאים מחוץ לו; אם קובץ חתום חייב להשתנות, ציינו זאת ב-pull request, כי הדבר מחייב חותם חדש וגרסה חדשה.
4. **אין מידע פרטי.** אין נתיבים אישיים, אסימונים (tokens) או כתובות דוא"ל פרטיות; החריג היחיד הוא המטא-נתונים הציבוריים של המחבר.

## מה מתקבל בברכה

אפשר לפתוח issue ציבורי בנוגע לפקודה מהתיעוד שנכשלת, לבדיקת שלמות שנכשלת בעותק שלא שונה, למספר שפורסם ואינו תואם לפלט שלו, לבעיית תלויות או למחלוקת מדעית או עריכתית.

## Pull requests

תארו במספר שורות מה השתנה ומדוע. שמרו על commits קטנים; הודעות ה-commit באנגלית, בציווי, עם כותרת של 50 תווים לכל היותר. שינויים מגיעים ל-`main` רק דרך pull request שעובר את בדיקות ה-CI.

עצם הגשת התרומה מהווה הסכמה לכך שהקוד יופץ ברישיון Apache-2.0 והטקסט והנתונים ברישיון CC-BY-4.0, כמפורט ב־`NOTICE`.

## אבטחה

דווחו על פגיעויות באופן פרטי; ראו `SECURITY.md`.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).
