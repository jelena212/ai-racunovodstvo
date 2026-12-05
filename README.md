# AI računovodstvo – automatsko čitanje faktura

Python skripta koja čita PDF fakture iz foldera i pravi Excel tabelu sa ključnim podacima.

## Šta radi
- Čita sve PDF fakture iz foldera `fakture`
- Izvlači broj fakture, datum izdavanja, PIB dobavljača i ukupan iznos
- Upisuje sve u `fakture.xlsx`
- Fakture koje ne mogu da se pročitaju preskače i beleži u `greske.txt`
- Za svaku fakturu preuzima srednji kurs EUR (NBS) na dan izdavanja i računa iznos u evrima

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
## Šta sam naučila o API-jima

API je način komunikacije između softvera. Moj program šalje zahtev serveru i preuzima podatke koji su mi potrebni, u ovom slučaju srednji kurs evra na dan fakture. Tako ne moram ručno da tražim i prepisujem kurs za svaku fakturu, a nema ni grešaka pri prepisivanju.
## What I learned about APIs

An API is a way for software to communicate. My program sends a request to a server and retrieves the data I need, in this case the EUR middle exchange rate on the invoice date. This way I don't have to look up and copy the rate manually for each invoice, and there are no copying errors.
