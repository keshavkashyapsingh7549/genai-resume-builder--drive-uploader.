from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

BLUE = HexColor("#1f4fd8")


def safe(v):
    return v.strip() if v else ""


def draw_wrapped(c, text, x, y, max_chars=95, lh=14):
    words = text.split()
    line = ""

    for w in words:
        test = line + w + " "
        if len(test) > max_chars:
            c.drawString(x, y, line)
            y -= lh
            line = w + " "
        else:
            line = test

    if line:
        c.drawString(x, y, line)
        y -= lh

    return y


def heading(c, x, y, title):
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(x, y, title)
    c.setFillColor("black")
    return y - 18


def create_resume_pdf(data, summary, filename="resume.pdf"):

    c = canvas.Canvas(filename, pagesize=A4)
    w, h = A4

    x = 70
    y = h - 60

    # ---------- NAME ----------
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(x, y, safe(data.get("name")))
    y -= 30

    # ---------- CONTACT ----------
    c.setFillColor("black")
    c.setFont("Helvetica", 11)

    contact_lines = [
        f"City: {safe(data.get('city'))}",
        f"Mobile: {safe(data.get('phone'))}",
        f"Email: {safe(data.get('email'))}",
        f"LinkedIn: {safe(data.get('linkedin'))}",
        f"GitHub: {safe(data.get('github'))}",
    ]

    for line in contact_lines:
        c.drawString(x, y, line)
        y -= 14

    y -= 12

    # ---------- PROFILE ----------
    y = heading(c, x, y, "Personal Profile")
    c.setFont("Helvetica", 11)
    y = draw_wrapped(c, summary.replace("Here is", ""), x, y)
    y -= 10

    # ---------- EDUCATION ----------
    y = heading(c, x, y, "Education")

    c.setFont("Helvetica-Bold", 11)
    y = draw_wrapped(
        c,
        f"{safe(data.get('grad_degree'))} — {safe(data.get('grad_college'))} | Score: {safe(data.get('grad_score'))}",
        x, y
    )

    c.setFont("Helvetica", 11)

    y = draw_wrapped(
        c,
        f"XII — {safe(data.get('12_school'))}, {safe(data.get('12_board'))} — {safe(data.get('12_percent'))}%",
        x, y
    )

    y = draw_wrapped(
        c,
        f"X — {safe(data.get('10_school'))}, {safe(data.get('10_board'))} — {safe(data.get('10_percent'))}%",
        x, y
    )

    y -= 10

    # ---------- PROJECTS ----------
    y = heading(c, x, y, "Projects")
    c.setFont("Helvetica", 11)

    for p in [data.get("project1"), data.get("project2")]:
        if p:
            y = draw_wrapped(c, "• " + safe(p), x, y)
            y -= 4

    y -= 8

    # ---------- SKILLS ----------
    y = heading(c, x, y, "Skills")
    c.setFont("Helvetica", 11)

    skills_raw = safe(data.get("skills")).replace("\n", ",")
    for s in [s.strip() for s in skills_raw.split(",") if s.strip()]:
        y = draw_wrapped(c, "• " + s, x, y, 95, 14)

    y -= 8

    # ---------- CERTIFICATIONS (FIXED FONT + BULLETS) ----------
    if data.get("certifications"):
        y = heading(c, x, y, "Certifications")

        c.setFont("Helvetica", 11)   # ✅ force same font

        cert_raw = safe(data.get("certifications")).replace("\n", ",")
        for cert in [c1.strip() for c1 in cert_raw.split(",") if c1.strip()]:
            y = draw_wrapped(c, "• " + cert, x, y, 95, 14)

        y -= 8

    # ---------- HOBBIES (FIXED FORMAT) ----------
    if data.get("hobbies"):
        y = heading(c, x, y, "Hobbies")

        c.setFont("Helvetica", 11)   # ✅ force same font

        hobby_raw = safe(data.get("hobbies")).replace("\n", ",")
        for hby in [h.strip() for h in hobby_raw.split(",") if h.strip()]:
            y = draw_wrapped(c, "• " + hby, x, y, 95, 14)

    c.save()
    return filename
