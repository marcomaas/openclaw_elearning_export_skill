# Quick Start - OpenClaw E-Learning Export Skill

Die schnellste Methode, um loszulegen!

## ⚡ 3-Schritte Installation

```bash
# 1. Ins Verzeichnis wechseln
cd ~/Downloads/openclaw_elearning_export_skill

# 2. Installations-Script ausführen
./install.sh

# 3. Fertig! 🎉
```

## 💬 Im Chat verwenden

Einfach in OpenClaw tippen:

```
Exportiere mir von dieser URL alle Mediendateien:
https://360.articulate.com/review/content/a8275a08-a51b-415e-92a5-51d20ab1a1a8/review
```

**Das war's!** OpenClaw:
- ✅ Findet automatisch alle Videos & Audios
- ✅ Lädt sie herunter
- ✅ Organisiert sie in Ordnern
- ✅ Erstellt Screenshots von Videos
- ✅ Generiert Media-Listen

## 📁 Ergebnis

Nach dem Export findest du alles hier:

```
~/Downloads/elearning_export_20260204_183045/
├── media/              # Alle Videos & Audios
│   ├── video_xyz/
│   │   ├── video_xyz.mp4
│   │   └── stills/     # Video-Screenshots
│   └── audio_abc/
│       └── audio_abc.mp3
├── media_urls.txt      # Liste aller URLs
└── README.md           # Dokumentation
```

## 🎯 Weitere Befehle

**Kurz:**
```
elearning export [URL]
```

**Alternativen:**
```
exportiere articulate kurs von [URL]
exportiere mediendateien von [URL]
```

**Mit eigenem Speicherort:**
```
exportiere [URL] nach ~/Documents/kurse
```

## 🔧 Problemlösungen

### Skill wird nicht erkannt?

```bash
# OpenClaw Skills neu laden
openclaw reload skills

# Oder im Chat:
/reload skills
```

### ffmpeg fehlt?

```bash
brew install ffmpeg
```

### Direkt ohne OpenClaw testen?

```bash
python3 export_elearning.py "https://360.articulate.com/review/content/[ID]/review"
```

## 📚 Mehr Infos

- **Vollständige Anleitung**: [README.md](README.md)
- **Chat-Beispiele**: [examples/chat_examples.md](examples/chat_examples.md)
- **OpenClaw Integration**: [OPENCLAW_INTEGRATION.md](OPENCLAW_INTEGRATION.md)

## 🆘 Hilfe

Bei Problemen:

1. **Logs prüfen:**
   ```bash
   tail ~/.openclaw/logs/skills.log
   ```

2. **Script direkt testen:**
   ```bash
   python3 export_elearning.py --help
   ```

3. **Neu installieren:**
   ```bash
   ./install.sh
   ```

---

**Das ist alles, was du wissen musst, um loszulegen!** 🚀

Bei weiteren Fragen siehe [README.md](README.md) oder frage direkt in OpenClaw:
```
Wie funktioniert elearning export?
```
