import requests

adresa = "https://kurs.resenje.org/api/v1/currencies/eur/rates/today"
odgovor = requests.get(adresa)

podaci = odgovor.json()
print(podaci)

kurs = podaci["exchange_middle"]
print("Srednji kurs EUR danas:", kurs)