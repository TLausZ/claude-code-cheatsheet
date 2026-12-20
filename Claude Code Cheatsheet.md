# Claude Code Cheatsheet

Claude Code ist ein Coding-Assistent im Terminal. Start mit `claude` im Projektordner. Befehle mit `claude …` gehören in die Shell, Slash-Commands (`/…`) und Tastenkürzel in den Claude-Prompt.

## 1. Slash-Commands

Im Claude-Prompt. `/` allein listet alle verfügbaren Commands.

| Command | Wirkung |
| :-- | :-- |
| `/add-dir <pfad>` | Weiteres Verzeichnis freigeben |
| `/background` | In den Hintergrund (`/bg`) |
| `/branch [name]` | Konversation verzweigen |
| ==`/btw`== `[frage]` | Nebenfrage, nicht im Verlauf |
| ==`/clear`== | Neue Konversation, Memory bleibt |
| `/code-review [level]` | Lokales Review, `ultra` für Cloud-Review (`/review`) |
| ==`/compact`== `[anweisung]` | Konversation zusammenfassen, Kontext freigeben |
| `/config [key=value]` | Settings öffnen oder direkt setzen |
| `/context` | Kontextbelegung anzeigen |
| `/copy [N]` | Letzte Antwort kopieren |
| `/diff` | Diff-Ansicht der Änderungen |
| ==`/doctor`== | Diagnose mit Fixes |
| `/effort [level]` | Denkaufwand setzen: `low`, `medium`, `high`, `xhigh`, `max` |
| `/export datei.md` | Konversation in Datei exportieren |
| `/fast [on\|off]` | Fast Mode (nur Opus) |
| `/goal "bedingung"` | Arbeiten, bis Bedingung erfüllt |
| ==`/init`== | `CLAUDE.md` erzeugen |
| ==`/insights`== | Bericht über letzte Sessions |
| `/loop 30m "prompt"` | Prompt im Intervall wiederholen |
| `/mcp` | MCP-Server verwalten |
| ==`/memory`== | Memory und Rules verwalten |
| ==`/model`== `[modell]` | Modell wechseln (`s`: nur Session) |
| `/permissions` | Berechtigungen verwalten |
| ==`/plan`== `[aufgabe]` | Plan Mode starten |
| ==`/plugin`== | Plugins verwalten |
| ==`/rename`== `<name>` | Session umbenennen |
| ==`/restart`== | Neu starten, Session bleibt |
| `/resume [session]` | Session fortsetzen |
| `/rewind` | Zu Checkpoint zurück (`/undo`) |
| `/sandbox` | OS-Sandbox konfigurieren |
| ==`/schedule`== | Cloud-Tasks planen |
| `/security-review` | Branch-Diff auf Sicherheitslücken prüfen |
| ==`/skills`== | Skills ein- und ausblenden |
| `/status` | Version, Modell, Konto |
| `/statusline` | Statuszeile einrichten |
| `/tasks` | Laufende Hintergrund-Tasks |
| `/teleport` | Cloud-Session ins Terminal holen (`/tp`) |
| ==`/usage`== | Kosten und Limits (`/cost`) |

## 2. CLI-Flags

In der Shell: `claude [flags] ["prompt"]`.

| Flag | Wirkung |
| :-- | :-- |
| `-p, --print` | Headless: ausgeben und beenden |
| `--output-format json\|stream-json` | Strukturierte Ausgabe (nur mit `-p`) |
| `--json-schema '<schema>'` | Validiertes JSON nach Schema (nur mit `-p`) |
| `--max-turns <n>` | Agentische Runden begrenzen (nur mit `-p`) |
| `--max-budget-usd <betrag>` | Kostenlimit in USD (nur mit `-p`) |
| `--model <modell>` | Modell, z. B. `sonnet`, `opus` |
| `--fallback-model sonnet,haiku` | Ersatzmodelle bei Überlast |
| `--effort <level>` | Denkaufwand für die Session |
| `--permission-mode <mode>` | `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions` |
| `--allowed-tools "Bash(git *)" "Read"` | Tools ohne Rückfrage erlauben |
| `--disallowed-tools "Edit"` | Tools verbieten |
| `--tools "Bash,Edit,Read"` | Verfügbare Built-in-Tools einschränken |
| `--add-dir ../lib` | Weitere Verzeichnisse freigeben |
| `--append-system-prompt "…"` | Text an den System-Prompt anhängen |
| `--system-prompt "…"` | System-Prompt komplett ersetzen |
| `--mcp-config ./mcp.json` | MCP-Server aus Datei laden |
| `--agent <name>` | Session mit bestimmtem Agent starten |
| `--settings <datei\|json>` | Zusätzliche Settings laden |
| `--bare` | Ohne Hooks, Skills, Plugins, MCP, Memory und `CLAUDE.md` |
| `--safe-mode` | Ohne eigene Anpassungen (Fehlersuche) |
| `--chrome` | Browser-Integration einschalten |
| `--fork-session` | Beim Fortsetzen neue Session-ID vergeben |
| `-d, --debug` | Debug-Ausgabe |
| `--dangerously-skip-permissions` | Keine Rückfragen, nur in Wegwerf-Containern |

## 3. Tastenkürzel

Im Claude-Prompt.

| Taste | Wirkung |
| :-- | :-- |
| `Esc` | Antwort abbrechen, Arbeit bleibt |
| `Esc` `Esc` | Eingabe löschen, leer: Rewind-Menü |
| `Shift+Tab` | Permission-Modus wechseln |
| `Ctrl+C` | Abbrechen, Eingabe leeren, 2× beendet |
| `Ctrl+D` | 2× bei leerer Eingabe: beenden |
| `Ctrl+B` | Laufendes in den Hintergrund |
| `Ctrl+O` | Transkript mit Tool-Details ein/aus |
| `Ctrl+R` | Verlauf rückwärts durchsuchen |
| `Ctrl+G` | Prompt im Standard-Editor öffnen |
| `Ctrl+S` | Prompt parken und zurückholen |
| ==`Ctrl+V`== | Bild einfügen (Windows: `Alt+V`) |
| `Ctrl+L` | Bildschirm neu zeichnen |
| `Option+P` / `Alt+P` | Modell wechseln |
| `Option+O` / `Alt+O` | Fast Mode ein/aus |
| `←` bei leerer Eingabe | Agent-Ansicht öffnen |

## 4. Eingabe

| Taste oder Präfix | Wirkung |
| :-- | :-- |
| ==`/`== am Anfang | Command oder Skill |
| ==`!`== am Anfang | Shell-Befehl, Claude sieht die Ausgabe |
| `@` | Datei oder Session erwähnen |
| ==`?`== bei leerer Eingabe | Hilfe zu Tastenkürzeln |
| ==`Tabulator`== | Vorgeschlagenen Prompt übernehmen |
| `\` + `Enter` | Neue Zeile, in jedem Terminal |
| ==`Shift+Enter`== | Neue Zeile |
| `Ctrl+J` | Neue Zeile als Fallback |
| `Ctrl+K` / `Ctrl+U` | Bis Zeilenende / Zeilenanfang löschen |
| `Ctrl+W` | Wort rückwärts löschen |
| `Ctrl+Y` | Gelöschten Text einfügen |
| `Ctrl+_` | Letzte Eingabeänderung rückgängig |

`/terminal-setup` aktiviert `Shift+Enter` in VS Code, Cursor, Zed und Alacritty. `Option`-Kürzel auf macOS brauchen «Option als Meta». Eigene Kürzel: `/keybindings`.

## 5. Modi

### Permission-Modi

| Modus | Verhalten |
| :-- | :-- |
| `default` / `manual` | Fragt bei allem nicht Erlaubten |
| `acceptEdits` | Dateiänderungen ohne Rückfrage |
| `plan` | Nur planen, keine Codeänderungen |
| `auto` | Risikoarmes automatisch, fragt bei Riskantem |
| `dontAsk` | Verweigert alles nicht Erlaubte |
| `bypassPermissions` | Keine Rückfragen, nur in isolierten Umgebungen |

Standard: interaktiv `auto`, mit `claude -p` `default`. Wechsel per `Shift+Tab`, `--permission-mode` oder `permissions.defaultMode`. Plan Mode isoliert nicht technisch, dafür braucht es Sandbox und Deny-Regeln.

### Effort und Thinking

| Level | Einsatz |
| :-- | :-- |
| `low` | Schnell, wenig Denkaufwand |
| `medium` | Ausgewogen, Standard bei Opus, Sonnet und Haiku 5.5 |
| `high` | Planung und Review |
| `xhigh` | Tiefer, mehr Tokens |
| `max` | Maximum, gilt nur für die Session |

`/effort auto` stellt den Modellstandard her. `ultrathink` im Prompt gibt einem einzelnen Turn mehr Denkaufwand, «think hard» wirkt nicht. Der niedrigste Level, der reicht, spart Zeit und Tokens.

### Fast Mode

Gleiches Opus-Modell, bis 2,5-mal schneller, teurer pro Token. Nur Opus 5.5, 5 und 4.8, nicht auf Bedrock, Vertex und Foundry. Schalter: `/fast` oder `Option+O`.

### Hintergrund und Workflows

| Mittel | Zweck |
| :-- | :-- |
| `Ctrl+B` | Laufendes in den Hintergrund |
| `/background` | Konversation abkoppeln |
| ==`/fork`== `[prompt]` | Kopie als Hintergrund-Session im Worktree |
| `/goal` | Ziel über mehrere Turns |
| `/loop` | Wiederholt in offener Session, max. 7 Tage |
| ==`/schedule`== | Zeitgesteuert in der Cloud |
| `/workflows` | Multi-Agent-Läufe ansehen |

## 6. Konfiguration

### Settings-Dateien

| Ebene | Datei |
| :-- | :-- |
| User | `~/.claude/settings.json` |
| Projekt (geteilt) | `.claude/settings.json` |
| Projekt (privat) | `.claude/settings.local.json` |
| Managed (macOS) | `/Library/Application Support/ClaudeCode/` |
| Managed (Linux, WSL) | `/etc/claude-code/` |

Rangfolge: Managed → `--settings` → local → project → user. Listen wie `permissions.allow` werden zusammengeführt. `~/.claude.json` ist keine Settings-Datei, dort liegen Zustand, Sessions und User-MCP.

### Anweisungsdateien

| Datei | Gilt für |
| :-- | :-- |
| `~/.claude/CLAUDE.md` | Dich, in allen Projekten |
| `./CLAUDE.md` oder `./.claude/CLAUDE.md` | Das Team, per Git geteilt |
| `./CLAUDE.local.md` | Dich, nur dieses Projekt (in `.gitignore`) |
| `.claude/rules/**/*.md` | Modulare Projektregeln, optional per `paths` auf Dateien begrenzt |
| `~/.claude/rules/**/*.md` | Persönliche Regeln, vor den Projektregeln geladen |

Alle Dateien werden kombiniert, keine überschreibt eine andere. `CLAUDE.md` in Unterordnern lädt erst bei Bedarf. `@pfad` importiert eine Datei. Ohne `CLAUDE.md` gilt `AGENTS.md`. Das ist Kontext, keine Sicherheitsgrenze.

### Auto-Memory

Claude merkt sich Arbeitswissen in `~/.claude/projects/<projekt>/memory/`, geladen werden 200 Zeilen oder 25 KB von `MEMORY.md`. Verwalten mit `/memory`, aus mit `"autoMemoryEnabled": false`. Teamregeln gehören in `CLAUDE.md`.

### Nützliche Umgebungsvariablen

| Variable | Wirkung |
| :-- | :-- |
| `ANTHROPIC_API_KEY` | API-Key, hat Vorrang vor dem Login |
| `ANTHROPIC_MODEL` | Modell, schlägt jede Setting |
| `CLAUDE_CODE_USE_BEDROCK=1` | Amazon Bedrock als Provider |
| `CLAUDE_CODE_USE_VERTEX=1` | Google Vertex AI als Provider |
| `BASH_DEFAULT_TIMEOUT_MS` | Timeout für Shell-Befehle |
| `MAX_MCP_OUTPUT_TOKENS` | Grenze für MCP-Ausgaben (Standard 25'000) |
| `HTTPS_PROXY`, `NO_PROXY` | Proxy-Routing |
| ==`DISABLE_TELEMETRY=1`== | Telemetrie aus |

Auch unter `env` in `settings.json` setzbar. Secrets nie einchecken.

## 7. Sessions und Cloud

In der Shell.

| Befehl | Wirkung |
| :-- | :-- |
| `claude -c` | Letzte Session fortsetzen (==`/resume`==) |
| `claude -r [name]` | Session wählen und fortsetzen |
| `claude -n <name>` | Session benennen (==`/rename`==) |
| `claude agents` | Dashboard aller Sessions (`←`) |
| `claude --bg "…"` | Im Hintergrund starten (==`/bg`==) |
| `claude attach <id>` | Hintergrund-Session öffnen |
| `claude --cloud "…"` | Cloud-Session starten |
| `claude --teleport` | Cloud-Session ins Terminal holen (`/teleport`) |
| `claude remote-control` | Für Web/Mobile freigeben (==`/remote-control`==) |

Cloud klont den Remote-Branch, vorher pushen.

<!-- spalte -->
## 8. Erweitern

### Subagents

Eigener Prompt, eigene Tools, eigener Kontext. Eingebaut: **Explore** und **Plan** (nur lesend), **General-purpose**.

| Ort | Geltung |
| :-- | :-- |
| `.claude/agents/<name>.md` | Dieses Projekt |
| `~/.claude/agents/<name>.md` | Alle deine Projekte |
| `--agents '<json>'` | Nur diese Session |
| `<plugin>/agents/` | Wo das Plugin aktiv ist |

```markdown
---
name: code-reviewer
description: Prüft Code auf Qualität. Nach Codeänderungen proaktiv einsetzen.
tools: Read, Grep, Glob
model: sonnet
---
Du bist Code-Reviewer. Analysiere den Code und gib strukturiertes Feedback.
```

Pflicht sind `name` und `description`, optional unter anderem `tools`, `model`, `effort`, `permissionMode`, `isolation: worktree`, `background`. Aufruf mit `@agent-name`, `claude --agent <name>` oder im Prompt. Eine Aufgabe pro Agent, wenige Tools.

### Skills

Anweisungen in einer `SKILL.md`. Claude nutzt sie selbst, oder du rufst `/skill-name` auf.

| Ort | Geltung |
| :-- | :-- |
| `~/.claude/skills/<name>/SKILL.md` | Alle deine Projekte |
| `.claude/skills/<name>/SKILL.md` | Dieses Projekt |
| `<plugin>/skills/<name>/SKILL.md` | Wo das Plugin aktiv ist |

```markdown
---
name: fix-issue
description: GitHub-Issue beheben
disable-model-invocation: true
allowed-tools: Bash(gh *)
---
Behebe Issue $ARGUMENTS nach unseren Standards.
Issue-Text: !`gh issue view $ARGUMENTS`
```

`$ARGUMENTS`, `$0`, `$1` sind Argumente. `` !`befehl` `` fügt Shell-Ausgabe ein. `context: fork` startet den Skill als Subagent. `disable-model-invocation: true` erlaubt nur den manuellen Aufruf. `/skill-doctor` zeigt die Kontextkosten.

### Plugins

Bündeln Skills, Agents, Hooks, MCP- und LSP-Server.

| Befehl | Wirkung |
| :-- | :-- |
| ==`/plugin`== | Plugin-Manager öffnen |
| `/plugin marketplace add <owner>/<repo>` | Marketplace hinzufügen |
| `/plugin install <plugin>@<marketplace>` | Plugin installieren |
| `/plugin enable\|disable <plugin>@<marketplace>` | Ein- oder ausschalten |
| ==`/reload-plugins`== | Änderungen ohne Neustart übernehmen |
| `claude plugin init <name>` | Neues Plugin anlegen |
| `claude plugin validate ./plugin` | Plugin prüfen |

Struktur: `.claude-plugin/plugin.json`, `agents/`, `skills/`, `hooks/hooks.json`, `.mcp.json`, `bin/`. Mods laufen ohne Sandbox, nur aus vertrauenswürdigen Quellen installieren.

<!-- linkedin -->
<!-- spalte -->
## 9. MCP

| Befehl | Wirkung |
| :-- | :-- |
| `claude mcp list` | Server auflisten und prüfen |
| `claude mcp add <name> -- <cmd> [args]` | Lokalen stdio-Server hinzufügen |
| `claude mcp add --transport http <name> <url>` | Remote-Server hinzufügen |
| `claude mcp login <name>` | OAuth abschliessen |
| `claude mcp get <name>` | Details eines Servers |
| `claude mcp remove <name>` | Server entfernen (vorher `logout`) |
| `/mcp reconnect all` | Fehlgeschlagene Server neu verbinden |

| Scope | Flag | Ablage |
| :-- | :-- | :-- |
| Local (Standard) | `-s local` | `~/.claude.json`, nur dieses Projekt |
| User | `-s user` | `~/.claude.json`, alle Projekte |
| Project | `-s project` | `.mcp.json` im Repo, braucht Freigabe |

Tool-Namen: `mcp__server__tool`, etwa `--allowed-tools "mcp__github__*"`. Remote-Einträge in `.mcp.json` brauchen `type` (`http`, `sse`, `ws`). Secrets als `${VAR}`. Jeder Server kostet Kontext.

### Worktrees

`claude -w <name>` legt `.claude/worktrees/<name>/` auf neuem Branch an (in `.gitignore` aufnehmen). `.worktreeinclude` kopiert ignorierte Dateien wie `.env` mit. `claude -w "#1234"` zweigt von einem Pull Request ab.

## 10. Troubleshooting

### Fehlersuche

| Befehl | Zweck |
| :-- | :-- |
| `which -a claude` | Mehrfachinstallationen finden |
| `claude doctor` | Diagnose von Installation und Settings |
| `claude update` | Update suchen und installieren |
| ==`/doctor`== | Diagnose in der Session, mit Reparaturvorschlägen |
| `/status` | Aktiver Login und Settings-Quellen |
| `claude --debug` | Mit Debug-Log starten |
| `/debug [problem]` | Logging starten, Claude liest das Log |
| `claude --safe-mode` | Ohne eigene Anpassungen starten |
| `claude --debug='mcp'` | MCP-Verbindungen debuggen |
| `/feedback` | Problem an Anthropic melden |

Nach PATH-Änderungen genügt ein neues Terminal. In VS Code oder JetBrains den Editor neu starten.

### Wichtige Pfade

| Was | Wo |
| :-- | :-- |
| Programm | `~/.local/bin/claude` |
| Settings | `~/.claude/settings.json` |
| Zustand, Sessions, Caches | `~/.claude/` |
| Globaler Zustand und User-MCP | `~/.claude.json` |
| Debug-Logs | `~/.claude/debug/<session-id>.txt` |
| Credentials | macOS Keychain, sonst `~/.claude/.credentials.json` |
| Projekt-MCP | `.mcp.json` |

[^1]: Stand 24. November 2026. Übersetzt und gekürzt aus [zebbern/claude-code-guide](https://github.com/zebbern/claude-code-guide) (MIT-Lizenz). Massgebend ist die installierte Version: `claude --help` und `/` im Prompt zeigen, was tatsächlich verfügbar ist. Inoffizielles Cheatsheet, nicht von Anthropic herausgegeben. Claude und das Claude-Logo sind Marken von Anthropic.
