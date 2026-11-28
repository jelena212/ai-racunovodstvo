import re
import pdfplumber
import pandas as pd
from pathlib import Path

redovi = []

for fajl in Path("fakture").glob("*.pdf"):
    with pdfplumber.open(fajl) as pdf:
        tekst = "\n".join(strana.extract_text() for strana in pdf.pages)

    broj = re.search(r"[A-Z]+-\d{4}-\d{3}", tekst)
    datumi = re.findall(r"\d{2}\.\d{2}\.\d{4}\.", tekst)
    pibovi = re.findall(r"PIB[^\d]*(\d{9})", tekst)
    iznos = re.search(r"UKUPNO RSD:\s*([\d.]+,\d{2})", tekst)

    red = {
        "Fajl": fajl.name,
        "Broj fakture": broj.group() if broj else None,
        "Datum": datumi[0] if datumi else None,
        "PIB dobavljača": pibovi[0] if pibovi else None,
        "Ukupno": float(iznos.group(1).replace(".", "").replace(",", ".")) if iznos else None,
    }
    redovi.append(red)
    print("Obrađeno:", fajl.name)

tabela = pd.DataFrame(redovi)
tabela.to_excel("fakture.xlsx", index=False)
print("Ukupno faktura:", len(redovi))