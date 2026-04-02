# Passwort-Generator

Ein einfaches Python-Projekt, das sichere Passwörter generiert.

## Features
- Wählbare Passwortlänge
- Sonderzeichen optional
- Automatische Speicherung in Datei


## Voraussetzungen
- Python 3.8 oder neuer
- Abhängigkeit: pyperclip (für Zwischenablage-Funktion)

## Installation
1. (Optional, empfohlen) Virtuelle Umgebung erstellen:
	```bash
	python -m venv .venv
	.venv\Scripts\activate  # Windows
	```
2. Abhängigkeiten installieren:
	```bash
	pip install pyperclip
	```

## Ausführung
1. Wechsle ins Projektverzeichnis:
	```bash
	cd passwort_generator
	```
2. Starte das Programm:
	```bash
	python passwort_generator.py
	```
3. Folge den Anweisungen im Terminal.
4. Das generierte Passwort wird in der Datei `passwoerter.txt` gespeichert und in die Zwischenablage kopiert (sofern möglich).
