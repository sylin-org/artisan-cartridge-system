# ADR 0013 — Persist every engineering iteration

Status: Accepted
Date: 2026-12-05

## Context
The project is developed collaboratively across chat and local tools. Uncommitted CAD and test evidence risk becoming fragmented.

## Decision
Commit and push the results of each engineering iteration. Keep current normative documentation greenfield, rationale in ADRs, and experimental source and evidence in revision-specific engineering directories. Report commit identity, what is actually pushed, and any missing binary dependencies or assets.

## Consequences
Each iteration must distinguish source, generated CAD, render, test evidence and physical validation. Do not imply successful upload or reproducibility when input files are absent. Preserve failed experiments and unresolved design issues. This policy does not authorize publishing unrelated personal material or third-party assets.
