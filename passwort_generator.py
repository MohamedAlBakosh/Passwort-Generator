import random
import string
import pyperclip

def passwort_generieren(laenge: int, sonderzeichen: bool) -> str:
    zeichen = string.ascii_letters + string.digits
    if sonderzeichen:
        zeichen += string.punctuation
    return ''.join(random.choice(zeichen) for _ in range(laenge))

def passwort_starke(passwort: str) -> str:
    laenge = len(passwort)
    punkte = 0
    if laenge >= 12:
        punkte += 1
    if any(c.islower() for c in passwort):
        punkte += 1
    if any(c.isupper() for c in passwort):
        punkte += 1
    if any(c.isdigit() for c in passwort):
        punkte += 1
    if any(c in string.punctuation for c in passwort):
        punkte += 1
    if punkte <= 2:
        return "schwach"
    elif punkte == 3 or punkte == 4:
        return "mittel"
    else:
        return "stark"

def speichere_passwort(passwort: str, dateiname: str = "passwoerter.txt"):
    with open(dateiname, "a", encoding="utf-8") as f:
        f.write(passwort + "\n")

def main():

    print("Willkommen zum Passwort-Generator!\n")
    while True:
        print("Menü:")
        print("1) Neues Passwort generieren")
        print("2) Beenden")
        auswahl = input("Bitte wählen (1/2): ")
        if auswahl == "2":
            print("Auf Wiedersehen!")
            break
        elif auswahl != "1":
            print("Ungültige Auswahl. Bitte erneut versuchen.\n")
            continue

        # Passwortlänge abfragen
        while True:
            try:
                laenge = int(input("Geben Sie die gewünschte Passwortlänge ein (min. 4): "))
                if laenge < 4:
                    print("Bitte mindestens 4 Zeichen wählen.")
                    continue
                break
            except ValueError:
                print("Bitte eine gültige Zahl eingeben.")

        # Sonderzeichen abfragen
        sonder = input("Sollen Sonderzeichen enthalten sein? (j/n): ").strip().lower()
        while sonder not in ("j", "n"):
            sonder = input("Bitte 'j' oder 'n' eingeben: ").strip().lower()
        sonder_bool = sonder == 'j'

        passwort = passwort_generieren(laenge, sonder_bool)
        staerke = passwort_starke(passwort)

        print(f"\nIhr generiertes Passwort: {passwort}")
        print(f"Passwortstärke: {staerke}")

        # Passwort in Zwischenablage kopieren
        try:
            pyperclip.copy(passwort)
            print("(Das Passwort wurde in die Zwischenablage kopiert.)")
        except Exception:
            print("(Kopieren in die Zwischenablage nicht möglich.)")

        speichere_passwort(passwort)
        print("Passwort wurde in 'passwoerter.txt' gespeichert.\n")
        # Nach Generierung zurück ins Menü

if __name__ == "__main__":
    main()
