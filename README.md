# AI računovodstvo – automatsko čitanje faktura

Python skripta koja čita PDF fakture iz foldera i pravi Excel tabelu sa ključnim podacima.

## Šta radi
- Čita sve PDF fakture iz foldera `fakture`
- Izvlači broj fakture, datum izdavanja, PIB dobavljača i ukupan iznos
- Upisuje sve u `fakture.xlsx`
- Fakture koje ne mogu da se pročitaju preskače i beleži u `greske.txt`

## Kako se pokreće
```
python -m pip install pdfplumber pandas openpyxl
python citaj.py
```

## Ograničenja
- Radi samo sa digitalnim PDF-ovima (ne sa skeniranim)
- Prilagođeno jednom formatu fakture

## Sledeći koraci
- Čitanje skeniranih faktura pomoću AI-ja
- Automatska provera: osnovica + PDV = ukupno
