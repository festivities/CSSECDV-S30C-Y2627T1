"""Build CHECKLIST.docx: the course's checklist form, filled in, with screenshots at the end.

Run:  C:\\Apps\\convert-markdown\\.venv\\Scripts\\python.exe docs\\build_checklist.py

The wording and layout follow "docs/specifications/Machine Project Checklist - Web App.pdf".
Screenshots live in docs/checklist_screenshots/ as <item>-<letter>.png. The build stops if an
item has no screenshot or a screenshot is not used.
"""
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

HERE = Path(__file__).parent
SHOTS = HERE / "checklist_screenshots"
TITLE = "Secure Web Development Case Project Checklist"
MEMBERS = ["JACELA, EUGO", "VALLE, JOSE EDGARDO", "NONO, ALEC MARX GABRIEL"]
SECTION = "S30C"
DATE = "December 12, 2026"
SITE = "http://127.0.0.1:8000"

# (number, text). Two-part numbers are section headings; three-part numbers are graded items.
ROWS = [
    ("1.0", "Pre-demo Requirements (must be created before the actual demo)"),
    ("1.1.", "Accounts (at least 1 per type of user)"),
    ("1.1.1.", "Website Administrator"),
    ("1.1.2.", "Product Manager"),
    ("1.1.3.", "Customer"),
    ("2.0", "Demo Requirements"),
    ("2.1.", "Authentication"),
    ("2.1.1.", "Require authentication for all pages and resources, except those specifically intended to be public"),
    ("2.1.2.", "All authentication controls should fail securely"),
    ("2.1.3.", "Only cryptographically strong one-way salted hashes of passwords are stored"),
    ("2.1.4.", "Authentication failure responses should not indicate which part of the authentication data was "
               "incorrect. For example, instead of \"Invalid username\" or \"Invalid password\", just use \"Invalid "
               "username and/or password\" for both"),
    ("2.1.5.", "Enforce password complexity requirements established by policy or regulation"),
    ("2.1.6.", "Enforce password length requirements established by policy or regulation"),
    ("2.1.7.", "Password entry should be obscured on the user's screen (use of dots or asterisks on the display)"),
    ("2.1.8.", "Enforce account disabling after an established number of invalid login attempts (e.g., five attempts "
               "is common). The account must be disabled for a period of time sufficient to discourage brute force "
               "guessing of credentials, but not so long as to allow for a denial-of-service attack to be performed"),
    ("2.1.9.", "Password reset questions should support sufficiently random answers. (e.g., \"favorite book\" is a "
               "bad question because “The Bible” is a very common answer)"),
    ("2.1.10.", "Prevent password re-use"),
    ("2.1.11.", "Passwords should be at least one day old before they can be changed, to prevent attacks on "
                "password re-use"),
    ("2.1.12.", "The last use (successful or unsuccessful) of a user account should be reported to the user at "
                "their next successful login"),
    ("2.1.13.", "Re-authenticate users prior to performing critical operations such as password change"),
    ("2.2.", "Authorization/Access Control"),
    ("2.2.1.", "Use a single site-wide component to check access authorization"),
    ("2.2.2.", "Access controls should fail securely"),
    ("2.2.3.", "Enforce application logic flows to comply with business rules"),
    ("2.3.", "Data Validation"),
    ("2.3.1.", "All validation failures should result in input rejection. Sanitizing should not be used."),
    ("2.3.2.", "Validate data range"),
    ("2.3.3.", "Validate data length"),
    ("2.4.", "Error Handling and Logging"),
    ("2.4.1.", "Use error handlers that do not display debugging or stack trace information"),
    ("2.4.2.", "Implement generic error messages and use custom error pages"),
    ("2.4.3.", "Logging controls should support both success and failure of specified security events"),
    ("2.4.4.", "Restrict access to logs to only website administrators"),
    ("2.4.5.", "Log all input validation failures"),
    ("2.4.6.", "Log all authentication attempts, especially failures"),
    ("2.4.7.", "Log all access control failures"),
]

# item -> [(screenshot, what it shows)]
EVIDENCE = {
    "1.1.1.": [("1.1.1-a", "Signed in as admin. Home shows the role Website Administrator."),
               ("1.1-users", "Users page (/admin/users), seen by the administrator. The seeded accounts admin, manager "
                             "and customer cover the three roles. demo_user and second_cust were registered during "
                             "these tests.")],
    "1.1.2.": [("1.1.2-a", "Signed in as manager. Home shows the role Product Manager.")],
    "1.1.3.": [("1.1.3-a", "Signed in as customer. Home shows the role Customer.")],
    "2.1.1.": [("2.1.1-a", "Signed out, opening /admin/users: the visitor lands on the login page and sees nothing "
                           "protected."),
               ("2.1.1-b", "Signed out, requesting each address: every protected page answers 302 to /login. Only the "
                           "login, registration and forgot-password pages open (200).")],
    "2.1.2.": [("2.1.2-a", "The sid session cookie was changed to the forged value forged123 and /products was opened: "
                           "the visitor is treated as signed out and lands on the login page."),
               ("2.1.2-b", "The same check from the terminal on /orders: 302 to /login, with no content and no "
                           "session.")],
    "2.1.3.": [("2.1.3-a", "The users table. Every password is stored as scrypt$<salt>$<hash> (scrypt, N=2^14, r=8, "
                           "p=1, 32-byte output) with its own random 16-byte salt. There is no plaintext.")],
    "2.1.4.": [("2.1.4-a", "Login with a username that does not exist (nosuchuser)."),
               ("2.1.4-b", "Login with an existing username (customer) and a wrong password: exactly the same "
                           "message.")],
    "2.1.5.": [("2.1.5-a", "Registering with the password alllowercase#2026 (long enough, but no uppercase letter) is "
                           "rejected. Passwords without a lowercase letter, a digit or a symbol get the same "
                           "answer.")],
    "2.1.6.": [("2.1.6-a", "Registering with the password Short#1a (8 characters) is rejected. The minimum is 12 and "
                           "the maximum 128; a 129-character password gets the same answer.")],
    "2.1.7.": [("2.1.7-a", "Register page with both password boxes filled in: only dots are shown."),
               ("2.1.7-b", "Login page with the password filled in: only dots are shown. The change-password (2.1.13) "
                           "and reset (2.1.9) pages below do the same.")],
    "2.1.8.": [("2.1.8-a", "After five wrong passwords for demo_user, the correct password is refused as well, with "
                           "the same message. The lock lasts 15 minutes and then ends on its own."),
               ("2.1.8-b", "Audit log for demo_user, newest first: four \"wrong password\" rows, \"lockout triggered\" "
                           "on the fifth failure, then \"account locked\" for the correct password.")],
    "2.1.9.": [("2.1.9-a", "Registration offers only these five questions, whose answers differ from person to person. "
                           "(The drop-down list was expanded for the screenshot.)"),
               ("2.1.9-b", "Forgot password for manager, with a wrong security answer filled in."),
               ("2.1.9-c", "The result: the reset is refused with a generic message.")],
    "2.1.10.": [("2.1.10-a", "Change password with the correct current password and the same password as the new one: "
                             "rejected. The new password is compared with every password the account has had.")],
    "2.1.11.": [("2.1.11-a", "A second password change right after a successful one: rejected, because the password is "
                             "less than one day old.")],
    "2.1.12.": [("2.1.12-a", "Login after a failed attempt: Home reports the unsuccessful attempt with its time and IP "
                             "address."),
                ("2.1.12-b", "The next login: Home reports the previous successful login.")],
    "2.1.13.": [("2.1.13-a", "Change password asks for the current password. A wrong one was filled in here."),
                ("2.1.13-b", "The result: nothing is changed."),
                ("2.1.13-c", "The administrator creates an account but gives a wrong password for themselves: "
                             "refused, and no account is created.")],
    "2.2.1.": [("2.2.1-c", "The single component in app.py: dispatch() calls authorize() for every request, and the "
                           "ROUTES table lists the roles allowed on each address."),
               ("2.2.1-a", "A customer opens /admin/users: denied."),
               ("2.2.1-b", "The administrator opens /orders: denied as well (least privilege).")],
    "2.2.2.": [("2.2.2-a", "An address that is not in the ROUTES table (/admin/secret) opens nothing, even for the "
                           "administrator."),
               ("2.2.2-b", "The Log out form sent without its CSRF token: denied, and the user stays signed in.")],
    "2.2.3.": [("2.2.3-a", "second_cust's own order is #2. Order #1 belongs to customer."),
               ("2.2.3-b", "second_cust's Cancel form was edited in the browser to cancel order #1 instead: "
                           "denied, because users may act only on their own orders."),
               ("2.2.3-c", "Ordering 11 headsets when only 10 are in stock."),
               ("2.2.3-d", "The result: rejected."),
               ("2.2.3-e", "The product manager deletes a product that still has a pending order: rejected.")],
    "2.3.1.": [("2.3.1-a", "Registering with the username <script>alert(1)</script>."),
               ("2.3.1-b", "The result: rejected outright. The input is not cleaned up and stored."),
               ("2.3.1-c", "A valid free-text product name, <b>Bold</b> & \"quotes\", is kept exactly as typed and shown "
                           "as plain text."),
               ("2.3.1-d", "Form data that is not valid UTF-8 is rejected with HTTP 400.")],
    "2.3.2.": [("2.3.2-a", "Order quantity 101 (the number box's limit was removed in the browser first): rejected by "
                           "the server."),
               ("2.3.2-b", "Product price 1000000.01: rejected.")],
    "2.3.3.": [("2.3.3-a", "Registering with the 2-character username ab: rejected (3 to 30 characters)."),
               ("2.3.3-b", "Adding a product with a 101-character name: rejected (1 to 100 characters).")],
    "2.4.1.": [("2.4.1-a", "A database table was renamed to force a server error, then /products was opened: no stack "
                           "trace, SQL or file path is shown."),
               ("2.4.1-b", "The traceback of that error exists only in the server's own file, data/error.log."),
               ("2.4.1-d", "The audit log records only the name of the exception."),
               ("2.4.1-c", "Even an unsupported HTTP method gets a one-line generic page, with no Python version.")],
    "2.4.2.": [("2.4.2-a", "Custom 404 page in the site's own layout, for /doesnotexist. The custom 400, 403 and 500 "
                           "pages are shown under 2.1.5, 2.2.1 and 2.4.1.")],
    "2.4.3.": [("2.4.3-a", "Successful authentication events: login, logout, registration, password change and "
                           "password reset. The failures are under 2.4.5, 2.4.6 and 2.4.7."),
               ("2.4.3-b", "Successful order and product changes."),
               ("2.4.3-c", "Successful administrator operations on accounts.")],
    "2.4.4.": [("2.4.4-a", "A customer opens /admin/logs: denied."),
               ("2.4.4-b", "The product manager opens /admin/logs: denied."),
               ("2.4.4-c", "The administrator sees the log (first rows shown). It can be filtered, but not edited or "
                           "deleted.")],
    "2.4.5.": [("2.4.5-a", "Audit log filtered by VALIDATION, newest first: one row for every rejected input, with the "
                           "broken rule and the address."),
               ("2.4.5-b", "The rest of the same page.")],
    "2.4.6.": [("2.4.6-a", "Failed authentication attempts, with the username, IP address and real reason. Successful "
                           "attempts are under 2.4.3.")],
    "2.4.7.": [("2.4.7-a", "Audit log filtered by ACCESS: requests without a login, wrong roles, another user's order, "
                           "a missing CSRF token and guest pages opened while signed in.")],
}


def is_item(number):
    return number.count(".") == 3


def add_run(par, text, font, size, bold=False, italic=False):
    run = par.add_run(text)
    run.bold, run.italic, run.font.name, run.font.size = bold, italic, font, Pt(size)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    return run


def shade(cell, fill):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill}"/>'))


def set_widths(table, inches):
    table.autofit = False
    for col, width in zip(table.columns, inches):
        col.width = Inches(width)
    for row in table.rows:
        for cell, width in zip(row.cells, inches):
            cell.width = Inches(width)


def row_flag(row, tag):
    row._tr.get_or_add_trPr().append(OxmlElement(tag))


def bottom_border(par):
    par._p.get_or_add_pPr().append(parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="1" w:color="808080"/></w:pBdr>'))


def page_number(par):
    for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
        run = add_run(par, "", "Arial", 8)
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText")
            el.text = text
        run._r.append(el)


def page_setup(doc):
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    sec.left_margin = sec.right_margin = Inches(0.5)
    sec.top_margin = Inches(0.65)
    sec.bottom_margin = Inches(0.8)
    sec.header_distance = sec.footer_distance = Inches(0.4)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Arial", Pt(10)
    normal.paragraph_format.space_before = normal.paragraph_format.space_after = Pt(0)
    add_run(sec.header.paragraphs[0], TITLE, "Arial", 8, italic=True)
    foot = sec.footer.paragraphs[0]
    foot.style = normal  # the Footer style brings its own tab stops
    foot.paragraph_format.tab_stops.add_tab_stop(Inches(7.4), WD_TAB_ALIGNMENT.RIGHT)
    add_run(foot, "De La Salle University – Computer Technology Department", "Arial", 8, italic=True)
    foot.add_run("\t")
    page_number(foot)
    add_run(sec.footer.add_paragraph(style=normal), "Rev. 02-2026", "Arial", 8, italic=True)


def form_head(doc):
    table = doc.add_table(rows=1, cols=2)
    set_widths(table, [1.6, 5.9])
    table.cell(0, 0).paragraphs[0].add_run().add_picture(str(SHOTS / "logo.png"), width=Inches(1.33))
    cell = table.cell(0, 1)
    add_run(cell.paragraphs[0], "De La Salle University", "Times New Roman", 12, bold=True)
    add_run(cell.add_paragraph(), "College of Computer Studies", "Times New Roman", 11, bold=True)
    cell.add_paragraph()
    add_run(cell.add_paragraph(), TITLE, "Arial", 11, bold=True)
    line = doc.add_paragraph()
    bottom_border(line)
    line.paragraph_format.line_spacing = Pt(3)
    doc.add_paragraph().paragraph_format.line_spacing = Pt(8)

    info = doc.add_table(rows=2, cols=4)
    set_widths(info, [1.25, 3.55, 0.75, 1.95])
    for r, (left, value, right, value2) in enumerate([
            ("Group Members", "\n".join(MEMBERS), "Date:", DATE),
            ("Section:", SECTION, "Grade:", "/58")]):  # the grade itself is the instructor's to write
        for c, text in enumerate((left, value, right, value2)):
            cell = info.cell(r, c)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            add_run(cell.paragraphs[0], text, "Arial", 9 if r == 0 and c == 1 else 10, bold=text == "/58")
            if c in (1, 3):
                shade(cell, "D9D9D9")
                cell._tc.get_or_add_tcPr().append(parse_xml(
                    f'<w:tcBorders {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:color="000000"/></w:tcBorders>'))
    info.cell(1, 3).paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph().paragraph_format.line_spacing = Pt(10)


def form_table(doc):
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    head = table.rows[0]
    head.height = Inches(1.1)
    row_flag(head, "w:tblHeader")
    for cell, text in zip(head.cells, ["Requirement", "Complete (2)", "Incomplete (1)", "Missing (0)"]):
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        add_run(cell.paragraphs[0], text, "Cambria", 10, bold=True)
        if text == "Requirement":
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:textDirection {nsdecls("w")} w:val="btLr"/>'))

    for number, text in ROWS:
        row = table.add_row()
        row_flag(row, "w:cantSplit")
        par, level = row.cells[0].paragraphs[0], 2 if is_item(number) else number.count(".") - 1 if number[-1] == "." else 0
        fmt = par.paragraph_format
        indent = [0.3, 0.6, 1.0][level]
        fmt.left_indent, fmt.first_line_indent = Inches(indent), Inches([-0.3, -0.33, -0.5][level])
        fmt.tab_stops.add_tab_stop(Inches(indent))
        fmt.space_before = fmt.space_after = Pt(1)
        add_run(par, f"{number}\t{text}", "Cambria", 10, bold=not is_item(number))
        if not is_item(number):
            fmt.keep_with_next = True
            for cell in row.cells[1:]:
                shade(cell, "000000")
        else:
            cell = row.cells[1]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_run(cell.paragraphs[0], "✓", "Segoe UI Symbol", 10, bold=True)

    points = 2 * sum(is_item(number) for number, _ in ROWS)
    assert points == 58, points
    row = table.add_row()
    par = row.cells[0].paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_run(par, "TOTAL", "Cambria", 10)
    total = row.cells[1].merge(row.cells[3]).paragraphs[0]
    total.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(total, f"{points}", "Cambria", 10, bold=True)
    add_run(total, " /58", "Cambria", 10)
    set_widths(table, [6.3, 0.4, 0.4, 0.4])
    for cell in head.cells[1:]:
        cell.paragraphs[0].paragraph_format.left_indent = Pt(3)


def add_shot(doc, name):
    par = doc.add_paragraph()
    par.paragraph_format.space_after = Pt(8)
    shape = par.add_run().add_picture(str(SHOTS / f"{name}.png"), width=Inches(6.6))
    if shape.height > Inches(8.2):
        shape.width, shape.height = int(shape.width * Inches(8.2) / shape.height), Inches(8.2)
    shape._inline.graphic.graphicData.pic.spPr.append(parse_xml(  # thin frame: most pages are white on white
        f'<a:ln {nsdecls("a")} w="6350"><a:solidFill><a:srgbClr val="808080"/></a:solidFill></a:ln>'))
    return shape


def evidence(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    add_run(doc.add_paragraph(), "Screenshots", "Arial", 14, bold=True)
    intro = doc.add_paragraph()
    intro.paragraph_format.space_before = intro.paragraph_format.space_after = Pt(6)
    add_run(intro, f"One or more screenshots for every item ticked above, taken on {DATE} from SecureShop running at "
                   f"{SITE} with a freshly seeded database. The address bar is not part of the pictures, so the captions "
                   "name the address where it matters. Dark pictures are terminal output or source code, saved as "
                   "text and opened in the browser. Times in the pictures are UTC.", "Arial", 9)
    for number, text in ROWS:
        if not is_item(number):
            continue
        head = doc.add_heading(level=2)
        head.paragraph_format.space_before, head.paragraph_format.space_after = Pt(10), Pt(3)
        add_run(head, f"{number} {text}", "Cambria", 11, bold=True).font.color.rgb = RGBColor(0, 0, 0)
        for name, caption in EVIDENCE[number]:
            par = doc.add_paragraph()
            par.paragraph_format.keep_with_next = True
            par.paragraph_format.space_after = Pt(3)
            add_run(par, caption, "Arial", 9)
            shape = add_shot(doc, name)
            shape._inline.docPr.set("descr", f"{number} {caption}")  # alt text


def check():
    assert set(EVIDENCE) == {number for number, _ in ROWS if is_item(number)}, "every item needs evidence"
    used = [name for shots in EVIDENCE.values() for name, _ in shots]
    on_disk = {p.stem for p in SHOTS.glob("*.png")} - {"logo"}
    assert len(used) == len(set(used)) and set(used) == on_disk, set(used) ^ on_disk


if __name__ == "__main__":
    check()
    document = Document()
    page_setup(document)
    form_head(document)
    form_table(document)
    evidence(document)
    document.core_properties.title, document.core_properties.author = TITLE, "; ".join(MEMBERS)
    document.save(HERE / "CHECKLIST.docx")
    print("wrote CHECKLIST.docx")
