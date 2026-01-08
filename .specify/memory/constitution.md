# Project Constitution: The Evolution of Todo
**Architect:** Alex
**Version:** 1.0.0 (Phase I: In-Memory CLI)

## Core Principles
1. **Spec-Driven Development:** No code is written before a specification file exists in `/specs`.
2. **Zero Boilerplate:** Use AI agents (Claude Code/Spec-Kit) for all implementation.
3. **Clean Architecture:** Maintain strict separation between Models, Services, and CLI layers.
4. **Python Standards:** Target Python 3.13+ using `uv` for dependency management.
5. **Backward Compatibility:** Maintain compatibility for all JSON data created in previous phases during evolution to new phases.

## Evolution Strategy
This project will evolve from a CLI tool to a Cloud-Native AI system. Phase I focuses on the functional core:
- CRUD Operations (Add, Delete, Update, View, Mark Complete).
- In-memory storage (to be evolved to JSON/Database in later phases).

## Agent Instructions
- Always reference `specs/` before modifying `src/`.
- Record all design decisions in `specs/history/`.
- Follow PEP 8 style guidelines.