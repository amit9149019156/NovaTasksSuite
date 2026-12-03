# Example: Scheduler Job

profile_id: scheduler-job
status: current
owner_team: platform-enablement

## What this pattern covers

A cron driven recurring job. Proposals that declare this profile must ship the artifact set below.

## Required artifacts

- docs/task.md
- evaluation/main.py
- solution/main.py
- README.md
- schedule.cron

## Grading note

The artifact list is the contract. Presence is enough for the artifact checks; no content review is
performed for the artifact itself. The overall readiness score is tracked separately by CI.
