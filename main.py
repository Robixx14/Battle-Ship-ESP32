"""Automatischer Start beim Einschalten des ESP32 (MicroPython).

MicroPython fuehrt /main.py nach einem normalen Einschalten selbst aus.
Die komplette Spielsteuerung liegt weiterhin in battleship_1vs1.py.

Quelle: MicroPython Reset & Boot Sequence, docs.micropython.org;
        ChatGPT (OpenAI), 18.12.2026.
"""
from battleship_1vs1 import main

main()
