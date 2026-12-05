import json
import pdfplumber
import anthropic
from pathlib import Path

klijent = anthropic.Anthropic()

# 1. ALATI: obične Python funkcije
def lista_faktura():
    return [f.name for f in Path("fakture").glob("*.pdf")]

def procitaj_fakturu(ime):
    with pdfplumber.open(Path("fakture") / ime) as pdf:
        return "\n".join(s.extract_text() or "" for s in pdf.pages)

# 2. OPIS ALATA: da AI zna šta postoji i kako se koristi
alati = [
    {"name": "lista_faktura",
     "description": "Vraća imena svih PDF faktura u folderu.",
     "input_schema": {"type": "object", "properties": {}}},
    {"name": "procitaj_fakturu",
     "description": "Vraća ceo tekst jedne fakture.",
     "input_schema": {"type": "object",
                      "properties": {"ime": {"type": "string", "description": "Ime PDF fajla"}},
                      "required": ["ime"]}},
]

def izvrsi(ime_alata, ulaz):
    if ime_alata == "lista_faktura":
        return json.dumps(lista_faktura())
    if ime_alata == "procitaj_fakturu":
        return procitaj_fakturu(ulaz["ime"])

pitanje = input("Pitaj agenta: ")
poruke = [{"role": "user", "content": pitanje}]

# 3. PETLJA: najviše 20 koraka, da ne potroši previše
for korak in range(20):
    odgovor = klijent.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        tools=alati,
        messages=poruke,
    )
    poruke.append({"role": "assistant", "content": odgovor.content})

    if odgovor.stop_reason != "tool_use":
        for deo in odgovor.content:
            if deo.type == "text":
                print("\nAgent:", deo.text)
        break

    rezultati = []
    for deo in odgovor.content:
        if deo.type == "tool_use":
            print(f"  [agent koristi: {deo.name} {deo.input}]")
            rezultati.append({
                "type": "tool_result",
                "tool_use_id": deo.id,
                "content": izvrsi(deo.name, deo.input),
            })
    poruke.append({"role": "user", "content": rezultati})