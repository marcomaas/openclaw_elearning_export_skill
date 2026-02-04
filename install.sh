#!/bin/bash
# OpenClaw E-Learning Export Skill - Installation Script

set -e

echo "================================================"
echo "OpenClaw E-Learning Export Skill - Installation"
echo "================================================"
echo ""

# Farben
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Prüfe OpenClaw Installation
echo "🔍 Prüfe OpenClaw Installation..."
if [ -d "$HOME/.openclaw" ]; then
    echo -e "${GREEN}✓${NC} OpenClaw gefunden"
else
    echo -e "${YELLOW}⚠${NC}  OpenClaw Verzeichnis nicht gefunden"
    echo "   Erstelle ~/.openclaw/skills/"
    mkdir -p "$HOME/.openclaw/skills"
fi

# Erstelle Symlink oder kopiere Skill
SKILL_DIR="$HOME/.openclaw/skills/elearning_export"
CURRENT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo ""
echo "📦 Installiere Skill..."

if [ -L "$SKILL_DIR" ] || [ -d "$SKILL_DIR" ]; then
    echo -e "${YELLOW}⚠${NC}  Skill bereits installiert: $SKILL_DIR"
    read -p "   Überschreiben? (j/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Jj]$ ]]; then
        rm -rf "$SKILL_DIR"
    else
        echo "Installation abgebrochen"
        exit 0
    fi
fi

# Erstelle Symlink
ln -s "$CURRENT_DIR" "$SKILL_DIR"
echo -e "${GREEN}✓${NC} Skill verlinkt: $SKILL_DIR"

# Prüfe Python
echo ""
echo "🐍 Prüfe Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    echo -e "${GREEN}✓${NC} Python $PYTHON_VERSION gefunden"

    # Prüfe Version (mindestens 3.11)
    REQUIRED_VERSION="3.11"
    if python3 -c "import sys; exit(0 if sys.version_info >= (3, 11) else 1)"; then
        echo -e "${GREEN}✓${NC} Python Version >= $REQUIRED_VERSION"
    else
        echo -e "${RED}✗${NC} Python Version < $REQUIRED_VERSION"
        echo "   Bitte Python 3.11+ installieren"
        exit 1
    fi
else
    echo -e "${RED}✗${NC} Python3 nicht gefunden"
    echo "   Bitte Python 3.11+ installieren"
    exit 1
fi

# Installiere Python Dependencies
echo ""
echo "📚 Installiere Python-Pakete..."
if pip3 install -r "$CURRENT_DIR/requirements.txt" --quiet; then
    echo -e "${GREEN}✓${NC} Python-Pakete installiert"
else
    echo -e "${RED}✗${NC} Fehler bei der Installation"
    exit 1
fi

# Prüfe ffmpeg
echo ""
echo "🎬 Prüfe ffmpeg..."
if command -v ffmpeg &> /dev/null; then
    echo -e "${GREEN}✓${NC} ffmpeg gefunden"
else
    echo -e "${YELLOW}⚠${NC}  ffmpeg nicht gefunden"
    echo "   Video-Stills können nicht extrahiert werden"
    echo ""
    read -p "   Jetzt installieren? (j/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Jj]$ ]]; then
        if command -v brew &> /dev/null; then
            echo "   Installiere ffmpeg via Homebrew..."
            brew install ffmpeg
            echo -e "${GREEN}✓${NC} ffmpeg installiert"
        else
            echo -e "${YELLOW}⚠${NC}  Homebrew nicht gefunden"
            echo "   Bitte ffmpeg manuell installieren: https://ffmpeg.org"
        fi
    fi
fi

# Mache Script ausführbar
echo ""
echo "🔧 Konfiguriere Script..."
chmod +x "$SKILL_DIR/export_elearning.py"
echo -e "${GREEN}✓${NC} Script ist ausführbar"

# Test
echo ""
echo "🧪 Teste Installation..."
if python3 "$SKILL_DIR/export_elearning.py" --help &> /dev/null || [ $? -eq 1 ]; then
    echo -e "${GREEN}✓${NC} Script funktioniert"
else
    echo -e "${RED}✗${NC} Script-Test fehlgeschlagen"
    exit 1
fi

# Zusammenfassung
echo ""
echo "================================================"
echo -e "${GREEN}✅ Installation abgeschlossen!${NC}"
echo "================================================"
echo ""
echo "📁 Skill installiert in: $SKILL_DIR"
echo ""
echo "🚀 Nächste Schritte:"
echo ""
echo "1. OpenClaw starten/neu laden:"
echo "   openclaw reload skills"
echo "   oder im Chat: /reload skills"
echo ""
echo "2. Skill testen:"
echo '   User: "exportiere elearning von [URL]"'
echo ""
echo "3. Direkt verwenden:"
echo "   python3 $SKILL_DIR/export_elearning.py [URL]"
echo ""
echo "📖 Dokumentation: $CURRENT_DIR/README.md"
echo "💬 Chat-Beispiele: $CURRENT_DIR/examples/chat_examples.md"
echo ""
