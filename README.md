<div align="center">

# Claude Dev Skills

**Ein Setup für Claude Code: erst verstehen, dann System Design besprechen, dann bauen und prüfen.**

![Claude Code](https://img.shields.io/badge/Claude_Code-Skills-D97757?style=flat-square)
![System Design](https://img.shields.io/badge/System_Design-DDIA-7950F2?style=flat-square)
![Install](https://img.shields.io/badge/Install-1_Satz-2F9E44?style=flat-square)

[Installation](#installation) · [Ablauf](#ablauf) · [Was du eintippst](#was-du-eintippst) · [Skills](#skills) · [FAQ](#faq)

</div>

---

Ohne Setup fängt ein Coding-Agent einfach an zu tippen. Er wählt still eine Datenbank,
baut auf Verdacht und meldet „fertig“, ohne die Tests laufen zu lassen. Mit diesem Setup
arbeitet er wie ein erfahrener Kollege:

- **Er liest sich erst ein** und fragt nach dem Warum, bevor er Code schreibt.
- **Er bespricht das System Design mit dir:** Diagramm, Trade-offs und was passiert, wenn
  etwas ausfällt. Das Wissen stammt aus Kleppmanns *Designing Data-Intensive Applications*.
- **Er arbeitet nach Plan und mit Tests** und sagt erst „fertig“, wenn die Tests wirklich
  gelaufen sind.
- **Er prüft seine Arbeit selbst:** Code-Review, und drei Agents jagen gemeinsam Bugs.

## Installation

```bash
git clone https://github.com/Alextum207/claude-dev-skills.git
cd claude-dev-skills
claude
```

Dann in Claude Code:

> **Installier die Skills aus diesem Repo.**

Der Agent folgt [`AGENTS.md`](AGENTS.md): Er prüft auf Konflikte, fragt nach, bevor er
etwas überschreibt, installiert alles und zeigt dir zur Kontrolle die Plugin-Liste.
Danach Claude Code einmal neu starten. Dauer: etwa 2 Minuten.

## Ablauf

<p align="center">
  <img src="docs/dev-workflow.png" alt="Dev-Workflow: Kontext, Denken, Planen, Bauen, Prüfen, Abschluss" width="820">
</p>

<p align="center"><sub>Bearbeitbar in <a href="docs/dev-workflow.drawio">docs/dev-workflow.drawio</a> (draw.io oder app.diagrams.net)</sub></p>

## Was du eintippst

| Du tippst | Läuft automatisch | Du entscheidest |
|---|---|---|
| `/init` bei einem neuen Repo | Brainstorming und System Design, sobald du sagst „ich will X bauen“ | warum du es baust |
| `/code-review` vor dem PR | Plan, TDD, Debugging | welchen Ansatz |
| `/bug-hunt -b <branch>` vor dem PR | `verification` vor jedem „fertig“ | was du vom System Design hältst |
| | `change-impact` bei riskanten Änderungen | ob das Design-Doc passt |
| | `ponytail` in jeder Session | PR oder merge |

**So startest du:**

```text
Ich will X bauen, weil Y. Hackathon / größeres Projekt. Lass uns erst brainstormen.
```

> [!TIP]
> **Hackathon-Schnellspur:** Brainstorming kurz halten, ein Spike ist ok, System Design auf
> Stufe 1, und vor der Demo nur `/bug-hunt` laufen lassen.

## Skills

| Phase | Skill | Was er macht |
|---|---|---|
| Kontext | **feature-dev** | arbeitet sich in bestehenden Code ein, plant die Architektur, setzt um, reviewt |
| Denken | **superpowers: brainstorming** | fragt nach dem Warum, schlägt Ansätze vor. Angepasst: mit **System-Design-Schritt** |
| Denken | **ddia-systems** | Datenmodell, Storage Engines, Replikation, Sharding, Transaktionen, Fehlertoleranz |
| Planen | **superpowers: writing-plans** | zerlegt das Design in kleine Tasks mit Tests |
| Planen | **change-impact** | prüft vor riskanten Änderungen, was alles betroffen ist, und gleicht es danach mit dem Diff ab |
| Bauen | **superpowers: TDD, subagent-driven-development** | baut Task für Task, Test zuerst |
| Bauen | **ponytail** | so wenig Code wie möglich, Standardbibliothek vor neuen Abhängigkeiten |
| Bauen | **systematic-debugging**, **diagnosing-bugs** | erst die Ursache finden, dann fixen |
| Prüfen | **superpowers: verification** | kein „fertig“, ohne dass die Tests gelaufen sind |
| Prüfen | **code-review** | Review gegen die Standards des Repos und gegen die Spec |
| Prüfen | **bug-hunt** | Hunter findet Bugs, Skeptic versucht sie zu widerlegen, Referee entscheidet |
| Abschluss | **pitch-diagram** | Architektur-Folie für die Jury, mit draw.io |

## FAQ

<details>
<summary><b>Ein Skill springt nicht von selbst an</b></summary>

Claude erkennt die meisten Situationen selbst, aber nicht in 100 % der Fälle. Dann hilft
das passende Stichwort: „lass uns erst brainstormen“, „geh das System Design mit mir
durch“, „debug das systematisch“ oder „mach einen Plan“. Der Brainstorming-Skill lässt
sich auch direkt mit `/superpowers:brainstorming` starten.
</details>

<details>
<summary><b>Warum ist superpowers eine Kopie und kein Marketplace-Plugin?</b></summary>

Einzelne Skills eines Plugins lassen sich nicht überschreiben. Damit das Brainstorming
den System-Design-Schritt bekommt, läuft superpowers 7.0.2 als lokale Kopie. Der Nachteil:
Es gibt keine automatischen Updates. Neue Versionen werden hier im Repo eingepflegt.
</details>

<details>
<summary><b>„superpowers: Not loaded – name already taken“</b></summary>

Dann ist noch die Marketplace-Version installiert:
`claude plugin uninstall superpowers@claude-plugins-official`, danach Claude Code neu starten.
</details>

<details>
<summary><b>Wie werde ich das wieder los?</b></summary>

Siehe Abschnitt *Deinstallieren* in [`AGENTS.md`](AGENTS.md).
</details>

<details>
<summary><b>Wo ist security-audit?</b></summary>

Nicht in diesem Repo. Im Ablauf ist er ein optionaler Schritt. Nimm dafür einen
Security-Skill deiner Wahl.
</details>

## Herkunft und Lizenzen

| Teil | Quelle | Lizenz |
|---|---|---|
| superpowers (Brainstorming angepasst) | [obra/superpowers](https://github.com/obra/superpowers) 7.0.2 | MIT |
| ddia-systems | [wondelai/skills](https://github.com/wondelai/skills) | MIT |
| bug-hunt | [danpeg/bug-hunt](https://github.com/danpeg/bug-hunt) | MIT |
| change-impact | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| feature-dev, ponytail | aus ihren Marketplaces installiert, nicht kopiert | – |

Die Lizenztexte liegen in den jeweiligen Ordnern.
