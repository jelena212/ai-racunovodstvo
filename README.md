# AI računovodstvo – automatsko čitanje faktura

Python skripta koja čita PDF fakture iz foldera i pravi Excel tabelu sa ključnim podacima.

## Šta radi
- Čita sve PDF fakture iz foldera `fakture`
- Izvlači broj fakture, datum izdavanja, PIB dobavljača i ukupan iznos
- Za svaku fakturu preuzima srednji kurs EUR (NBS) na dan izdavanja i računa iznos u evrima
- Upisuje sve u `fakture.xlsx`
- Fakture koje ne mogu da se pročitaju preskače i beleži u `greske.txt`
- ![Primer rezultata](excel.png)

## Kako se pokreće
```
python -m pip install pdfplumber pandas openpyxl requests
python citaj.py
```

## Ograničenja
- Skenirane fakture (PDF koji je samo slika) program prepoznaje i preskače, ali ne može da ih pročita. Rešenje je AI model koji čita slike.
- Prilagođeno jednom formatu fakture
- Za kurs je potrebna internet konekcija

## Sledeći koraci
- Čitanje skeniranih faktura pomoću AI-ja
- Automatska provera: osnovica + PDV = ukupno

## Šta sam naučila o API-jima

API je način komunikacije između softvera. Moj program šalje zahtev serveru i preuzima podatke koji su mi potrebni, u ovom slučaju srednji kurs evra na dan fakture. Tako ne moram ručno da tražim i prepisujem kurs za svaku fakturu, a nema ni grešaka pri prepisivanju.
