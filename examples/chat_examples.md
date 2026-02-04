# OpenClaw Chat Beispiele

Beispiele für die Verwendung des E-Learning Export Skills im Chat.

## Basis-Verwendung

### Einfacher Export

**User:**
```
Exportiere mir von dieser URL alle Mediendateien:
https://360.articulate.com/review/content/a8275a08-a51b-415e-92a5-51d20ab1a1a8/review
```

**OpenClaw:**
```
🚀 Starte E-Learning Export...
[Export läuft...]
✅ Export abgeschlossen!
📁 ~/Downloads/elearning_export_20260204_183045
```

---

### Kurze Syntax

**User:**
```
elearning export https://360.articulate.com/review/content/abc123/review
```

---

### Alternativer Trigger

**User:**
```
Exportiere Articulate Kurs von dieser URL bitte
```

---

## Erweiterte Verwendung

### Mit benutzerdefiniertem Output

**User:**
```
Exportiere das E-Learning von [URL] nach ~/Documents/kurse/loreal_2025
```

**OpenClaw:**
```
🚀 Starte E-Learning Export...
📁 Export-Verzeichnis: ~/Documents/kurse/loreal_2025
[...]
```

---

### Nur URL-Liste ohne Download

**User:**
```
Analysiere diese URL und gib mir nur die Media-URLs, kein Download:
https://360.articulate.com/review/content/abc123/review
```

**OpenClaw Interpretation:**
```python
exporter = ELearningExporter(url)
exporter.run(download=False, stills=False)
```

---

### Mit Transkription

**User:**
```
Exportiere E-Learning von [URL] und transkribiere alle Audio-Dateien
```

**OpenClaw würde:**
1. Export durchführen
2. MacWhisper starten (falls installiert)
3. Batch-Transkription

---

## Interaktive Workflows

### Schritt-für-Schritt

**User:**
```
Exportiere E-Learning
```

**OpenClaw:**
```
Gib mir bitte die URL des E-Learning Kurses:
```

**User:**
```
https://360.articulate.com/review/content/abc123/review
```

**OpenClaw:**
```
Soll ich die Media-Dateien herunterladen? (ja/nein)
```

**User:**
```
ja
```

---

### Mit Follow-up

**User:**
```
Exportiere von dieser URL: [URL]
```

**OpenClaw:**
```
✅ Export abgeschlossen!
206 Dateien exportiert (260 MB)
```

**User:**
```
Transkribiere jetzt alle Audio-Dateien
```

**OpenClaw:**
```
Starte Transkription mit whisper.cpp...
[Progress...]
✅ 195 Dateien transkribiert
```

---

## Fehlerfälle

### URL nicht erkannt

**User:**
```
Exportiere E-Learning
```

**OpenClaw:**
```
⚠️ Ich konnte keine URL finden. Bitte gib die URL des E-Learning Kurses an:

Beispiel:
https://360.articulate.com/review/content/[ID]/review
```

---

### Keine Media-Dateien

**User:**
```
Exportiere von [URL]
```

**OpenClaw:**
```
❌ Keine Media-Dateien gefunden

Mögliche Gründe:
- Kurs ist passwortgeschützt
- URL ist ungültig
- Anderes E-Learning Format

Möchtest du:
1. Mit anderer URL versuchen
2. Browser-basierte Erfassung nutzen
3. Abbrechen
```

**User:**
```
2
```

---

## Batch-Verarbeitung

### Mehrere URLs

**User:**
```
Exportiere diese E-Learning Kurse:
1. https://360.articulate.com/review/content/abc123/review
2. https://360.articulate.com/review/content/def456/review
3. https://360.articulate.com/review/content/ghi789/review
```

**OpenClaw:**
```
Starte Batch-Export von 3 Kursen...

[1/3] Exportiere abc123...
✅ Abgeschlossen

[2/3] Exportiere def456...
✅ Abgeschlossen

[3/3] Exportiere ghi789...
✅ Abgeschlossen

📊 Zusammenfassung:
- 3/3 Kurse erfolgreich exportiert
- Gesamt: 618 Dateien (742 MB)
- Speicherort: ~/Downloads/elearning_batch_export_[timestamp]/
```

---

## Spezialfälle

### Rise 360 Kurs

**User:**
```
Exportiere diesen Rise 360 Kurs: [URL]
```

**OpenClaw:**
```
🔍 Rise 360 Kurs erkannt
📥 Exportiere spezifische Rise-Struktur...
✅ Export abgeschlossen mit Rise-Layout
```

---

### Storyline mit Quiz

**User:**
```
Exportiere Storyline Kurs inkl. Quiz-Inhalte
```

**OpenClaw:**
```
🔍 Storyline Kurs mit interaktiven Elementen erkannt
📸 Extrahiere Screenshots von Quiz-Slides
✅ Quiz-Inhalte als Screenshots gesichert
```

---

## Status & Monitoring

### Status abfragen

**User:**
```
Wie weit ist der Export?
```

**OpenClaw:**
```
📊 Export Status:
- Fortschritt: 45/206 Dateien (22%)
- Heruntergeladen: 112 MB / 260 MB
- ETA: ~5 Minuten
```

---

### Abbrechen

**User:**
```
Stopp / Abbrechen
```

**OpenClaw:**
```
⚠️ Export abgebrochen
Bereits heruntergeladen: 45/206 Dateien
Speicherort: ~/Downloads/elearning_export_[timestamp]/
```

---

## Integration mit anderen Skills

### Export + Zusammenfassung

**User:**
```
Exportiere E-Learning von [URL] und erstelle mir eine Zusammenfassung aller Inhalte
```

**OpenClaw würde:**
1. Export durchführen
2. Alle Texte/Transkripte analysieren
3. Zusammenfassung generieren

---

### Export + Upload

**User:**
```
Exportiere [URL] und lade es auf meinen Google Drive hoch
```

**OpenClaw würde:**
1. Export durchführen
2. Ordner auf Google Drive hochladen
3. Link teilen

---

## Hilfe & Dokumentation

**User:**
```
Wie funktioniert elearning export?
```

**OpenClaw:**
```
📖 E-Learning Export Skill

Verwendung:
  "exportiere elearning von [URL]"

Features:
✅ Download aller Videos/Audios
✅ Video-Stills bei Szenenwechseln
✅ Strukturierte Organisation
✅ URL-Listen & Indizes

Beispiel:
  exportiere von https://360.articulate.com/review/content/abc/review

Mehr Infos: ~/Downloads/openclaw_elearning_export_skill/README.md
```

---

## Tipps & Tricks

### Performance optimieren

**User:**
```
Exportiere [URL] ohne Stills (schneller)
```

### Selektiver Export

**User:**
```
Exportiere nur die Videos von [URL]
```

### Mit Notifications

**User:**
```
Exportiere [URL] und benachrichtige mich wenn fertig
```

---

**Hinweis:** Die genauen Formulierungen können je nach OpenClaw-Konfiguration variieren.
