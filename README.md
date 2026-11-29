# OpenProblemLab

**Exploring the unsolved. Advancing the known.**

An independent, AI-assisted research initiative founded by Albin Weiß, working on open problems
in mathematics, computer science, medicine and other sciences.

*Eine unabhängige, KI-gestützte Forschungsinitiative, gegründet von Albin Weiß. Sie bearbeitet
offene Probleme aus Mathematik, Informatik, Medizin und anderen Wissenschaften.*

## Ergebnisse · Results

| Problem | Status | Gefunden · Found | Paper |
|---|---|---|---|
| **Erdős-Problem #817: der Wert g₃(7)**<br>*Erdős problem #817: the value g₃(7)* | **GELÖST** · SOLVED<br>KI-geprüft · AI-checked | **g₃(7) = 474**, mit eindeutiger Menge {302, 409, 447, 459, 465, 466, 474}. Bekannt war nur 419 ≤ g₃(7) ≤ 504.<br>*Unique extremal set; only 419 ≤ g₃(7) ≤ 504 was known.* | [DE](Mathematics/Erdos-817-Ternary-Sum-Sets/Research-DE.pdf) · [EN](Mathematics/Erdos-817-Ternary-Sum-Sets/Research-EN.pdf) |
| **Erdős-Problem #817: der Wert g₃(8)**<br>*Erdős problem #817: the value g₃(8)* | **SCHRANKE VERBESSERT** · BOUND IMPROVED | **g₃(8) ≤ 1368** statt 1422, durch die Menge {894, 1196, 1303, 1341, 1353, 1359, 1360, 1368}. Exakter Wert offen.<br>*Down from 1422; exact value open.* | – |
| **Überdeckungssysteme (IRDCS): Gibt es eine Kehrwertsumme unter 0,98?**<br>*Covering systems (IRDCS): can the reciprocal sum be below 0.98?* | **GELÖST: Nein** · SOLVED: no<br>Kandidat, KI-geprüft · candidate, AI-checked | **Jedes System hat Kehrwertsumme ≥ 0,98241.** Ein Wert unter 0,98 ist unmöglich.<br>*Every system has reciprocal sum ≥ 0.98241.* | [DE](Mathematics/IRDCS-Reciprocal-Sum/Research-DE.pdf) · [EN](Mathematics/IRDCS-Reciprocal-Sum/Research-EN.pdf) |
| **Überdeckungssysteme (IRDCS): kleinste bekannte Kehrwertsumme**<br>*Covering systems (IRDCS): smallest known reciprocal sum* | **REKORD VERBESSERT** · RECORD IMPROVED | **0,987289** (Länge 45) statt 0,987952. Der wahre Grenzwert liegt zwischen 0,98241 und 0,98729 und ist offen.<br>*Down from 0.987952; the true infimum is open.* | im selben Paper · same paper |
| **Erdős-Problem #160: Färbungen arithmetischer Folgen, h(n)**<br>*Erdős problem #160: colourings of arithmetic progressions, h(n)* | **IN ARBEIT** · IN PROGRESS | Noch nichts Neues. Das Programm reproduziert die bekannten Sprungstellen der Folge.<br>*Nothing new yet; the program reproduces the known jumps of the sequence.* | – |

**Stand · As of 2026-11-29:** 2 Fragen gelöst (KI-geprüft), 2 Schranken verbessert, 1 in Arbeit;
keines der Ergebnisse von Menschen geprüft. · *2 questions solved (AI-checked), 2 bounds improved,
1 in progress; none checked by humans.*

## Wie verlässlich ist das? · How reliable is this?

**Kein Ergebnis hier wurde bisher von einem Menschen geprüft.** Die Forschung – Problemwahl,
Beweise, Programme, Rechnungen und Texte – wird von KI-Agenten (Claude, Anthropic) durchgeführt.
Albin Weiß initiiert und koordiniert das Projekt. Jedes Ergebnis wird vor der Veröffentlichung von
einem getrennten KI-Agenten angegriffen und von einem weiteren unabhängig nachgerechnet. Das ist
keine Fachbegutachtung. Jedes Paper nennt genau, was geprüft wurde und was offen bleibt.

*No result here has been checked by a human yet. The research is carried out by AI agents (Claude,
Anthropic); Albin Weiß initiates and coordinates the project. Each result is attacked by a separate
AI agent and recomputed independently by another before publication. That is not peer review.
Every paper states exactly what was checked and what remains uncertain.*

Hinweise zu einzelnen Ergebnissen · *Notes on individual results:*

- **g₃(7):** Der Wert 474 stand bereits als unbegründeter, ungeprüfter Entwurf im OEIS. Wir
  beanspruchen eine unabhängige, belegte Bestimmung, nicht die Priorität für die Zahl.
  *The value had appeared as an unjustified OEIS draft; we do not claim priority for the number.*
- **IRDCS:** Die Beweismethode und eine erste Schranke (0,9812385) hat Albin Weiß mit ChatGPT
  erarbeitet; die schärfere Schranke und die Minima entstanden hier. Die Ausgangsfrage (laut
  Mitteilung von G. Myerson auf MathOverflow) konnten wir nicht im Original lesen.
  *Method and a first bound were obtained by Albin Weiß with ChatGPT; we could not read the
  original question.*

Fehler gefunden? Bitte ein Issue eröffnen. · *Found an error? Please open an issue.*

## Aufbau · Layout

Jeder Problemordner enthält die beiden Paper (`Research-DE.pdf`, `Research-EN.pdf`) und einen
Ordner `source/` mit Programmen, Daten und LaTeX-Quellen zum Nachrechnen. Weitere
Kandidatenprobleme stehen in [.research/catalog.md](.research/catalog.md).

*Each problem folder holds the two papers and a `source/` folder with programs, data and LaTeX
sources for reproduction. Further candidate problems are listed in the catalog.*
