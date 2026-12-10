import re
import pdfplumber
import pandas as pd
import requests
from pathlib import Path


def kurs_na_dan(datum):
    dan, mesec, godina = datum.strip(".").split(".")
    adresa = f"https://kurs.resenje.org/api/v1/currencies/eur/rates/{godina}-{mesec}-{dan}"
    return requests.get(adresa).json()["exchange_middle"]


def obradi_fakturu(fajl):
    with pdfplumber.open(fajl) as pdf:
        tekst = "\n".join(strana.extract_text() for strana in pdf.pages)

    if not tekst.strip():
        raise ValueError("Nema teksta - verovatno skenirana slika")

    broj = re.search(r"[A-Z]+-\d{4}-\d{3}", tekst)
    datumi = re.findall(r"\d{2}\.\d{2}\.\d{4}\.", tekst)
    pibovi = re.findall(r"PIB[^\d]*(\d{9})", tekst)
    iznos = re.search(r"UKUPNO RSD:\s*([\d.]+,\d{2})", tekst)

    ukupno = float(iznos.group(1).replace(".", "").replace(",", ".")) if iznos else None
    kurs = kurs_na_dan(datumi[0]) if datumi else None

    return {
        "Fajl": fajl.name,
        "Broj fakture": broj.group() if broj else None,
        "Datum": datumi[0] if datumi else None,
        "PIB dobavljača": pibovi[0] if pibovi else None,
        "Ukupno": ukupno,
        "Kurs EUR": kurs,
        "Ukupno EUR": round(ukupno / kurs, 2) if ukupno and kurs else None,
        "Status": "OK",
    }


redovi = []

for fajl in Path("fakture").glob("*.pdf"):
    try:
        red = obradi_fakturu(fajl)
        print("Obrađeno:", fajl.name)
    except Exception as greska:
        red = {"Fajl": fajl.name, "Status": f"GREŠKA: {greska}"}
        print("Preskočeno:", fajl.name, "-", greska)
    redovi.append(red)

tabela = pd.DataFrame(redovi)
tabela.to_excel("fakture.xlsx", index=False)
print("Ukupno faktura:", len(redovi))

neuspele = [r for r in redovi if r["Status"] != "OK"]
with open("greske.txt", "w", encoding="utf-8") as log:
    for r in neuspele:
        log.write(f"{r['Fajl']}: {r['Status']}\n")
print("Neuspelih:", len(neuspele), "- pogledaj greske.txt")