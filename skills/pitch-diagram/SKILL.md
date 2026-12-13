---
name: pitch-diagram
description: Builds architecture diagrams for pitch slides that non-technical judges and clients understand, with the draw.io MCP (create_diagram, XML). Reads the code first and checks every arrow against it, keeps to about 10 boxes and 8 arrows, numbers the stations, colours by meaning (AI / deterministic safety / plain code) and saves a .drawio file for slide export. Also reviews an existing diagram (Gemini, Mermaid, screenshot) against the code. Use when the user wants an architecture picture, a "how it works" slide, a technical explanation for a pitch or a follow-up with a jury or client, says "die checken das nicht", "zu unübersichtlich", "mach das mit draw.io", or sends a diagram and asks "stimmt das?".
---

# Pitch diagram

## Trigger
- Architecture or "so funktioniert's" picture for a pitch deck, a LinkedIn or email follow-up, or a jury.
- Reviewing a diagram someone else generated (Gemini, Mermaid, screenshot) against the real code.
- **Not** for sequence diagrams, Gantt, org charts or diagrams with no code behind them; use draw.io or Mermaid directly.

## Steps
1. **Read the code before drawing.** Find the entry points (server, routes, MCP tools), the module that talks to the LLM, the module that guards data, and the stores. Write down every real call as `A → B (file:line)`. An arrow without such a line is not drawn.
2. **Ask one question: what is the single argument?** Example: "the AI writes, but fixed code decides who sees what". This box gets the highlight. If the user doesn't know, propose one from the code and say so.
3. **Cut to the pitch picture:**
   - at most 10 boxes and 8 arrows; group with titled containers, one arrow to a container instead of one per child;
   - 3 to 4 stations numbered ① to ④, read from top to bottom (who asks → entry → core → data), LLM provider to the side;
   - labels in everyday language, file name only small in brackets (`Zugriffsschicht (core.py)`);
   - colours carry meaning, with a one-line legend: orange `#FFF0E5/#F0B48A` = AI, green `#E7F6EC/#1E7F3E` `strokeWidth=3` = deterministic safety boundary, blue (`role=step`) = plain code, purple (`role=data`) = data;
   - modules left out (token forecast, user DB …) are named in the reply, not drawn.
4. **Draw it:** call `get_drawio_reference` (format `xml`) once, then `create_diagram` with `xml`. Arrows point in call direction (caller → callee). Language of labels = language of the user.
5. **Check before showing:** save the XML to `<repo>/docs/diagrams/<name>.drawio` (wrap it as `<mxfile><diagram name="Page-1">…</diagram></mxfile>`), then run `python ~/.claude/skills/pitch-diagram/check_diagram.py <file>`. Fix and redraw until it prints `OK`. Then compare every arrow with the list from step 1.
6. **Deliver three things:** the diagram, the one-sentence argument, and one concrete example the listener can trace with a finger (e.g. "user X asks for client Y's prices → green box answers 'not found'"). Tell the user how to export: open the `.drawio` in app.diagrams.net or draw.io desktop → File → Export as → PNG (300 % zoom, transparent off) or SVG.
7. **Offer the backup picture:** a detailed version (all modules, real routes) for the "how exactly?" question, as a backup slide. Same arrow check, no box limit, but still no arrow without a code line.

## Edge cases
- **Reviewing someone else's diagram:** list errors by severity. Typical: LLM arrow on a deterministic module, data hanging under the wrong module, reversed arrows, orphan modules, "services/APIs" that are really modules in one process, the core component (e.g. MCP/agent) missing. Then give a fixed diagram instead of a prompt for another generator: each regeneration adds new errors.
- **No code available:** draw only from the user's description and label the picture "Konzept" so nobody takes it for the real build.
- **More than 10 boxes really needed:** split into a pitch picture and a backup picture; never shrink the font.
- **check_diagram.py missing Python:** count boxes and arrows by hand from the XML.

## Success metric
- Every arrow maps to a call in the code (list from step 1).
- `check_diagram.py` prints `OK` (≤ 10 boxes, ≤ 8 arrows, no dangling edge, legend present).
- Exactly one highlighted box; numbering ① … present; reply contains the one sentence and the traceable example.

## Evaluation
- Run `check_diagram.py` on the saved file and show its output.
- Show the arrow list `A → B (file:line)` next to the diagram.
- Ask: can someone who never saw the code retell the example using only the picture? If not, cut further.
