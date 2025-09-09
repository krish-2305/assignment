# pdf_generator.py
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import blue, black
from io import BytesIO
import re
import textwrap

def generate_pdf(report_text):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    y = height - 50

    # Margins
    left_margin = 50
    right_margin = 50
    max_width = width - left_margin - right_margin  # usable text width

    def draw_text(text, font="Helvetica", size=10, color=black, indent=0, link=None):
        nonlocal y
        c.setFont(font, size)
        c.setFillColor(color)

        # Wrap text so it doesn’t exceed right margin
        wrapped_lines = textwrap.wrap(text, width=int(max_width / (size * 0.6)))

        for line in wrapped_lines:
            text_object = c.beginText(left_margin + indent, y)
            text_object.setFont(font, size)
            text_object.setFillColor(color)
            text_object.textLine(line)
            c.drawText(text_object)

            if link:  # apply clickable link to first wrapped line only
                text_width = c.stringWidth(line, font, size)
                c.linkURL(link, (left_margin + indent, y - 2, left_margin + indent + text_width, y + 10))
                link = None  # prevent multiple links on wrapped lines

            y -= 16
            if y < 50:
                c.showPage()
                y = height - 50

    # Clean markdown-like artifacts
    clean_text = re.sub(r"\*\*|<.*?>|[*#]", "", report_text)
    lines = clean_text.split("\n")

    for line in lines:
        line = line.strip()
        if not line:
            y -= 8
            continue

        # Main Heading
        if line.startswith("AI Use Case Report"):
            draw_text(line, font="Helvetica-Bold", size=16, color=black, indent=0)

        # Section Headings
        elif line in [
            "Industry", "Industry Overview", "Offerings", "Current Trends", 
            "Challenges", "Opportunities", "Competitive Landscape", "Role of AI",
            "AI Strategies of Competitors", "AI/ML Use Cases", "Datasets"
        ]:
            draw_text(line, font="Helvetica-Bold", size=12, color=black, indent=0)
            y -= 4

        # Numbered list items (Use Cases)
        elif re.match(r"^\d+\.", line) or re.match(r"^\d+\s", line):
            draw_text(line, font="Helvetica-Bold", size=11, color=black, indent=20)

        # Subtopics (Objective, AI Application, Benefit)
        elif any(line.startswith(x) for x in ["Objective", "AI Application", "Benefit"]):
            draw_text(line, font="Helvetica", size=10, color=black, indent=40)

        # URLs (Datasets / Kaggle links)
        elif "http" in line:
            match = re.search(r"(https?://\S+)", line)
            if match:
                url = match.group(1).rstrip(")")
                draw_text(url, font="Helvetica", size=10, color=blue, indent=50, link=url)

        # Normal descriptive text
        else:
            draw_text(line, font="Helvetica", size=11, color=black, indent=20)

    c.save()
    buffer.seek(0)
    return buffer
