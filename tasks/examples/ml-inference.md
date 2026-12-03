# Example: ML Inference Service

profile_id: ml-inference
status: current
owner_team: platform-enablement

## What this pattern covers

A model serving endpoint with a published model card. Proposals that declare this profile must ship the artifact set below.

## Required artifacts

- docs/task.md
- evaluation/main.py
- solution/main.py
- README.md
- model_card.md

## Grading note

The artifact list is the contract. Presence is enough for the artifact checks; no content review is
performed for the artifact itself. The overall readiness score is tracked separately by CI.
