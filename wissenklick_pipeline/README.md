# WissenKlick – Wochen-Pipeline (Backup)

Jede Woche: 14 Shorts (5 Flaggen, 5 Hauptstädte, 4 Währungen) + Long Form am Sonntag.

1. `python3 plan_week.py <woche>` – wählt neue Inhalte (merkt sich alles in `used.json`), schreibt ElevenLabs-Volltext + Upload-Texte nach `weeks/W<woche>/`.
2. `python3 preview_week.py <woche>` – günstige Übersicht (Standbilder) aller 14 Shorts.
3. `python3 render_week.py <woche> <mp3>` – ordnet die Aufnahme automatisch den Zeilen zu, schneidet, rendert, mischt (−14,6 LUFS).

Nach einem neuen Container: `bash wissenklick_pipeline/restore.sh`. Benötigt zusätzlich `kit/anim.py` (liegt im Repo), Musik-Bett und Whisper-Modell (nicht im Repo).
