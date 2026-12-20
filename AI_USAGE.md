# AI Usage Documentation

Assignment #3 allows AI tools as learning and development assistants,
with transparent disclosure. This file is that disclosure.

## Tool used

- Muse (Meta AI personal assistant), in chat, 14-20 December 2026.
- No special settings or configurations were changed.

## Prompts / requests made

1. 14 Dec: "assignment 3 mai kia hai" — asked what Assignment #3
   contains. The assistant read the Classroom brief and rubric and
   summarised the requirements, deliverables and AI policy.
2. 16-20 Dec: the assistant prepared a day-by-day plan, a Day 1
   setup kit, a weekend sprint sheet and a Sunday finish kit
   (registration test order, README/AI_USAGE skeletons, demo-video
   script) from the brief.
3. 20 Dec: "Assignment 3 tum banao aur submit kardo" — asked the
   assistant to build the project. The assistant wrote the code in
   the required structure (`db.py`, `models.py`, `schemas.py`,
   `services.py`, `main.py`), added pagination/search and pytest
   tests, and ran the tests to verify the endpoints and status
   codes (201/200/204/404/409/422).
4. 20 Dec: "mere gmail sai github par account banado aur waha repo
   banado" and "code repo mai push kardo" — the assistant created
   the GitHub account/repo with me (I verified the codes myself)
   and uploaded the code.
5. 20 Dec: "tum screenshot banao" — my internet was too slow to
   install Python/PostgreSQL, so the assistant ran the app and
   took the Swagger screenshots in `screenshots/` using a local
   SQLite database. The code itself is configured for PostgreSQL
   (see `db.py` and `README.md`); the screenshots show real
   responses from the running app, not mock images.

## What I did myself

- [ ] Reviewed every file and can explain each line in my own words
- [x] Created the public GitHub repository (with the assistant,
  verified the sign-in codes myself)
- [ ] Ran the app locally against PostgreSQL and tested in Swagger
- [ ] Took the Swagger screenshots (assistant took them, see above)
- [ ] Recorded the demo video explaining the project

## Understanding check (fill in your own words before submitting)

- `db.py` does: ...
- `models.py` does: ...
- `schemas.py` does: ...
- `services.py` does: ...
- `main.py` does: ...
- The duplicate-registration rule works by: ...
- The capacity rule works by: ...
