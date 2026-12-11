# Live Demo Guide

**Course:** CSSECDV (S30C), AY 2026–2027 Term 1 — Machine Project (Web App)

**Application:** SecureShop

This is the group's script for presenting SecureShop to the instructor. It is not a Canvas deliverable.

The instructor grades the checklist live (`docs/specifications/Machine Project Checklist - Web App.pdf`): items 1.1.1–1.1.3 and 2.1.1–2.4.7, 2 points each, 58 in total. For every item this guide says what to click, what the instructor should see and what to say. Step IDs (A-01, Z-05, …) are the same as in `docs/TEST_CASES.md`. `docs/SECURITY_DOCUMENTATION.md` has the full technical detail behind each **Say** line.

Sections: 1 Before the demo · 2 Who does what · 3 Cheat sheet · 4 Run sheet · 5 Feature tour · 6 Checklist index · 7 Likely questions · 8 Troubleshooting · 9 After the demo · Appendix

## 1. Before the demo

### The day before

1. Get the latest code (`git pull`) on the laptop you will present from.
2. Run the automated checks: `C:\Apps\convert-markdown\.venv\Scripts\python.exe test_app.py` must print `ALL TESTS PASSED`.
3. Rehearse the core path (the ★ steps) once on a fresh database and time it. Rehearse the full run if you can.
4. In PowerShell, check that `curl.exe --version` prints a version.
5. Agree who does what (section 2).

All commands are for PowerShell opened in the project folder (the one with `app.py`). They use the project's Python, `C:\Apps\convert-markdown\.venv\Scripts\python.exe`. On another laptop, replace that path with the laptop's own Python 3 (the app needs only the standard library) and run step 2 there first.

### 15 minutes before

1. Stop any running copy of the server (Ctrl+C in its terminal).
2. Delete the `data` folder (in Explorer, or `Remove-Item -Recurse -Force data`). This brings back the seeded accounts and an empty audit log.
3. Start the server and leave this terminal open:

   ```powershell
   C:\Apps\convert-markdown\.venv\Scripts\python.exe app.py
   ```

   It prints `SecureShop listening on http://127.0.0.1:8000`.
4. Open a second PowerShell terminal in the project folder. A-07, E-03, V-08 and E-05 use it.
5. **Admin window:** a normal browser window at `http://127.0.0.1:8000`. Log in as `admin` and open **Audit log**. Keep it signed in for the whole demo.
6. **User window:** a private (incognito) window of the same browser at `http://127.0.0.1:8000`. Every step that does not say "Admin window" happens here. A private window keeps its own cookies, so both windows stay signed in as different users.
7. Open `app.py` in an editor for "show me the code" questions (section 6 says where everything is).
8. Keep this guide open on another screen. Copy passwords from section 3 instead of typing them.

### Rules while presenting

- Say the checklist number before each step ("2.1.8, account lockout") so the instructor can tick it.
- **Log out before switching accounts** in the user window. Login, registration and reset are for signed-out visitors only; a signed-in user who opens them is sent to the home page.
- Never mistype a seeded account's password five times in a row: the account locks for 15 minutes. The lockout steps use the throwaway accounts `demo_user` and `demo_user2`.
- When the browser offers to save a password, choose **Never**. Autofill can submit an old password.
- Times on screen are UTC (Manila is UTC+8).
- Use one address, `http://127.0.0.1:8000`, throughout. `localhost` keeps separate cookies.
- If a step misbehaves, check section 8, move on, and come back to it at the end.

## 2. Who does what

| Role | Does |
|---|---|
| Driver | Operates the user window and follows the run sheet. |
| Narrator | Announces each checklist number, explains the **Say** line in their own words, answers questions and shows code. |
| Operator | Runs the terminal commands, works the admin window (audit log and admin steps), ticks off the checklist index (section 6) and watches the time. |

Rotate the roles so all three members present, for example one member leads 2.1, one leads 2.2 and 2.3, and one leads 2.4 and the questions.

## 3. Cheat sheet

### Accounts

| Account | Role | Password | Notes |
|---|---|---|---|
| `admin` | Website Administrator | `Admin#Secure2026!` | Never changes. Signed in all the time in the admin window. |
| `manager` | Product Manager | `Manager#Secure2026!`, then `Manager#Reset2026!` | Changes at A-18 (password reset). |
| `customer` | Customer | `Customer#Secure2026!`, then `Customer#Changed2026!` | Changes at A-13 (password change). |
| `demo_user` | Customer | `Demo#Account2026!` | Registered in A-05, locked for 15 minutes in A-09. |
| `demo_user2` | Customer | `Demo#Account2026!` | Optional A-19; locked there. |
| `second_cust` | Customer | `Second#Cust2026!` | Registered in Z-05. |
| `manager2` | Product Manager | `Manager2#Secure2026!` | Created in Z-09, deleted in Z-10. |

Security question of `admin`, `manager` and `customer`: "What was the name of your first-grade teacher?", answer `Mrs. Evangelista-Santos`.

### Products and orders

| Item | Details |
|---|---|
| Products at start | 1 Wireless Keyboard (24.99, stock 25), 2 USB-C Hub (18.99, stock 40), 3 Noise-Cancelling Headset (45.90, stock 10) |
| Order #1 | `customer`, Wireless Keyboard ×1, placed in Z-05; marked fulfilled in Z-07 |
| Order #2 | `second_cust`, USB-C Hub ×1, placed in Z-05; stays pending |
| Order #3 | `customer`, Wireless Keyboard ×1, placed in Z-07 |

The order numbers assume nobody ordered anything before Z-05. If someone did (for example in the feature tour), read the numbers from **My orders** and **Orders** instead.

### Menus by role

| Signed in as | Menu |
|---|---|
| nobody | Log in, Register |
| `customer` | Home, Change password, Shop, My orders, Log out |
| `manager` | Home, Change password, Catalog, Manage products, Orders, Log out |
| `admin` | Home, Change password, Users, Audit log, Log out |

### DevTools moves

Some steps go around the browser to prove that the server checks everything itself. In Chrome or Edge, press F12 or right-click → Inspect.

- **Change where a form posts:** right-click the button → Inspect. The `<form … action="…">` line is just above the highlighted `<button>`. Double-click the action value, edit it, press Enter, then click the button on the page.
- **Lift a browser limit on a number box:** right-click the box → Inspect, double-click `number` in `type="number"`, change it to `text` and press Enter.
- **Remove a hidden field:** in the Elements panel, click the `<input type="hidden" name="csrf" …>` line and press Delete.
- **Edit the session cookie:** Application tab → Storage → Cookies → `http://127.0.0.1:8000`, then double-click the value of `sid`.
- Reloading the page or going back undoes these edits, so redo them for each try.

## 4. Run sheet

★ marks the core path. The ★ steps alone show every checklist item at least once, and skipping the other steps breaks nothing later. With time to spare, run every step in order.

Each step has **Do** (the driver), **See** (what the instructor should notice) and **Say** (the narrator). Steps happen in the user window unless they say **Admin window**. "As `manager`" means: in the user window, signed in as `manager`; log out and log in first if someone else is signed in (passwords in section 3). **Go back** is the link on every error page; after a rejected form it returns to that form.

### 4.0 Pre-demo accounts (1.1)

#### 1.1 ★ — 1.1.1, 1.1.2, 1.1.3 one account per role

- **Do:** Admin window → **Users**.
- **See:** `admin` (admin), `manager` (manager) and `customer` (customer) under **All accounts**.
- **Say:** One account per role is created on first run: Website Administrator, Product Manager and Customer. They follow the same password policy as every other account.

### 4.1 Authentication (2.1)

#### A-01 ★ — 2.1.1 authentication is required

- **Do:** While signed out, type each address after `http://127.0.0.1:8000`: `/products`, `/orders`, `/manage/products`, `/admin/users`, `/admin/logs`.
- **See:** each one lands on **Log in**; nothing protected is shown.
- **Say:** Every request goes through one dispatcher, `dispatch()`, and the `ROUTES` table lists who may use each address. Without a session the request is redirected to `/login`, and the attempt is logged as an `ACCESS` failure.

#### A-02 ★ — 2.1.1 the public pages

- **Do:** Open `/login`, `/register` and `/forgot`.
- **See:** the three pages load.
- **Say:** These are the only pages meant for visitors without an account, plus the stylesheet. They are closed to signed-in users too (Z-13).

#### A-03 ★ — 2.1.4 one failure message

- **Do:** Log in as `nosuchuser` with the password `Anything#2026x`. **Go back**, then log in as `customer` with `Wrong#Password2026`.
- **See:** both times exactly "Invalid username and/or password."
- **Say:** An unknown user, a wrong password, a locked account and malformed input all get the same response. For an unknown user the server still runs scrypt against a dummy hash, so the response time does not give it away either. The real reason goes to the audit log only.
- **Log (optional):** Admin window → Category `AUTH`, Outcome `FAILURE` → **Filter**: "unknown user" and "wrong password".

#### A-04 ★ — 2.1.5, 2.1.6 password complexity and length

- **Do:** On **Register**: username `weak_test`, any question, answer `long enough answer`, and `Short#1a` in both password boxes. **Register**. **Go back** and repeat with `alllowercase#2026`. These two are enough for the core path; `NoDigitsHere#abc` and `NoSpecial2026abc` are rejected the same way.
- **See:** every attempt shows **Request rejected**: "Password must be 12-128 characters and include an uppercase letter, a lowercase letter, a digit and a symbol." No account is created.
- **Say:** One policy function, `v_password()`, serves registration, password change, reset and admin account creation: 12 to 128 characters (OWASP ASVS 4.0.3 V2.1.1 and V2.1.2) with an uppercase letter, a lowercase letter, a digit and a symbol. A failing password is rejected and logged, never adjusted to fit.

#### A-05 ★ — 2.1.5, 2.1.6, 2.1.9 security questions, and a password that passes

- **Do:** On **Register**, open the **Security question** list and show the five questions. Register `demo_user` with `Demo#Account2026!` in both password boxes, the question "What is the full name of your childhood best friend?" and the answer `Juan Dela Cruz Santos`.
- **See:** five fixed questions and no way to write your own; the registration lands on **Log in**.
- **Say:** `Demo#Account2026!` meets the policy from A-04, so it is accepted. The questions have personal answers with many possible values; questions like "favorite color" or "favorite book", which many people answer the same way, are left out. Answers are 6 to 100 characters, compared case-insensitively and stored as salted scrypt hashes.

#### A-06 ★ — 2.1.7 passwords are obscured

- **Do:** Type into the password boxes on **Log in** and **Register**. Point them out again later on **Change password**, **Reset password** and the admin **Users** page.
- **See:** dots, never the characters.
- **Say:** Every password field is `type="password"`, and every response carries `Cache-Control: no-store`, so pages are not kept in the browser cache.

#### A-07 ★ — 2.1.3 salted one-way hashes

- **Do:** In the second terminal:

  ```powershell
  C:\Apps\convert-markdown\.venv\Scripts\python.exe -c "import sqlite3;[print(*r) for r in sqlite3.connect('data/shop.db').execute('select username, pw_hash from users')]"
  ```

- **See:** one line per account in the form `scrypt$<salt>$<hash>`; every salt is different; no plaintext anywhere.
- **Say:** Passwords are hashed with scrypt (`hashlib.scrypt`, N=2^14, r=8, p=1, 32-byte output) and a fresh 16-byte random salt per password, so two equal passwords still get different hashes. Checks use `hmac.compare_digest` (constant time). Security answers and the password history use the same scheme. More evidence: appendix, "Database evidence".

#### A-08 ★ — 2.1.12 last account use

- **Do:** Log in as `demo_user` with `Wrong#Password2026`. **Go back** and log in with `Demo#Account2026!`.
- **See:** **Home** says "Last account use: … UTC — unsuccessful login attempt from 127.0.0.1".
- **Do:** Log out and log in again as `demo_user`.
- **See:** "… — successful login from 127.0.0.1". Log out.
- **Say:** Every login attempt stores its time, result and IP address on the account. The next successful login shows the previous one, so the user notices activity that was not theirs.

#### A-09 ★ — 2.1.8 account lockout

- **Do:** Log in as `demo_user` with the wrong password `wrong`, five times (**Go back** after each). Then log in with the correct `Demo#Account2026!`.
- **See:** all six attempts: "Invalid username and/or password."
- **Say:** Five failures in a row lock the account for 15 minutes. That stops guessing (at most five guesses per 15 minutes) without letting anyone lock a user out for good. During the lock even the right password is refused with the same message, so the control fails securely (2.1.2). Wrong security answers and failed re-authentication count toward the same limit.
- **Log (optional):** Admin window → Username `demo_user` → **Filter**: newest first "account locked", "lockout triggered", then "wrong password" four times.

#### A-10 ★ — 2.1.2 authentication fails securely

- **Do:** Still signed out (`demo_user` is locked), open `/orders`.
- **See:** **Log in**.
- **Do:** Log in as `customer` with `Customer#Secure2026!`. With DevTools, change the `sid` cookie's value to `forged123` (section 3), then click **Shop**.
- **See:** **Log in**: the forged token is not a session.
- **Say:** A request gets a session only when its token matches a stored one. Anything else (forged, expired, or belonging to a deleted account) counts as no session, and an error while checking it denies access. Tokens come from `secrets.token_urlsafe(32)`, and only their SHA-256 hash is stored.

#### A-11 ★ — 2.1.13 re-authentication

- **Do:** Log in as `customer` with `Customer#Secure2026!`. **Change password**: current `Wrong#Current2026`, new and confirm `Customer#Changed2026!`.
- **See:** "Password change failed." The password is unchanged.
- **Say:** Critical operations ask for the password again: password change here, and the administrator's account operations in Z-09. One function, `reauthenticate()`, does it, and its failures count toward the lockout.

#### A-12 ★ — 2.1.10 no password re-use

- **Do:** **Go back**. Current `Customer#Secure2026!`, new and confirm `Customer#Secure2026!`.
- **See:** "Password was used before."
- **Say:** Every password an account has had is kept as a salted scrypt hash in `password_history`. Change and reset compare the new password with all of them, so an old password can never come back.

#### A-13 ★ — 2.1.10, 2.1.13 a valid change

- **Do:** **Go back**. Current `Customer#Secure2026!`, new and confirm `Customer#Changed2026!`.
- **See:** **Home**: the change worked. From now on `customer` uses `Customer#Changed2026!`.
- **Say:** The new hash joins the history, and the account's other sessions are signed out.

#### A-14 ★ — 2.1.11 passwords must be a day old

- **Do:** **Change password** again: current `Customer#Changed2026!`, new and confirm `Customer#Third2026!`.
- **See:** "Password was changed less than one day ago."
- **Say:** A password must be at least a day old before it can be changed, so nobody can change it several times in a row to get back to an old one. The seeded accounts were created with a two-day-old password so that A-13 could work.

#### A-15 ★ — 2.1.9, 2.1.4 the reset reveals no accounts

- **Do:** Log out. On **Log in**, click **Forgot password?**, enter `nosuchuser` and **Continue**. Go back to **Forgot password** and enter `manager`.
- **See:** both show a security question; `manager` gets "What was the name of your first-grade teacher?". The password boxes show dots (A-06).
- **Say:** An unknown name gets a decoy question, so the reset page cannot be used to find accounts. The decoy is chosen with HMAC-SHA256 under a secret server key: the same name always gets the same question, and nobody can predict which.

#### A-16 ★ — 2.1.9 a wrong answer

- **Do:** On `manager`'s question: answer `wrong answer here`, new and confirm `Manager#Reset2026!`, **Reset password**.
- **See:** "Password reset failed." The password is unchanged.
- **Say:** Every failure of the identity check gets this one message, and wrong answers count toward the five-attempt lockout.

#### A-17 — 2.1.9, 2.1.10 no re-use through the reset either

- **Do:** **Go back** (it returns to **Forgot password**) and enter `manager` again. Answer `Mrs. Evangelista-Santos`, new and confirm `Manager#Secure2026!` (the current password).
- **See:** "Password was used before."
- **Say:** The reset checks the whole password history too.

#### A-18 ★ — 2.1.9 a successful reset

- **Do:** **Forgot password** → `manager` → answer `Mrs. Evangelista-Santos`, new and confirm `Manager#Reset2026!`. Then log in as `manager` with `Manager#Reset2026!`, and log out.
- **See:** the reset lands on **Log in**, and the new password works. From now on `manager` uses `Manager#Reset2026!`.
- **Say:** The right answer plus a new password that meets the policy and was never used resets the account and ends all its sessions. The reset is exempt from the one-day rule on purpose: someone whose password was just changed by an attacker can still take the account back.

#### A-19 — 2.1.8, 2.1.13 re-authentication counts toward the lockout

- **Do:** Register `demo_user2` with `Demo#Account2026!`, the question "What is the full name of your oldest cousin?" and the answer `Maria Clara Ibarra`, then log in. **Change password** five times with the current password `wrong` (new and confirm `Demo#Changed2026!`), then once with the correct current password. Log out and log in as `demo_user2`.
- **See:** all six changes: "Password change failed." The login: "Invalid username and/or password." The account is locked for 15 minutes.
- **Say:** Someone holding a hijacked session cannot use the change-password form to guess the password either.

### 4.2 Authorization and access control (2.2)

#### Z-01 ★ — 2.2.1, 2.2.2 one access check, deny by default

- **Do:** Log in as `customer` with `Customer#Changed2026!`. Point at the menu, then type `/manage/products`, `/manage/orders`, `/admin/users` and `/admin/logs`.
- **See:** only customer links; every address shows **Access denied**: "You do not have permission to do that."
- **Say:** Access is decided in one place, `authorize()`, which `dispatch()` calls before any page code runs. It reads the `ROUTES` table, which gives every address an explicit set of roles; no page code checks roles. A role must be listed to get in; everything else is denied and logged. Hiding links is only a convenience.

#### Z-02 — 2.2.1 the manager's limits

- **Do:** As `manager` (`Manager#Reset2026!`): open `/admin/users`, `/admin/logs` and `/orders`.
- **See:** **Access denied** for each.
- **Say:** The manager handles products and all customers' orders (on **Orders**), but cannot open the admin pages or the customers' own **My orders** page.

#### Z-03 ★ — 2.2.1 least privilege for the administrator

- **Do:** Admin window: open `/products`, `/orders` and `/manage/products`.
- **See:** **Access denied** for each.
- **Say:** The administrator manages accounts and reads the log, nothing else: no product or order access.

#### Z-04 — 2.2.2 unknown addresses

- **Do:** Admin window: open `/admin/secret`.
- **See:** **Page not found**.
- **Say:** An address that is not in the route table does not exist; there is no default handler to fall through to.

#### Z-05 ★ — 2.2.3 users act only on their own orders

- **Do:** As `customer` (`Customer#Changed2026!`): **Shop** → Wireless Keyboard, quantity 1, **Order**. **My orders** shows order #1, pending. Log out.
- **Do:** **Register** `second_cust` with `Second#Cust2026!`, the question "What was the license plate of your family's first car?" and the answer `ABC 1234 plate`, then log in. **Shop** → USB-C Hub, quantity 1, **Order** (order #2). On **My orders**, use DevTools to change the **Cancel** form's action from `/orders/2/cancel` to `/orders/1/cancel` (section 3), then click **Cancel**.
- **See:** **Access denied**. Order #1 stays pending, as the manager's **Orders** page shows.
- **Say:** For every order action the server compares the order's owner with the signed-in user. A mismatch is a 403 and an `ACCESS` "not owner" log entry, so changing a number in a request gets you nothing.
- **Log (optional):** Admin window → Category `ACCESS` → **Filter**: newest row `second_cust`, "not owner", `/orders/1/cancel`.

#### Z-06 ★ — 2.2.3 no ordering beyond the stock

- **Do:** As `customer`: **Shop** → Noise-Cancelling Headset (stock 10), quantity `11`, **Order**.
- **See:** "Insufficient stock." The stock is still 10.
- **Say:** The quantity is checked against the stock, and the stock is reduced in the same database transaction, so two orders cannot both take the last item.

#### Z-07 — 2.2.3 only pending orders can change

- **Do:** As `manager`: **Orders** → order #1 → **Mark fulfilled**. Then as `customer`: **Shop** → Wireless Keyboard ×1 (order #3). On **My orders**, order #1 has no buttons; use DevTools to change order #3's **Cancel** action to `/orders/1/cancel`, then click it.
- **See:** "Only pending orders can be changed."
- **Say:** Quantity changes, cancellations and status changes work only while an order is pending.

#### Z-08 — 2.2.3 products with pending orders stay

- **Do:** As `manager`: **Manage products** → USB-C Hub → **Delete**.
- **See:** "Product has pending orders."
- **Say:** Order #2 is still pending, so its product cannot be deleted.

#### Z-09 ★ — 2.1.13, 2.2.3 the admin creates a manager, with re-authentication

- **Do:** Admin window → **Users** → **Create admin or manager account**: username `manager2`, role manager, password and confirm `Manager2#Secure2026!`, **Your password (re-authentication)** `Wrong#Admin2026` → **Create account**. **Go back** and repeat with `Admin#Secure2026!` as your password.
- **See:** first "Re-authentication failed." and no new account; then `manager2` appears under **All accounts**.
- **Say:** Every account operation asks for the administrator's own password again (2.1.13). Administrators create only Administrator and Product Manager accounts; customers register themselves.

#### Z-10 — 2.2.3 change a role, delete an account

- **Do:** In `manager2`'s row, pick `admin`, type `Admin#Secure2026!` in the password box next to it and click **Change role**. Then type `Admin#Secure2026!` in the box next to **Delete** and click **Delete**.
- **See:** the role changes to admin, then the row disappears.
- **Say:** The role is read from the database on every request, so a change applies at once; deleting an account also ends its sessions.

#### Z-11 — 2.2.3 not your own account, not a customer's

- **Do:** Admin window, in `manager`'s row: use DevTools to change the **Change role** form's action from `/admin/users/2/role` to `/admin/users/1/role` (that is `admin`), type `Admin#Secure2026!` in that row and click **Change role**. **Go back** and repeat with `/admin/users/3/role` (that is `customer`).
- **See:** "You cannot modify your own account." Then "Only admin and manager accounts can be changed here."
- **Say:** An administrator cannot demote or delete their own account, so at least one administrator always remains, and customer accounts are outside their scope. (If you forget to edit the action, nothing breaks: `manager` just stays a manager.)

#### Z-12 — 2.2.1 a CSRF token on every form

- **Do:** Admin window: with DevTools, delete the hidden `csrf` field of the **Log out** form and click **Log out**. Then click **Home**.
- **See:** **Access denied**, and **Home** still says "Welcome, admin.": the logout did not happen.
- **Say:** Every POST must carry the session's random token (compared with `hmac.compare_digest`) and, when the browser sends one, an `Origin` equal to this site. The cookie is also `SameSite=Strict`, so other sites cannot send it.

#### Z-13 — 2.2.1, 2.2.2 guest pages are for signed-out visitors

- **Do:** Admin window: open `/login`, `/register` and `/forgot`.
- **See:** each one lands on **Home**.
- **Say:** Least privilege applies to the public pages too: a signed-in user has no reason to register or reset, and each attempt is logged as "signed in".

### 4.3 Data validation (2.3)

#### V-01 — 2.3.2 quantity range

- **Do:** As `customer`: on **Shop**, lift the quantity box's limit (DevTools, section 3) and order `0`. Repeat with `101`, `-1` and `abc`.
- **See:** **Request rejected**: "Quantity must be between 1 and 100." for 0 and 101, and "Invalid quantity." for -1 and abc. No order is created.
- **Say:** The browser's limits are only a convenience. The server accepts digits only and checks the range 1 to 100.

#### V-02 ★ — 2.3.2 price and stock range

- **Do:** As `manager`: **Manage products** → **Add product** with name `Test Item`, description `ok`, stock `5` and price `0` → **Add product**. **Go back** and repeat with price `1000000.01`, then `-5`. Optional: price `10.00` with stock `100001`, after lifting the stock box's limit.
- **See:** "Price must be between 0.01 and 1000000.00." for 0 and 1000000.01, "Invalid price." for -5, and "Stock must be between 0 and 100000." for the stock. No product is created.
- **Say:** Prices go from 0.01 to 1,000,000.00 with at most two decimals and are stored as whole cents; stock goes from 0 to 100,000. Numbers must be plain digits, so there are no signs or exponents.

#### V-03 — 2.3.3 product text length

- **Do:** As `manager`: add a product with the 101-character name from the appendix (price `10.00`, stock `5`). **Go back**; then name `Test Item` with the 501-character description (same price and stock).
- **See:** "Invalid name." Then "Invalid description."
- **Say:** Every text field has a minimum and a maximum length: product name 1 to 100, description 0 to 500.

#### V-04 ★ — 2.3.3 username and password length

- **Do:** Log out. **Register** with `Valid#Password2026` in both password boxes, any question, the answer `long enough` and the username `ab`. **Go back** and use the 31-character username from the appendix. **Go back** once more: username `longpw_user` with the 129-character password from the appendix in both password boxes.
- **See:** "Invalid username." twice, then the password-policy message.
- **Say:** Usernames are 3 to 30 letters, digits or underscores; passwords are 12 to 128 characters.

#### V-05 ★ — 2.3.1 rejected, never sanitized

- **Do:** **Register** (same password and answer as V-04) with the username `<script>alert(1)</script>`, then `admin' OR '1'='1`.
- **See:** "Invalid username." both times. Nothing runs and nothing is stored.
- **Say:** Validation works from an allow-list: input that does not match is rejected and logged, never stripped, trimmed or escaped into shape. SQL is parameterized everywhere anyway, and output is HTML-encoded.
- **Log (optional):** Admin window → Category `VALIDATION` → **Filter**: "Invalid username. /register".

#### V-06 — 2.3.1 legitimate special characters

- **Do:** As `manager`: add a product named `<b>Bold</b> & "quotes"` (description `ok`, price `10.00`, stock `5`). Open **Catalog**.
- **See:** the name appears exactly as typed, as plain text, not in bold.
- **Say:** Free text may legitimately contain `< > & " '` (think "Tom & Jerry"). It is stored unchanged and encoded with `html.escape` when shown; the Content-Security-Policy blocks scripts as a second layer. Control characters such as NUL, line breaks and bidi overrides are rejected.

#### V-07 — 2.3.1, 2.3.2 the audit log filters

- **Do:** Admin window, type each address: `/admin/logs?category=NOPE`, `/admin/logs?date_from=14-11-2026`, `/admin/logs?date_from=2026-02-30` and `/admin/logs?date_from=2026-12-31&date_to=2026-01-01`.
- **See:** **Request rejected** every time: "Invalid category.", "Invalid date_from." twice, then "Invalid date range."
- **Say:** Query strings are input too: the category must be on a fixed list, dates must be real calendar dates, and From may not be after To.

#### V-08 — 2.3.1 invalid text encoding

- **Do:** In the second terminal:

  ```powershell
  curl.exe -i http://127.0.0.1:8000/forgot -d "username=abc%FF"
  ```

- **See:** `HTTP/1.0 400` and "Invalid form encoding."
- **Say:** Form data must be valid UTF-8. The server decodes it strictly and rejects bad bytes instead of silently replacing them.

### 4.4 Error handling (2.4.1, 2.4.2)

#### E-01 ★ — 2.4.2 custom error pages

- **Do:** Open `/doesnotexist`.
- **See:** **Page not found** inside the normal site layout, with a generic message. Point out that the 400 and 403 pages shown earlier look the same way.
- **Say:** The app has its own pages for 400, 403, 404, 405, 413 and 500. Their messages say at most which rule was broken, never anything about the internals.

#### E-02 — 2.4.2 generic wording

- **Do:** Nothing new: recall the **Access denied** page (Z-01) and a **Request rejected** page (V-02).
- **See:** the 403 says only "You do not have permission to do that."; a 400 names only the broken rule, such as "Price must be between 0.01 and 1000000.00."
- **Say:** Nothing on an error page tells an attacker why the server reacted as it did.

#### E-03 ★ — 2.4.1 no stack traces

- **Do:** In the user window, be signed in as `customer` or `manager`. In the second terminal, rename the products table while the server keeps running:

  ```powershell
  C:\Apps\convert-markdown\.venv\Scripts\python.exe -c "import sqlite3;c=sqlite3.connect('data/shop.db');c.execute('alter table products rename to p2');c.commit()"
  ```

  Open **Shop** (or **Catalog**). Then show the server's error log:

  ```powershell
  Get-Content data\error.log
  ```

  Rename the table back and reload the page:

  ```powershell
  C:\Apps\convert-markdown\.venv\Scripts\python.exe -c "import sqlite3;c=sqlite3.connect('data/shop.db');c.execute('alter table p2 rename to products');c.commit()"
  ```

- **See:** **Something went wrong**: "Something went wrong. Please try again later." No traceback, SQL or file path. The terminal shows the full traceback (`no such table: products`), which exists only in `data\error.log`. After the rename back, the page works again.
- **Say:** A catch-all in `dispatch()` turns any unexpected exception into the generic 500 page. The traceback goes only to `data/error.log` on the server, which no address serves, and the audit log records just the exception's class name (L-08). Do not restart the server in between: startup would create a new, empty products table.

#### E-04 — 2.4.1 no version information

- **Do:** DevTools → Network tab, reload, click the first request and look at the response headers.
- **See:** `Server: SecureShop` with no Python version, plus `Content-Security-Policy: default-src 'self'`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: same-origin` and `Cache-Control: no-store`.
- **Say:** There is no version for an attacker to look up, and every response carries the security headers.

#### E-05 — 2.4.1, 2.4.2 the web server's own errors

- **Do:** In the second terminal:

  ```powershell
  curl.exe -i -X DELETE http://127.0.0.1:8000/
  ```

- **See:** `HTTP/1.0 501`, the security headers and one generic line, "The request could not be processed." No Python version and no default error page.
- **Say:** Even the errors that Python's `http.server` sends before our code runs use a generic one-line page. "Unsupported method ('DELETE')" in the status line is the standard HTTP reason text.

### 4.5 Logging (2.4.3 to 2.4.7)

#### L-01 ★ — 2.4.4 only administrators read the logs

- **Do:** As `customer`: open `/admin/logs`. As `manager`: open `/admin/logs`. Then open `/data/error.log`.
- **See:** **Access denied** twice, then **Page not found**.
- **Say:** Only the admin role is listed for `/admin/logs`, and every denial is logged as well. The database and `error.log` are never served; the stylesheet is the only file the server hands out.

#### L-02 ★ — 2.4.4 a read-only viewer

- **Do:** Admin window → **Audit log**.
- **See:** newest entries first, with Time (UTC), User, IP, Category, Event, Outcome and Detail; filters, but no edit or delete controls.
- **Say:** `log()` is the only code that writes the audit log and this page is the only one that reads it. No address edits or deletes an entry.

#### L-03 ★ — 2.4.3, 2.4.6 authentication events

- **Do:** Category `AUTH`, Outcome `SUCCESS` → **Filter**. Then Outcome `FAILURE` → **Filter**. (**Older** at the bottom pages back if the list is long.)
- **See:** successes for login, logout, register, password change and password reset; failures with the details "unknown user", "wrong password", "lockout triggered", "account locked", "re-auth failed" and "wrong security answer".
- **Say:** Every authentication attempt is logged with the username tried, the IP address, the outcome and the real reason, which the user never sees. Successes are logged too, so you can tell whether a brute-force run ended in a login.

#### L-04 ★ — 2.4.7 access-control failures

- **Do:** Category `ACCESS`, Outcome any → **Filter**.
- **See:** failures "unauthenticated" (A-01, A-10), "role" with the address and role (Z-01, Z-03, L-01) and "not owner" (Z-05); also "csrf" (Z-12) and "signed in" (Z-13) if you ran those.
- **Say:** Every denial is recorded with the user, IP address and address requested.

#### L-05 ★ — 2.4.5 validation failures

- **Do:** Category `VALIDATION` → **Filter**.
- **See:** one row per rejected input with its message and address: the password policy (A-04, V-04), re-use and minimum age (A-12, A-14), stock (Z-06), price (V-02) and username (V-04, V-05); also quantity, name, description, filters and encoding if you ran V-01, V-03, V-07 and V-08. No submitted password appears anywhere.
- **Say:** Every validator raises the same exception, and `dispatch()` logs it in one place, so no rejection can skip the log. Malformed login and reset input is logged under `AUTH` instead, so its response stays identical to any other login failure.

#### L-06 — 2.4.3 successful data and admin events

- **Do:** Outcome `SUCCESS` with Category `DATA` → **Filter**, then Category `ADMIN`.
- **See:** the changes you made, such as "order create" and "user create" (and "order status", "product create", "user role" and "user delete" if you ran Z-07, V-06 and Z-10).
- **Say:** Normal activity is logged as well, so the trail is complete.

#### L-07 — 2.4.3 filtering

- **Do:** Clear Category and Outcome, enter Username `demo_user` → **Filter**. Then pick yesterday in **From** and tomorrow in **To** → **Filter**. Then pick January 1, 2026 in both → **Filter**.
- **See:** only `demo_user` rows; the same rows inside the range; nothing on 2026-01-01.
- **Say:** Times are stored in UTC, so the range is chosen generously around today.

#### L-08 — 2.4.1 the error from E-03

- **Do:** Category `ERROR` → **Filter**.
- **See:** one row, event "exception", detail `OperationalError`: the class name only.
- **Say:** The details stay in `data/error.log` on the server; the audit log only records that an error happened.

## 5. Feature tour (if asked)

This is normal use, outside the checklist. Do it after the run sheet: it places orders, which would change the order numbers in Z-05 and Z-07.

- **Customer** (`customer` / `Customer#Changed2026!`): **Shop** → USB-C Hub, quantity 2, **Order**. On **My orders**, set that order's quantity to 3 → **Change quantity**, then **Cancel** it. The status becomes cancelled and the stock goes back up.
- **Product Manager** (`manager` / `Manager#Reset2026!`): **Manage products** → **Add product**: name `Webcam`, description `1080p webcam`, price `1999.00`, stock `15`. Change its price to `1899.00` → **Save**, then **Delete** it. On **Orders**, **Mark fulfilled** a pending order.
- **Administrator:** Z-09 and Z-10 (accounts), L-02 to L-07 (audit log).
- **Every role:** **Change password** (A-11 to A-14).

## 6. Checklist index

When the instructor asks for an item out of order, find it here. "Code" is what to search for (Ctrl+F) in `app.py`.

Steps build on earlier ones, so run the steps a step depends on first. A-08 to A-10 need `demo_user` from A-05. A-10 needs the lock from A-09. A-12 to A-14 must run in order, as must A-15 to A-18. Z-07 and Z-08 need the orders from Z-05. The L steps show the events of the steps already run.

| Item | Core steps (★) | More | Code |
|---|---|---|---|
| 1.1.1–1.1.3 Accounts per role | 1.1 | — | `SEED_USERS`, `def seed` |
| 2.1.1 Authentication required | A-01, A-02 | — | `ROUTES = [`, `def authorize` |
| 2.1.2 Authentication fails securely | A-10 | — | `def load_session`, `def handle`, `def login_post` |
| 2.1.3 Salted one-way password hashes | A-07 | Appendix: database evidence | `def _scrypt`, `def hash_secret`, `def verify_secret` |
| 2.1.4 Generic failure messages | A-03, A-15 | — | `LOGIN_FAIL`, `DUMMY_HASH`, `def forgot_post` |
| 2.1.5 Password complexity | A-04, A-05 | — | `def v_password` |
| 2.1.6 Password length | A-04, A-05 | — | `def v_password` |
| 2.1.7 Obscured password entry | A-06 | — | `type="password"` |
| 2.1.8 Account lockout | A-09 | A-19 | `LOCK_AFTER`, `def count_failure` |
| 2.1.9 Security questions | A-05, A-15, A-16, A-18 | A-17 | `SECURITY_QUESTIONS`, `def reset_post` |
| 2.1.10 No password re-use | A-12, A-13 | A-17 | `def was_used` |
| 2.1.11 Passwords a day old | A-14 | — | `def password_post` |
| 2.1.12 Last account use | A-08 | — | `def describe_prev`, `def home` |
| 2.1.13 Re-authentication | A-11, A-13, Z-09 | A-19 | `def reauthenticate` |
| 2.2.1 One site-wide access check | Z-01, Z-03 | Z-02, Z-12, Z-13 | `def dispatch`, `def authorize`, `ROUTES = [` |
| 2.2.2 Access control fails securely | Z-01 | Z-04, Z-13 | `def authorize`, `def find_route` |
| 2.2.3 Business rules | Z-05, Z-06, Z-09 | Z-07, Z-08, Z-10, Z-11 | `def own_order`, `def adjust_stock`, `def set_order_status`, `def admin_target` |
| 2.3.1 Reject, never sanitize | V-05 | V-06, V-07, V-08 | `def v_str`, `def parse_fields` |
| 2.3.2 Data range | V-02 | V-01, V-07 | `def v_int`, `def v_price`, `def v_date` |
| 2.3.3 Data length | V-04 | V-03 | `def v_str`, `MAX_BODY` |
| 2.4.1 No debugging or stack traces | E-03 | E-04, E-05, L-08 | `def dispatch`, `def log_trace`, `error_message_format` |
| 2.4.2 Generic messages, custom pages | E-01 | E-02, E-05 | `def error_page`, `ERROR_TITLES` |
| 2.4.3 Successes and failures logged | L-03 | L-06, L-07 | `def log(` |
| 2.4.4 Logs for administrators only | L-01, L-02 | — | `def admin_logs` and its `ROUTES` row |
| 2.4.5 Validation failures logged | L-05 | — | `except ValidationError` in `def dispatch` |
| 2.4.6 Authentication attempts logged | L-03 | — | `def login_post` |
| 2.4.7 Access-control failures logged | L-04 | — | `def authorize`, `def own_order` |

## 7. Likely questions

**Which framework did you use?** None. Only the Python standard library: `http.server`, `sqlite3`, `hashlib`, `hmac` and `secrets`. The whole application is `app.py`.

**Where is access control enforced?** In one function, `authorize()`, which `dispatch()` calls for every request before any page code. The policy is the `ROUTES` table: method, address pattern, page function and the roles allowed. Anything not listed is denied, and unknown addresses are 404.

**How are passwords stored?** As scrypt hashes (N=2^14, r=8, p=1, 32-byte output) with a random 16-byte salt per password, stored as `scrypt$salt$hash` and compared with `hmac.compare_digest`. No plaintext is stored or logged.

**Why scrypt and not SHA-256?** SHA-256 is built to be fast, which helps an attacker guessing passwords. scrypt is a deliberately slow, memory-hard key-derivation function, which makes cracking with GPUs expensive, and it ships with Python (bcrypt or Argon2 would need an extra package).

**Are those scrypt parameters strong enough?** They meet the checklist (strong, salted, one-way) and use about 16 MB of memory per hash. Current OWASP guidance asks for more (N=2^17, or N=2^14 with p=5). Raising it is a one-line change, but the stored format does not record the parameters, so existing hashes would have to be re-created.

**How do you stop brute force?** Five failures in a row lock the account for 15 minutes; failed logins, security answers and re-authentication all count. Each form answers every failure with one fixed message, and unknown usernames cost the same scrypt time.

**Why 15 minutes and not a permanent lock?** A permanent lock lets anyone disable any account by typing wrong passwords. Fifteen minutes caps an attacker at about 480 guesses a day per account while the real user waits at most 15 minutes.

**Can someone find out which usernames exist?** Not through login or reset: same message, same timing, and a decoy question for unknown names. Registration has to say that a name is taken, like any sign-up form, but it reveals nothing else.

**How do sessions work?** A 32-byte random token in an `HttpOnly; SameSite=Strict` cookie. The database stores only its SHA-256 hash. Each login gets a new token, sessions expire after 30 idle minutes, logout deletes the session, a password change ends the account's other sessions and a reset ends all of them.

**How do you prevent CSRF?** Every form carries the session's random token, checked with `hmac.compare_digest` on every POST, plus an `Origin` check and the `SameSite=Strict` cookie (Z-12).

**How do you prevent SQL injection?** Every query uses `?` parameters; no SQL text is ever built from input. Input is also validated before use (V-05).

**How do you prevent XSS?** Every value written into a page goes through `html.escape` (the helper `e()`). The Content-Security-Policy is `default-src 'self'`, and the app has no JavaScript at all (V-06).

**Why may product names contain `<` when a username like `<script>` is rejected?** Different fields have different rules. Usernames must match a strict pattern. Product names are free text where `&`, `<` and `>` are legitimate. Both are validated (length, printable characters), neither is altered, and output encoding makes free text safe to display.

**Why is the password reset exempt from the one-day rule?** So that a user can take an account back right after an attacker changed its password. Re-use is still blocked by the full history.

**What if an administrator forgets their password?** The seeded `admin` has a security question and can use the reset. Accounts created by an administrator have none, so another administrator recreates them (a documented limitation).

**Why plain HTTP?** It is a local demo on `127.0.0.1`. A real deployment would sit behind TLS and add the `Secure` flag to the cookie; this is listed under known limitations.

**Can the logs be tampered with?** Not through the application: `log()` is the only writer, no address edits or deletes entries, and only administrators can read them. Someone with direct access to the server's files is outside what the application controls.

**What exactly is logged?** Time (UTC), username, IP address, category, event, outcome and detail. Passwords, security answers and session tokens never are.

**What happens on an unexpected error?** E-03: the user gets the generic 500 page, the traceback goes to `data/error.log`, the audit log gets the exception's class name, and the request's database changes are rolled back.

**Why can't the administrator see orders?** Least privilege: the specification gives order management to Role A (Product Manager). The administrator needs only accounts and logs.

**Could a manager make themselves an administrator?** No. Roles change only through `/admin/users/<id>/role`, which `ROUTES` allows for administrators only, and the role is read from the database on every request.

**How do you know all this works?** `test_app.py` checks the controls automatically against a temporary database, and `docs/TEST_CASES.md` is this demo written as test cases.

## 8. Troubleshooting

| What you see | Why | Fix |
|---|---|---|
| The server will not start ("address already in use" or similar) | Another copy is running | Stop it with Ctrl+C in its terminal. Or run `$env:SHOP_PORT = "8001"` before starting, and use port 8001 everywhere, curl commands included. |
| A seeded account rejects its password | You are using the old password, or it is locked after five mistakes | Check the passwords in section 3. If it is locked, wait 15 minutes or use the unlock command in the appendix. |
| **Access denied** when submitting an ordinary form | The page was loaded before you logged out and back in, so its CSRF token is stale | Reload the page and submit again. |
| The admin window shows **Log in** | The session was idle for more than 30 minutes | Log in as `admin` again. |
| The browser will not accept 0, 101 or abc | The number box's own limits | Lift the limit with DevTools (section 3). |
| **Shop** still says "Something went wrong" after E-03 | The table is still renamed | Run the rename-back command from E-03. |
| `curl` prints a PowerShell error | In Windows PowerShell, `curl` means something else | Type `curl.exe`. |
| Opening Log in or Register lands on **Home** | You are signed in | Log out first. |
| L-07 shows no rows | Times are in UTC | Use From = yesterday and To = tomorrow. |
| The rename back in E-03 fails with "there is already another table or index with this name" | The server was restarted while the table was renamed | Stop the server, delete `data`, start it again and repeat the steps you still need. |

## 9. After the demo

Stop the server with Ctrl+C. Delete the `data` folder before the next rehearsal: the demo changes two passwords and locks two accounts.

## Appendix: values to paste

### Long inputs

**101-character product name (V-03)**

```text
1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890X
```

**501-character description (V-03)**

```text
12345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890X
```

**31-character username (V-04)**

```text
abcdefghijklmnopqrstuvwxyz_1234
```

**129-character password (V-04)**

```text
Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#Aa1#x
```

### Database evidence

Optional, for questions about storage. Run in the second terminal.

Password and security-answer hashes:

```powershell
C:\Apps\convert-markdown\.venv\Scripts\python.exe -c "import sqlite3;[print(*r) for r in sqlite3.connect('data/shop.db').execute('select username, sec_question, sec_answer_hash from users')]"
```

Password history (after A-13, `customer` has two entries):

```powershell
C:\Apps\convert-markdown\.venv\Scripts\python.exe -c "import sqlite3;[print(*r) for r in sqlite3.connect('data/shop.db').execute('select u.username, h.created_at, h.pw_hash from password_history h join users u on u.id = h.user_id order by h.id')]"
```

Sessions (only SHA-256 hashes of the tokens):

```powershell
C:\Apps\convert-markdown\.venv\Scripts\python.exe -c "import sqlite3;[print(*r) for r in sqlite3.connect('data/shop.db').execute('select u.username, s.token_hash, s.last_seen from sessions s join users u on u.id = s.user_id')]"
```

### Unlock a seeded account (emergency only)

Use this only if `admin`, `manager` or `customer` gets locked by mistake and you cannot wait 15 minutes. It edits the database directly, outside the application, so say so if the instructor is watching. Replace `admin` with the locked account's name:

```powershell
C:\Apps\convert-markdown\.venv\Scripts\python.exe -c "import sqlite3;c=sqlite3.connect('data/shop.db');c.execute('update users set failed_count = 0, locked_until = null where username = ?', ('admin',));c.commit()"
```
