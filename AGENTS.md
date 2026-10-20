# Course repository instructions

- This repository contains a Korean winter-course syllabus, templates and a local Mock starter.
- Read `docs/syllabus.md`, `docs/harness-engineering.md`, and the relevant PRD/LLD before changing a feature.
- Keep actual VOD minutes, recognized instructional units and classroom clock time distinct.
- Preserve weekly continuity: V01–03 → L1, V04–06 → L2, V07–09 → L3.
- Work on one acceptance criterion at a time. Keep scope and evaluation criteria explicit.
- Run `python scripts/check_course.py` and `python -m unittest discover -s tests -v` after code or curriculum data changes.
- For runtime changes, also run `python -m starter.evaluate` and inspect actual outcomes.
- Do not weaken tests or relabel Mock results as real model performance to claim completion.
- Keep the starter network-free by default. Provider integration is an explicit extension.
- Keep secrets, private administration, raw student data and generated traces out of version control.
- Record commands, observed outcomes, remaining work and handoff context in a project progress log when developing a student project.
- Do not add dependencies, paid calls, deployment or multi-agent orchestration unless the task requires them.
