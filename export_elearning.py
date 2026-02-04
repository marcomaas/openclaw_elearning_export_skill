#!/usr/bin/env python3
"""
E-Learning Export Skill für OpenClaw
Exportiert Articulate 360 E-Learning Kurse komplett

Verwendung:
    python3 export_elearning.py <url> [output_dir]

Beispiel:
    python3 export_elearning.py "https://360.articulate.com/review/content/abc123/review"
"""

import os
import sys
import json
import re
import subprocess
import requests
from pathlib import Path
from datetime import datetime
from urllib.parse import urljoin, urlparse

class ELearningExporter:
    """Haupt-Exporter für E-Learning Kurse"""

    def __init__(self, url, output_dir=None):
        self.url = url
        self.timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

        if output_dir and output_dir != 'auto':
            self.output_dir = Path(output_dir).expanduser()
        else:
            self.output_dir = Path.home() / "Downloads" / f"elearning_export_{self.timestamp}"

        self.media_dir = self.output_dir / "media"
        self.story_base = None

    def setup(self):
        """Erstellt Verzeichnisstruktur"""
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.media_dir.mkdir(exist_ok=True)

        print(f"📁 Export-Verzeichnis: {self.output_dir}")

    def extract_story_url(self):
        """Findet die Story-URL aus dem Review-Link"""
        print("🔍 Analysiere Review-URL...")

        try:
            # Versuche direkt die Story-URL zu finden
            response = requests.get(self.url, timeout=30)

            # Suche nach articulateusercontent.com URLs
            story_pattern = r'https://articulateusercontent\.com/review/items/[a-zA-Z0-9]+/'
            matches = re.findall(story_pattern, response.text)

            if matches:
                self.story_base = matches[0]
                print(f"  ✓ Story-URL gefunden: {self.story_base}")
                return True
            else:
                print("  ⚠️  Keine Story-URL gefunden - verwende Review-URL")
                # Fallback: Versuche aus Review-URL zu konstruieren
                match = re.search(r'review/content/([^/]+)', self.url)
                if match:
                    content_id = match.group(1)
                    self.story_base = f"https://articulateusercontent.com/review/items/{content_id}/"
                    return True

            return False

        except Exception as e:
            print(f"  ❌ Fehler: {e}")
            return False

    def find_media_urls(self):
        """Findet alle Media-URLs in der Story"""
        print("🔍 Suche Media-Dateien...")

        media_files = []

        # Versuche data.js zu laden
        data_js_urls = [
            f"{self.story_base}html5/data/js/data.js",
            f"{self.story_base}story_content/data.js",
            f"{self.story_base}mobile/data.js"
        ]

        for url in data_js_urls:
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    content = response.text

                    # Finde Videos
                    videos = re.findall(r'([a-zA-Z0-9_-]+\.mp4)', content)
                    for video in videos:
                        full_url = urljoin(self.story_base, f"story_content/{video}")
                        if not any(m['url'] == full_url for m in media_files):
                            media_files.append({
                                'url': full_url,
                                'filename': video,
                                'type': 'video'
                            })

                    # Finde Audios
                    audios = re.findall(r'([a-zA-Z0-9_-]+\.mp3)', content)
                    for audio in audios:
                        full_url = urljoin(self.story_base, f"story_content/{audio}")
                        if not any(m['url'] == full_url for m in media_files):
                            media_files.append({
                                'url': full_url,
                                'filename': audio,
                                'type': 'audio'
                            })

                    if media_files:
                        break

            except Exception as e:
                continue

        print(f"  ✓ {len(media_files)} Media-Dateien gefunden")
        return media_files

    def save_media_list(self, media_files):
        """Speichert Media-Liste"""
        output_file = self.output_dir / "media_urls.txt"

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"E-Learning Media Export\n")
            f.write(f"URL: {self.url}\n")
            f.write(f"Story: {self.story_base}\n")
            f.write(f"Exportiert: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n")
            f.write("=" * 80 + "\n\n")

            videos = [m for m in media_files if m['type'] == 'video']
            audios = [m for m in media_files if m['type'] == 'audio']

            if videos:
                f.write(f"📹 VIDEOS ({len(videos)})\n")
                f.write("=" * 80 + "\n")
                for i, v in enumerate(videos, 1):
                    f.write(f"\n{i}. {v['filename']}\n")
                    f.write(f"   {v['url']}\n")

            if audios:
                f.write(f"\n\n🔊 AUDIOS ({len(audios)})\n")
                f.write("=" * 80 + "\n")
                for i, a in enumerate(audios, 1):
                    f.write(f"\n{i}. {a['filename']}\n")
                    f.write(f"   {a['url']}\n")

        print(f"✅ Media-Liste gespeichert: media_urls.txt")
        return output_file

    def download_media(self, media_files):
        """Lädt alle Media-Dateien herunter"""
        print(f"\n📥 Starte Download von {len(media_files)} Dateien...\n")

        success = 0

        for i, media in enumerate(media_files, 1):
            folder_name = Path(media['filename']).stem
            media_folder = self.media_dir / folder_name
            media_folder.mkdir(exist_ok=True)

            output_path = media_folder / media['filename']

            if output_path.exists():
                print(f"{i}/{len(media_files)} ✓ Bereits vorhanden: {media['filename']}")
                success += 1
                continue

            print(f"{i}/{len(media_files)} 📥 Download: {media['filename']}")

            try:
                response = requests.get(media['url'], stream=True, timeout=60)
                response.raise_for_status()

                with open(output_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)

                size_mb = output_path.stat().st_size / 1024 / 1024
                print(f"    ✓ Gespeichert ({size_mb:.1f} MB)")

                # Metadata speichern
                metadata = {
                    'filename': media['filename'],
                    'url': media['url'],
                    'type': media['type'],
                    'downloaded_at': datetime.now().isoformat(),
                    'size_mb': round(size_mb, 2)
                }

                with open(media_folder / 'metadata.json', 'w') as f:
                    json.dump(metadata, f, indent=2)

                success += 1

            except Exception as e:
                print(f"    ❌ Fehler: {e}")

        print(f"\n✅ {success}/{len(media_files)} Dateien heruntergeladen")
        return success

    def extract_video_stills(self):
        """Extrahiert Stills aus Videos"""
        print("\n📸 Extrahiere Video-Stills...")

        total_stills = 0

        for video_folder in self.media_dir.iterdir():
            if not video_folder.is_dir():
                continue

            # Finde Video-Datei
            video_file = None
            for ext in ['.mp4', '.webm', '.m4v']:
                potential = video_folder / f"{video_folder.name}{ext}"
                if potential.exists():
                    video_file = potential
                    break

            if not video_file:
                continue

            stills_dir = video_folder / 'stills'

            if stills_dir.exists() and list(stills_dir.glob('*.png')):
                continue  # Bereits extrahiert

            stills_dir.mkdir(exist_ok=True)

            try:
                cmd = [
                    'ffmpeg',
                    '-i', str(video_file),
                    '-vf', 'select=gt(scene\\,0.4)',
                    '-vsync', 'vfr',
                    '-q:v', '2',
                    str(stills_dir / 'scene_%04d.png')
                ]

                subprocess.run(cmd, capture_output=True, timeout=300)

                stills = list(stills_dir.glob('scene_*.png'))

                # Reduziere falls zu viele
                if len(stills) > 100:
                    keep_every = len(stills) // 20
                    for i, still in enumerate(stills):
                        if i % keep_every != 0:
                            still.unlink()
                    stills = list(stills_dir.glob('scene_*.png'))

                if stills:
                    print(f"  ✓ {video_folder.name}: {len(stills)} Stills")
                    total_stills += len(stills)

            except Exception as e:
                print(f"  ⚠️  {video_folder.name}: Fehler - {e}")

        print(f"✅ {total_stills} Video-Stills extrahiert")
        return total_stills

    def create_index(self):
        """Erstellt Index-Datei"""
        print("\n📊 Erstelle Index...")

        index = {
            'export_date': datetime.now().isoformat(),
            'source_url': self.url,
            'story_url': self.story_base,
            'total_folders': 0,
            'total_size_mb': 0,
            'folders': []
        }

        for folder in sorted(self.media_dir.iterdir()):
            if not folder.is_dir():
                continue

            folder_info = {
                'name': folder.name,
                'media_file': None,
                'size_mb': 0,
                'has_stills': False,
                'num_stills': 0
            }

            # Finde Media-Datei
            for ext in ['.mp4', '.mp3', '.webm', '.m4a']:
                media_file = folder / f"{folder.name}{ext}"
                if media_file.exists():
                    folder_info['media_file'] = media_file.name
                    folder_info['size_mb'] = round(media_file.stat().st_size / 1024 / 1024, 2)
                    index['total_size_mb'] += folder_info['size_mb']
                    break

            # Prüfe Stills
            stills_dir = folder / 'stills'
            if stills_dir.exists():
                stills = list(stills_dir.glob('*.png'))
                folder_info['has_stills'] = len(stills) > 0
                folder_info['num_stills'] = len(stills)

            index['folders'].append(folder_info)
            index['total_folders'] += 1

        index['total_size_mb'] = round(index['total_size_mb'], 2)

        with open(self.output_dir / 'media_index.json', 'w') as f:
            json.dump(index, f, indent=2)

        print(f"  Ordner: {index['total_folders']}")
        print(f"  Größe: {index['total_size_mb']} MB")
        print(f"✅ Index gespeichert: media_index.json")

        return index

    def create_readme(self, stats):
        """Erstellt README"""
        readme = f"""# E-Learning Export

Export erstellt am: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}

## Quelle

- **URL**: {self.url}
- **Story**: {self.story_base or 'N/A'}

## Statistiken

- **Media-Dateien**: {stats.get('total_folders', 0)}
- **Gesamtgröße**: {stats.get('total_size_mb', 0)} MB
- **Video-Stills**: Ja (bei Videos)

## Struktur

```
{self.output_dir.name}/
├── media/                    # Alle Media-Dateien
│   ├── [filename]/
│   │   ├── [filename].mp4   # Video/Audio
│   │   ├── metadata.json     # Datei-Info
│   │   └── stills/           # Screenshots (nur Videos)
│   │       └── scene_*.png
├── media_urls.txt            # Liste aller URLs
├── media_index.json          # Struktur-Index
└── README.md                 # Diese Datei

```

## Transkription

Die Media-Dateien können mit Whisper transkribiert werden:

### Option 1: MacWhisper (GUI)
```bash
brew install --cask macwhisper
# Dann: Ordner "media" in App ziehen
```

### Option 2: whisper.cpp (CLI)
```bash
brew install whisper-cpp

# Alle Dateien transkribieren
find media -type f \\( -name "*.mp4" -o -name "*.mp3" \\) | while read file; do
    output="${{file%.*}}_transcript.txt"
    whisper-cpp -m base -l de -f "$file" -of "$output"
done
```

## OpenClaw Integration

Dieser Export wurde mit dem OpenClaw Skill `elearning_export` erstellt.

**Verwendung im Chat:**
- "Exportiere von dieser URL die Mediendateien"
- "Elearning export [URL]"
- "Exportiere mir alle Videos und Audios"

**Skill-Pfad**: `~/Downloads/openclaw_elearning_export_skill/`

---

Erstellt mit OpenClaw E-Learning Export Skill v1.0.0
"""

        with open(self.output_dir / 'README.md', 'w') as f:
            f.write(readme)

        print("✅ README erstellt: README.md")

    def run(self, download=True, stills=True):
        """Führt kompletten Export durch"""
        print("=" * 80)
        print("E-Learning Export (OpenClaw Skill)")
        print("=" * 80)
        print()

        # Setup
        self.setup()

        # Story-URL finden
        if not self.extract_story_url():
            print("❌ Konnte Story-URL nicht finden")
            return False

        # Media-URLs finden
        media_files = self.find_media_urls()

        if not media_files:
            print("❌ Keine Media-Dateien gefunden")
            return False

        # Media-Liste speichern
        self.save_media_list(media_files)

        # Download
        if download:
            self.download_media(media_files)

        # Video-Stills
        if stills:
            try:
                self.extract_video_stills()
            except Exception as e:
                print(f"⚠️  Video-Stills: ffmpeg nicht verfügbar oder Fehler: {e}")

        # Index & README
        stats = self.create_index()
        self.create_readme(stats)

        print(f"\n{'=' * 80}")
        print(f"🎉 Export abgeschlossen!")
        print(f"📁 Speicherort: {self.output_dir}")
        print(f"{'=' * 80}")

        return True


def main():
    """CLI Entry Point"""
    if len(sys.argv) < 2:
        print("Verwendung: python3 export_elearning.py <url> [output_dir]")
        print()
        print("Beispiel:")
        print('  python3 export_elearning.py "https://360.articulate.com/review/content/abc/review"')
        sys.exit(1)

    url = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    exporter = ELearningExporter(url, output_dir)
    success = exporter.run()

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
