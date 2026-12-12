# SecureShop — CSSECDV S30C machine project

A deliberately small web app graded against a DLSU secure-web-development checklist.
Requirements live in `docs/specifications/` (specs PDF, checklist PDF, Canvas deliverable formats, rubric).
The checklist item numbers (2.1.1 … 2.4.7) are the vocabulary used everywhere: code comments, docs, tests.

## Status (2026-12-12)

- Done: every checklist item is implemented and the three Canvas deliverables are final (group members filled in).
  A full rubric audit closed the last gaps, and every step in `docs/TEST_CASES.md` was run against a live server.
- Done: `docs/CHECKLIST.docx`, the course's checklist form filled in by the group (the course allows this). All 29 items
  are ticked Complete, TOTAL is 58 /58, and the last pages hold at least one screenshot per item. The "Grade" box at the
  top is left as "/58" on purpose: that one is the instructor's.
- What remains is the group's live demo, presented from `docs/LIVE_DEMO.md` (the `docs/TEST_CASES.md` steps as a script).
- Treat any further change as a fix, not a feature: smallest diff, gate green, docs updated in the same commit.

## Grading

- Checklist (/58, 2 points per item, graded at the live demo): 1.1.1–1.1.3 = at least one account per role,
  seeded on first run (`README.md` → Demo accounts); 2.1.1–2.4.7 = the security controls.
- Canvas rubric (`CanvasRubric.txt`, 15 points each). "Exceptional" means:
  - Security Documentation: every security modification documented in technical detail; Vulnerability (the weakness)
    kept distinct from Impact (the consequence); Security Control names the exact algorithm or method and its parameters.
  - Access Control Matrix: least privilege, every feature mapped, Unregistered strictly "No" except the
    signed-out pages (login, register, forgot password) and the stylesheet.
- The table columns come from `CanvasSpecs.txt`; keep them:
  - Security Documentation: Security Requirement / Issue | Vulnerability | Impact | Security Control
  - Access Control Matrix: Feature / Resource | Unregistered | Role A | Role B | Administrator
    (Role A = Product Manager, Role B = Customer; the matrix's Roles table says so)
  - Test Cases: Control Group | Test Scenario | Expected Outcome

## Hard rules

- `docs/specifications/` is read-only (the course's own files).
- **Never use global Python.** Only `C:\Apps\convert-markdown\.venv\Scripts\python.exe`.
- **Standard library only** for the app. Ask the user before installing any pip package
  (`python-docx` is already in the venv and is used only by `docs/build_docx.py`).
- python-docx reference docs are at `D:\Dev\docs\python-docx`.
- The user has allowed autonomous commits and pushes for this repo (no force-pushes).

## Commands

- Run: `C:\Apps\convert-markdown\.venv\Scripts\python.exe app.py` → http://127.0.0.1:8000 (`SHOP_PORT`, `SHOP_DB` override).
- Gate: `C:\Apps\convert-markdown\.venv\Scripts\python.exe test_app.py` must print `ALL TESTS PASSED`.
- Rebuild Word docs: `C:\Apps\convert-markdown\.venv\Scripts\python.exe docs\build_docx.py`.
- Rebuild the checklist: `C:\Apps\convert-markdown\.venv\Scripts\python.exe docs\build_checklist.py`
  (stops if an item has no screenshot or a screenshot is unused).
- Reset demo state: delete `data/` (git-ignored; holds `shop.db` and `error.log`).
- Read a spec PDF: `pdftotext -layout "docs/specifications/<name>.pdf" -` in Git Bash (the Read tool cannot render PDFs on this machine).

## Layout

- `app.py` — the whole app: validators, password hashing, `ROUTES` table, `dispatch()`, handlers, seed.
- `static/style.css` — only static file. No JavaScript, no inline styles (CSP `default-src 'self'`).
- `test_app.py` — plain assert script against a temp DB. A new test function must also be added to the `TESTS` list at the bottom.
- `docs/*.md` — source of truth for the three Canvas deliverables; `docs/*.docx` are generated, never hand-edited.
- `docs/build_checklist.py` — the source of `docs/CHECKLIST.docx`: form wording (verbatim from the checklist PDF), group
  details, date, and a caption for each screenshot. Never hand-edit the `.docx`.
- `docs/checklist_screenshots/` — `<item>-<letter>.png` evidence, plus `logo.png` (taken from the checklist PDF).
- `docs/LIVE_DEMO.md` — the group's presentation script, not a deliverable (no `.docx`). It quotes the app's passwords,
  messages and commands, and the step IDs of `TEST_CASES.md`.

## Invariants (do not break; the docs and graders rely on them)

- All requests go through `dispatch()`; role checks exist only in `authorize()` + the `ROUTES` table. Handlers never check roles. A new route = a new `ROUTES` row with an explicit role set. Deny by default.
- Input is validated with the `v_*` helpers and **rejected** via `ValidationError` — never stripped, truncated or otherwise sanitized. `dispatch()` logs every `ValidationError`.
- Every dynamic value in HTML goes through `html.escape`. SQL is always parameterized.
- Passwords and security answers: scrypt + per-secret salt (`hash_secret` / `verify_secret`). Never log secrets.
- Auth failure messages are fixed strings ("Invalid username and/or password.", "Password reset failed.", "Password change failed."); reasons go to the audit log only.
- `log()` is the only writer of `audit_log`; `/admin/logs` (admin-only) is the only reader. No route edits or deletes log rows.
- Errors: clients see generic custom pages; tracebacks go to `data/error.log` only.
- Roles: `admin` (Website Administrator), `manager` (Product Manager), `customer`. Admin has no product/order access.
  In `ROUTES`, `guest` = signed-out visitors only (login/register/forgot), `public` = anyone (only the stylesheet).
- Security headers are added once, in `Handler.end_headers()`, so every response carries them, `http.server`'s own error pages included.
- `Abort(status, msg)` keeps what the request already wrote, so failure audit rows and lockout counters survive;
  `ValidationError` and unexpected exceptions roll back first, then log (see `fail()`).
- Critical operations (password change; admin create, role change, delete) re-authenticate through `reauthenticate()`,
  whose failures count toward the lockout (2.1.8, 2.1.13).

## Deliberate choices (ask the user before changing)

- scrypt N=2^14, r=8, p=1 is below OWASP's current minimum (N=2^17, or p=5). It stays because the stored hash
  records no parameters: changing them would break every login in an existing database.
- The forgot-password reset is exempt from the one-day minimum password age; the reason is in the 2.1.11 row.
- Free text may contain `< > & " '`; output encoding makes it safe (test V-06). Do not strip or reject these characters.
- More in `docs/SECURITY_DOCUMENTATION.md` §4 Known Limitations.

## When behaviour changes

Update all of: `docs/SECURITY_DOCUMENTATION.md`, `docs/ACCESS_CONTROL_MATRIX.md`, `docs/TEST_CASES.md`, `docs/LIVE_DEMO.md`,
`README.md`, then rebuild the `.docx` files and commit them with the `.md`. Limits, routes and messages are quoted verbatim in those docs.
The matrix must keep a row for every `ROUTES` entry, and every demo step must still match what the live server does.
If a page, message or limit shown in `docs/checklist_screenshots/` changed, retake that screenshot and rebuild `CHECKLIST.docx`.
In `LIVE_DEMO.md` the ★ steps must still cover every checklist item, and its step IDs and checklist numbers must match `TEST_CASES.md`.

## Gotchas

- Retaking screenshots: run the server with `SHOP_DB` pointing to a scratch file (keeps `data/` untouched) and drive it with the
  `charlotte` browser tools at a viewport 1000 px wide. After submitting a form by script, wait for the page to load before the
  next navigation or screenshot, or the request is cut off. Terminal evidence is real command output saved as text and opened
  in the same browser.
- To check a `.docx` visually: export it to PDF with Word (COM), then render the pages with PyMuPDF (both on this machine).
- Git warns that LF will be replaced by CRLF (`core.autocrlf=true`). Harmless: the index stays LF.
