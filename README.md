# OpenClaw Skill: E-Learning Export

Ein vollautomatischer Exporter für E-Learning Kurse (Articulate 360, Rise 360, etc.)

## 🎯 Funktionen

- ✅ Automatische Erkennung von Media-URLs
- ✅ Download aller Videos und Audio-Dateien
- ✅ Extraktion von Video-Stills bei Szenenwechseln
- ✅ Strukturierte Organisation in Ordnern
- ✅ Generierung von Media-Listen und Indizes
- ✅ OpenClaw-kompatibel mit einfachen Chat-Befehlen

## 📦 Installation

### 1. Skill zu OpenClaw hinzufügen

```bash
# Kopiere den Skill-Ordner in dein OpenClaw skills Verzeichnis
cp -r ~/Downloads/openclaw_elearning_export_skill ~/.openclaw/skills/

# Oder symlink erstellen
ln -s ~/Downloads/openclaw_elearning_export_skill ~/.openclaw/skills/elearning_export
```

### 2. Dependencies installieren

```bash
# Python-Pakete
pip3 install requests selenium

# System-Pakete (für Video-Stills)
brew install ffmpeg
```

### 3. Skill in OpenClaw laden

Starte OpenClaw neu oder lade Skills neu:
```
/reload skills
```

## 🚀 Verwendung

### Im OpenClaw Chat

Einfach im Chat tippen:

```
Exportiere mir von dieser URL alle Mediendateien:
https://360.articulate.com/review/content/a8275a08-a51b-415e-92a5-51d20ab1a1a8/review
```

Oder kurz:
```
elearning export [URL]
```

### Direkt via Script

```bash
cd ~/Downloads/openclaw_elearning_export_skill

python3 export_elearning.py "https://360.articulate.com/review/content/[ID]/review"
```

## 🎬 Chat-Trigger

Der Skill reagiert auf folgende Befehle:

- "exportiere elearning"
- "exportiere von dieser url"
- "exportiere mediendateien"
- "elearning export"
- "articulate export"

## 📋 Parameter

| Parameter | Typ | Standard | Beschreibung |
|-----------|-----|----------|--------------|
| `url` | string | - | **Erforderlich.** URL des E-Learning Kurses |
| `output_dir` | string | `~/Downloads/elearning_export_[timestamp]` | Zielordner |
| `download_media` | boolean | `true` | Media-Dateien herunterladen? |
| `extract_stills` | boolean | `true` | Video-Stills extrahieren? |

### Beispiele

**Nur URL-Liste ohne Download:**
```python
exporter = ELearningExporter(url)
exporter.run(download=False, stills=False)
```

**Benutzerdefinierter Output:**
```bash
python3 export_elearning.py "[URL]" "~/Documents/meine_kurse"
```

## 📁 Output-Struktur

```
elearning_export_20260204_183045/
├── media/                                    # Media-Dateien
│   ├── video_6c2Mz1Afixg_23_160_1220x686/
│   │   ├── video_6c2Mz1Afixg_23_160_1220x686.mp4
│   │   ├── metadata.json                    # Datei-Metadaten
│   │   └── stills/                          # Video-Screenshots
│   │       ├── scene_0001.png
│   │       ├── scene_0002.png
│   │       └── ...
│   ├── 5yf52JHOcIV_44100_160_0/
│   │   ├── 5yf52JHOcIV_44100_160_0.mp3
│   │   └── metadata.json
│   └── ...
├── media_urls.txt                           # Liste aller Media-URLs
├── media_index.json                         # JSON-Index aller Dateien
└── README.md                                # Dokumentation des Exports
```

## 🔧 Konfiguration

### skill.json

Die Skill-Konfiguration kann angepasst werden:

```json
{
  "name": "elearning_export",
  "triggers": ["deine", "eigenen", "trigger"],
  "parameters": {
    "url": { "required": true }
  }
}
```

### Anpassungen

**Video-Still Threshold ändern:**

In `export_elearning.py`, Zeile ~290:
```python
'-vf', 'select=gt(scene\\,0.4)',  # 0.4 = Threshold (höher = weniger Stills)
```

**Download-Timeout ändern:**

Zeile ~240:
```python
response = requests.get(media['url'], stream=True, timeout=60)  # Sekunden
```

## 📊 Media-Index Format

Der `media_index.json` enthält:

```json
{
  "export_date": "2026-02-04T18:30:45",
  "source_url": "https://360.articulate.com/...",
  "story_url": "https://articulateusercontent.com/...",
  "total_folders": 206,
  "total_size_mb": 260.8,
  "folders": [
    {
      "name": "video_xyz",
      "media_file": "video_xyz.mp4",
      "size_mb": 15.0,
      "has_stills": true,
      "num_stills": 23
    }
  ]
}
```

## 🎙️ Transkription

Nach dem Export können Media-Dateien transkribiert werden:

### Option 1: MacWhisper (GUI)
```bash
brew install --cask macwhisper
# Dann: media-Ordner per Drag & Drop in App
```

### Option 2: whisper.cpp (CLI)
```bash
brew install whisper-cpp

# Batch-Transkription
find media -type f \( -name "*.mp4" -o -name "*.mp3" \) | while read file; do
    output="${file%.*}_transcript.txt"
    whisper-cpp -m base -l de -f "$file" -of "$output"
done
```

### Option 3: OpenAI API

Für OpenAI Whisper API siehe `examples/transcribe_with_openai.py`

## 🧪 Testing

```bash
# Test mit Mock-URL (dry run)
python3 export_elearning.py "test://example.com" --dry-run

# Test mit echter URL
python3 export_elearning.py "https://360.articulate.com/review/content/[ID]/review"
```

## 🐛 Troubleshooting

### "Keine Media-Dateien gefunden"

**Lösung:** Der Kurs könnte passwortgeschützt sein oder ein anderes Format verwenden.

```bash
# Versuche manuelle Story-URL
python3 export_elearning.py "https://articulateusercontent.com/review/items/[ID]/"
```

### "ffmpeg nicht gefunden"

**Lösung:**
```bash
brew install ffmpeg
```

### "Timeout beim Download"

**Lösung:** Erhöhe Timeout in `export_elearning.py`:
```python
timeout=120  # statt 60
```

### OpenClaw erkennt Skill nicht

**Lösung:**
1. Prüfe Pfad: `~/.openclaw/skills/elearning_export/skill.json` muss existieren
2. Lade Skills neu: `/reload skills` im Chat
3. Prüfe Logs: `~/.openclaw/logs/skills.log`

## 📝 Beispiel-Session

```
User: Exportiere mir von dieser URL alle Mediendateien:
      https://360.articulate.com/review/content/abc123/review

OpenClaw: 🚀 Starte E-Learning Export...
          📁 Export-Verzeichnis: ~/Downloads/elearning_export_20260204_183045
          🔍 Analysiere Review-URL...
          ✓ Story-URL gefunden
          🔍 Suche Media-Dateien...
          ✓ 206 Media-Dateien gefunden
          ✅ Media-Liste gespeichert: media_urls.txt
          📥 Starte Download von 206 Dateien...
          [Progress...]
          ✅ 206/206 Dateien heruntergeladen
          📸 Extrahiere Video-Stills...
          ✅ 75 Video-Stills extrahiert
          📊 Erstelle Index...
          ✅ Index gespeichert: media_index.json
          ✅ README erstellt: README.md
          🎉 Export abgeschlossen!
          📁 ~/Downloads/elearning_export_20260204_183045
```

## 🔗 Unterstützte Plattformen

- ✅ Articulate 360 Review
- ✅ Articulate Rise 360
- ✅ Articulate Storyline (via Review)
- ⚠️ Andere Plattformen (experimentell)

## 📦 Dependencies

```
Python >= 3.11
requests >= 2.31.0
selenium >= 4.16.0
ffmpeg (system)
```

## 📄 Lizenz

MIT License - Frei verwendbar

## 🤝 Contributing

Verbesserungen willkommen! Erstelle einen Pull Request oder Issue.

## 📞 Support

Bei Problemen:
1. Prüfe `skill.json` Syntax
2. Checke Dependencies: `pip3 list | grep requests`
3. Teste Script direkt: `python3 export_elearning.py --help`
4. OpenClaw Logs: `~/.openclaw/logs/`

---

**Version:** 1.0.0
**Autor:** Claude Code
**Erstellt:** 04.02.2026
