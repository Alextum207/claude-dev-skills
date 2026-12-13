# AGENTS.md – Installationsanleitung für den Agent

Du bist ein Coding-Agent (Claude Code), und dein Mensch möchte diese Skills installieren.
Arbeite die Schritte der Reihe nach ab. Zeig nach jedem Schritt kurz, was du gemacht hast.
Überschreib nichts, ohne vorher zu fragen.

`~/.claude` ist unter Windows `%USERPROFILE%\.claude`. Die Befehle unten sind Bash
(unter Windows geht Git Bash). In PowerShell nimm `Copy-Item -Recurse` statt `cp -r`.

## 0. Voraussetzungen prüfen

```bash
claude --version   # Claude Code muss installiert sein
git --version
```

Das Repo muss lokal geklont sein. Alle Pfade unten gehen vom Repo-Ordner aus.

## 1. Konflikte prüfen, bevor du kopierst

```bash
ls ~/.claude/skills 2>/dev/null
claude plugin list
```

- Liegt in `~/.claude/skills/` schon ein Ordner mit demselben Namen wie einer in `skills/`
  (zum Beispiel `code-review`), dann **frag deinen Menschen**, ob du ihn ersetzen sollst.
  Wenn ja: Mach vorher eine Sicherung (`mv <ordner> <ordner>.bak`).
- Ist `superpowers@claude-plugins-official` installiert, muss es weg (Schritt 3). Sag deinem
  Menschen vorher, dass diese Version hier eine angepasste Kopie ist und ohne
  Auto-Updates läuft.

## 2. Skills kopieren

```bash
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
```

Das installiert:

| Skill | Wofür | Start |
|---|---|---|
| `ddia-systems` | Datenbank-, Skalierungs- und Konsistenz-Entscheidungen nach Kleppmanns *Designing Data-Intensive Applications* | automatisch |
| `change-impact` | prüft vor riskanten Änderungen, was sie alles betreffen | automatisch |
| `diagnosing-bugs` | Debug-Schleife für schwierige Bugs und Performance-Probleme | automatisch |
| `code-review` | Review gegen die Standards des Repos und gegen die Spec | `/code-review` |
| `bug-hunt` | 3 Agents (Hunter, Skeptic, Referee) suchen Bugs und prüfen sich gegenseitig | nur `/bug-hunt` |
| `pitch-diagram` | Architektur-Folien für Hackathon-Pitches mit draw.io | automatisch |

## 3. superpowers (angepasste Version) installieren

Die Version in `plugins/superpowers` ist superpowers 7.0.2. Darin ist der
Brainstorming-Skill um einen **System-Design-Schritt** erweitert. Weil sich ein einzelner
Skill eines Plugins nicht überschreiben lässt, läuft das ganze Plugin als lokale Kopie.

```bash
# nur falls vorhanden: die Marketplace-Version entfernen, sonst lädt die lokale Kopie nicht
claude plugin uninstall superpowers@claude-plugins-official

cp -r plugins/superpowers ~/.claude/skills/superpowers
```

## 4. Plugins aus dem Marketplace installieren

```bash
# Marketplace hinzufügen; meldet er "already", stattdessen: claude plugin marketplace update claude-plugins-official
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install feature-dev@claude-plugins-official

claude plugin marketplace add DietrichGebert/ponytail
claude plugin install ponytail@ponytail
```

`ponytail` hält den Code klein und schaltet sich bei jeder Session automatisch ein.
Falls dein Mensch das nicht will, lass es weg und sag es ihm. Der Hinweis
„userConfig options not yet set“ ist harmlos: Das Plugin läuft mit Standardwerten.

## 5. Prüfen

```bash
claude plugin list
ls ~/.claude/skills
```

Erwartet:

- `superpowers@skills-dir` mit Version `7.0.2-alex.1` und Status **loaded**
- `feature-dev@claude-plugins-official` und `ponytail@ponytail` mit Status **enabled**
- In `~/.claude/skills`: `bug-hunt`, `change-impact`, `code-review`,
  `ddia-systems`, `diagnosing-bugs`, `pitch-diagram`, `superpowers`

Steht bei superpowers „Not loaded – the name superpowers is already taken“, dann ist
noch die Marketplace-Version installiert. Wiederhole Schritt 3.

Zeig deinem Menschen die Ausgabe von `claude plugin list`.

## 6. Abschluss

Sag deinem Menschen:

1. Claude Code einmal neu starten, damit alles geladen wird.
2. Zum Start einfach schreiben: *„Ich will X bauen, weil Y. Lass uns erst brainstormen.“*
3. Den Ablauf zeigt die README (Diagramm). Selbst eintippen muss man nur `/init`
   (neues Repo), `/code-review` und `/bug-hunt -b <branch>`.

## Optional

- `pitch-diagram` braucht den **draw.io-Connector** in Claude (claude.ai → Connectors).

## Deinstallieren

```bash
cd ~/.claude/skills && rm -rf bug-hunt change-impact code-review ddia-systems diagnosing-bugs pitch-diagram superpowers
claude plugin uninstall feature-dev@claude-plugins-official
claude plugin uninstall ponytail@ponytail
```
