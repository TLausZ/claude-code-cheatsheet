```
  ____ _                 _         ____          _
 / ___| | __ _ _   _  __| | ___   / ___|___   __| | ___
| |   | |/ _` | | | |/ _` |/ _ \ | |   / _ \ / _` |/ _ \
| |___| | (_| | |_| | (_| |  __/ | |__| (_) | (_| |  __/
 \____|_|\__,_|\__,_|\__,_|\___|  \____\___/ \__,_|\___|

  ____ _                _       _               _
 / ___| |__   ___  __ _| |_ ___| |__   ___  ___| |_
| |   | '_ \ / _ \/ _` | __/ __| '_ \ / _ \/ _ \ __|
| |___| | | |  __/ (_| | |_\__ \ | | |  __/  __/ |_
 \____|_| |_|\___|\__,_|\__|___/_| |_|\___|\___|\__|
```

# Claude Code Cheatsheet auf Deutsch

Zwei Seiten A4 mit den wichtigsten Slash-Commands, Tastenkürzeln und CLI-Befehlen für Claude Code, den Coding-Assistenten von Anthropic im Terminal. Die meistgenutzten Befehle sind markiert.

**Download:** [Claude Code Cheatsheet.pdf](Claude%20Code%20Cheatsheet.pdf)

## Dateien

| Datei | Inhalt |
| :-- | :-- |
| `Claude Code Cheatsheet.md` | Quelltext des Cheatsheets |
| `Claude Code Cheatsheet.html` | Generiertes HTML |
| `Claude Code Cheatsheet.pdf` | Generiertes PDF, A4 hoch |
| `build.py` | Build-Skript: Markdown zu HTML zu PDF |
| `terminal.html` | Grafik «Terminal Einstieg» |
| `fonts/` | Source Serif 4 Display, SIL Open Font License |

## Selbst bauen

Voraussetzung sind Python 3 und Google Chrome unter `/Applications`. Das Skript hat keine weiteren Abhängigkeiten.

```
python3 build.py
```

Es liest `Claude Code Cheatsheet.md` und schreibt daraus HTML und PDF. Chrome rendert das PDF headless.

## Vorlage

Inhaltliche Grundlage ist der [Claude Code Guide](https://github.com/zebbern/claude-code-guide) von zebbern, gekürzt und ins Deutsche übertragen. Der Guide steht unter der MIT-Lizenz. Der Lizenztext liegt in [`LICENSE-zebbern-claude-code-guide.txt`](LICENSE-zebbern-claude-code-guide.txt).

## Marken

Claude und das Claude-Logo (`claude-symbol.svg`) sind Marken von Anthropic. Dieses Projekt ist inoffiziell und steht in keiner Verbindung zu Anthropic. Das Logo ist von der Lizenz unten ausgenommen.

## Lizenz

Cheatsheet, Texte und Build-Skript stehen unter [CC BY 4.0](LICENSE). Du darfst sie teilen und bearbeiten, auch kommerziell, wenn du den Urheber nennst. Die Schrift in `fonts/` hat ihre eigene Lizenz (`fonts/LICENSE-SourceSerif4.md`).
