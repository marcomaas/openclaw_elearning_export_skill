# OpenClaw Integration Guide

Detaillierte Anleitung zur Integration des E-Learning Export Skills in OpenClaw.

## 📋 Voraussetzungen

### 1. OpenClaw Installation

Stelle sicher, dass OpenClaw installiert ist:
```bash
# Prüfe Installation
openclaw --version

# Falls nicht installiert:
# Folge der offiziellen OpenClaw Installationsanleitung
```

### 2. Python Environment

```bash
# Python Version prüfen (mindestens 3.11)
python3 --version

# Virtuelle Umgebung erstellen (empfohlen)
python3 -m venv ~/.openclaw/venv
source ~/.openclaw/venv/bin/activate
```

### 3. System Dependencies

```bash
# ffmpeg für Video-Stills
brew install ffmpeg

# Optinal: whisper.cpp für Transkription
brew install whisper-cpp
```

## 🔧 Installation

### Methode 1: Automatische Installation

```bash
# Navigiere zum Skill-Verzeichnis
cd ~/Downloads/openclaw_elearning_export_skill

# Führe Installations-Script aus
./install.sh
```

### Methode 2: Manuelle Installation

```bash
# 1. Erstelle Skills-Verzeichnis falls nicht vorhanden
mkdir -p ~/.openclaw/skills

# 2. Kopiere oder linke den Skill
ln -s ~/Downloads/openclaw_elearning_export_skill ~/.openclaw/skills/elearning_export

# 3. Installiere Python Dependencies
cd ~/.openclaw/skills/elearning_export
pip3 install -r requirements.txt

# 4. Mache Script ausführbar
chmod +x export_elearning.py

# 5. Lade OpenClaw Skills neu
openclaw reload skills
```

## 📝 skill.json Erklärung

Die `skill.json` Datei definiert, wie OpenClaw den Skill erkennt und ausführt:

```json
{
  "name": "elearning_export",              // Eindeutiger Name
  "version": "1.0.0",                       // Version
  "description": "...",                     // Was der Skill macht

  "triggers": [                             // Chat-Befehle die den Skill aktivieren
    "exportiere elearning",
    "exportiere von dieser url",
    "exportiere mediendateien",
    "elearning export",
    "articulate export"
  ],

  "parameters": {                           // Eingabe-Parameter
    "url": {
      "type": "string",
      "required": true,                     // Muss angegeben werden
      "description": "URL des E-Learning Kurses"
    },
    "output_dir": {
      "type": "string",
      "required": false,                    // Optional
      "default": "auto"                     // Standard-Wert
    }
  },

  "execution": {
    "main_script": "export_elearning.py",  // Script das ausgeführt wird
    "timeout": 3600,                        // Max 1 Stunde
    "requires_approval": false              // Keine Bestätigung nötig
  }
}
```

## 🤖 OpenClaw Context & Parsing

### Wie OpenClaw URLs erkennt

OpenClaw extrahiert URLs automatisch aus dem Chat:

```
User: "Exportiere von https://360.articulate.com/review/content/abc/review"
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                      Diese URL wird automatisch erkannt und als Parameter übergeben
```

### Parameter-Extraktion

OpenClaw kann Kontext verstehen:

```
User: "Exportiere E-Learning von [URL] nach ~/Documents/kurse"
       ↓
OpenClaw extrahiert:
  - url: [URL]
  - output_dir: ~/Documents/kurse
```

### Kontext aus vorherigen Messages

```
User: "Schau dir mal diesen Kurs an: [URL]"
OpenClaw: "Das ist ein Articulate 360 Kurs..."

User: "Exportiere ihn bitte"
       ↓
OpenClaw erinnert sich an [URL] aus vorheriger Message
```

## 🔌 Script-Integration

### CLI-Aufruf durch OpenClaw

Wenn der Skill getriggert wird, führt OpenClaw aus:

```bash
python3 ~/.openclaw/skills/elearning_export/export_elearning.py \
    "https://360.articulate.com/review/content/abc/review" \
    "~/Downloads/elearning_export_20260204"
```

### Return Codes

Das Script kommuniziert via Exit Codes:

```python
# In export_elearning.py
sys.exit(0)  # Erfolg - OpenClaw zeigt: ✅ Abgeschlossen
sys.exit(1)  # Fehler - OpenClaw zeigt: ❌ Fehlgeschlagen
```

### Output Parsing

OpenClaw liest stdout und zeigt es im Chat:

```python
# Diese Zeilen werden im Chat angezeigt:
print("🔍 Analysiere Review-URL...")
print("✓ 206 Media-Dateien gefunden")
print("✅ Export abgeschlossen!")
```

## 📊 Monitoring & Logging

### OpenClaw Logs

```bash
# Skill-Logs ansehen
tail -f ~/.openclaw/logs/skills.log

# Spezifisch für elearning_export
grep "elearning_export" ~/.openclaw/logs/skills.log
```

### Debug-Modus

In `skill.json` Debug aktivieren:

```json
{
  "execution": {
    "main_script": "export_elearning.py",
    "debug": true,              // Aktiviert ausführliche Logs
    "log_output": true          // Speichert alle Ausgaben
  }
}
```

## 🎨 UI/UX Integration

### Progress Updates

Für Live-Updates im Chat:

```python
# In export_elearning.py
import sys

def print_progress(current, total, message):
    """OpenClaw-kompatible Progress-Ausgabe"""
    percent = int((current / total) * 100)
    print(f"[{percent}%] {message}", flush=True)
    sys.stdout.flush()  # Wichtig für Live-Updates

# Verwendung
print_progress(45, 206, "Download: video_xyz.mp4")
```

### Interaktive Prompts

Falls Benutzer-Input benötigt wird:

```python
# OpenClaw zeigt automatisch eine Input-Maske
user_input = input("Soll ich die Dateien herunterladen? (ja/nein): ")
```

### Rich Output

Formatierte Ausgaben:

```python
# Tabellen
print(f"{'Datei':<40} {'Größe':>10}")
print("-" * 50)
print(f"{'video.mp4':<40} {'15.2 MB':>10}")

# Farben (falls Terminal es unterstützt)
GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'
print(f"{GREEN}✅ Erfolg{RESET}")
```

## 🔄 Skill Updates

### Version aktualisieren

1. **skill.json aktualisieren:**
   ```json
   {
     "version": "1.1.0"
   }
   ```

2. **Skills neu laden:**
   ```bash
   openclaw reload skills
   ```

3. **Oder manuell:**
   ```
   User: /reload skills
   ```

## 🧪 Testing

### Test-Workflow

```bash
# 1. Syntax-Check
python3 export_elearning.py --help

# 2. Dry-Run (ohne tatsächlichen Download)
python3 export_elearning.py "test://example.com"

# 3. Test mit echter URL
python3 export_elearning.py "https://360.articulate.com/review/content/abc/review"

# 4. OpenClaw Integration testen
openclaw test skill elearning_export
```

### Unit Tests

Erstelle `tests/test_exporter.py`:

```python
import unittest
from export_elearning import ELearningExporter

class TestExporter(unittest.TestCase):
    def test_url_extraction(self):
        url = "https://360.articulate.com/review/content/abc/review"
        exporter = ELearningExporter(url)
        self.assertIsNotNone(exporter.url)

    def test_media_parsing(self):
        # ...
```

## 🔒 Sicherheit

### Input Validation

OpenClaw validiert automatisch:
- URLs müssen gültiges Format haben
- Pfade dürfen nicht außerhalb Home-Verzeichnis
- Parameter entsprechen Typen in `skill.json`

### Zusätzliche Validierung im Script:

```python
def validate_url(url):
    """Validiert E-Learning URL"""
    allowed_domains = [
        'articulate.com',
        'articulateusercontent.com',
        'rise.articulate.com'
    ]

    parsed = urlparse(url)
    if not any(domain in parsed.netloc for domain in allowed_domains):
        raise ValueError(f"Unsupported domain: {parsed.netloc}")

    return True
```

## 🌍 Environment Variables

Falls benötigt, Environment Variables setzen:

```bash
# In ~/.openclaw/config
export ELEARNING_EXPORT_DIR="~/Documents/kurse"
export ELEARNING_MAX_SIZE_MB="1000"
export FFMPEG_PATH="/usr/local/bin/ffmpeg"
```

Im Script verwenden:

```python
import os

export_dir = os.getenv('ELEARNING_EXPORT_DIR', '~/Downloads')
max_size = int(os.getenv('ELEARNING_MAX_SIZE_MB', '500'))
```

## 📞 Troubleshooting

### Skill wird nicht erkannt

```bash
# 1. Prüfe Installation
ls -la ~/.openclaw/skills/elearning_export/

# 2. Validiere skill.json
python3 -m json.tool ~/.openclaw/skills/elearning_export/skill.json

# 3. Prüfe Logs
tail ~/.openclaw/logs/skills.log

# 4. Reload
openclaw reload skills
```

### Script-Fehler

```bash
# Führe Script direkt aus zum Debuggen
cd ~/.openclaw/skills/elearning_export
python3 export_elearning.py "test_url" 2>&1 | tee debug.log
```

### Dependencies fehlen

```bash
# Reinstall
pip3 install -r requirements.txt --force-reinstall
```

## 🚀 Production-Deployment

### 1. Virtual Environment

```bash
# Erstelle dediziertes venv
python3 -m venv ~/.openclaw/skills/elearning_export/.venv
source ~/.openclaw/skills/elearning_export/.venv/bin/activate
pip3 install -r requirements.txt
```

### 2. Cron für Batch-Jobs

```bash
# Crontab öffnen
crontab -e

# Täglich um 2 Uhr URLs aus Queue verarbeiten
0 2 * * * /usr/bin/python3 ~/.openclaw/skills/elearning_export/batch_export.py
```

### 3. Monitoring

```bash
# Log-Rotation einrichten
# In /etc/logrotate.d/openclaw_skills
~/.openclaw/logs/skills.log {
    daily
    rotate 7
    compress
    missingok
}
```

## 📚 Weitere Ressourcen

- **OpenClaw Docs**: https://docs.openclaw.ai/skills
- **Skill Development Guide**: https://docs.openclaw.ai/dev/skills
- **Community**: https://community.openclaw.ai

---

**Bei Fragen:** Erstelle ein Issue im Skill-Repository oder frage in der OpenClaw Community.
