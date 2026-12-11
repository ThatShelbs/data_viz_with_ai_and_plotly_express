"""Make the printable Word job aid in job_aid/.

Run with:  uv run python scripts/make_job_aid.py
"""

from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "job_aid" / "plotly_express_course_job_aid.docx"
OUT.parent.mkdir(exist_ok=True)

REPO = "https://github.com/ThatShelbs/data_viz_with_ai_and_plotly_express"
COLAB = "https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotly_express/blob/main/"
PURPLE = RGBColor(0x44, 0x01, 0x54)
MUTED = RGBColor(0x6B, 0x68, 0x80)

doc = Document()

# US Letter, 0.8 inch margins
for section in doc.sections:
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.left_margin = section.right_margin = Inches(0.8)
    section.top_margin = section.bottom_margin = Inches(0.7)

styles = doc.styles
styles["Normal"].font.name = "Calibri"
styles["Normal"].font.size = Pt(11)
for name, size in [("Title", 24), ("Heading 1", 16), ("Heading 2", 13)]:
    styles[name].font.name = "Calibri"
    styles[name].font.size = Pt(size)
    styles[name].font.bold = True
    styles[name].font.color.rgb = PURPLE
    styles[name].paragraph_format.space_before = Pt(12 if name != "Title" else 0)
    styles[name].paragraph_format.space_after = Pt(4)
    styles[name].paragraph_format.keep_with_next = True


def shade(cell, hex_color):
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:color"), "auto")
    shading.set(qn("w:fill"), hex_color)
    cell._tc.get_or_add_tcPr().append(shading)


def table(rows, widths, header=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            cell = t.cell(r, c)
            cell.width = Inches(widths[c])
            cell.text = ""
            run = cell.paragraphs[0].add_run(value)
            run.font.size = Pt(10)
            if header and r == 0:
                run.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                shade(cell, "440154")
            elif r % 2 == 0:
                shade(cell, "F4F3F8")
    doc.add_paragraph()
    return t


def steps(items):
    """Numbered steps written out by hand, so every list starts again at 1."""
    for number, item in enumerate(items, start=1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.space_after = Pt(2)
        p.add_run(f"{number}.  ").bold = True
        p.add_run(item)


def code_block(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    run = p.add_run(text)
    run.font.name = "Consolas"
    run.font.size = Pt(9.5)
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:fill"), "F4F3F8")
    p._p.get_or_add_pPr().append(shading)


# Page 1: banner, what this is, how to start
doc.add_picture(str(ROOT / "images" / "101_01_banner.png"), width=Inches(6.9))
doc.add_paragraph("Data Viz with AI + Plotly Express", style="Title")
intro = doc.add_paragraph()
intro.add_run("Job aid. Print it, stick it next to your screen, and follow along. ").bold = True
intro.add_run("You do not need to know Python. Every chart in the course comes with a prompt you can give an AI assistant.")

doc.add_heading("Start in 60 seconds: Google Colab (recommended)", level=1)
steps([
    "Go to the course page: " + REPO,
    "Click a notebook, for example 101_introduction_to_plotly_express.ipynb.",
    "Click the blue \"Open in Colab\" badge at the top. Sign in with any Google account.",
    "Press Shift + Enter to run each cell, starting at the top. The first cell downloads the course files.",
    "Hover, zoom, and click on the charts. They are interactive.",
])
tip = doc.add_paragraph()
tip.add_run("Just want to read? ").bold = True
tip.add_run("Open any file in the portables folder. Each one is a single web page with every chart included. No install needed.")

doc.add_heading("Or run it on your own computer", level=1)
steps([
    "On the course page, click the green Code button, choose Download ZIP, and unzip it.",
    "Double-click start_jupyter.bat (Windows) or start_jupyter.command (Mac: right-click, then Open, the first time).",
    "Wait a minute or two the first time while it installs everything. Your browser opens to the course.",
    "Keep the black window open while you work. Close it when you are done.",
])
again = doc.add_paragraph()
again.add_run("Next time: ").bold = True
again.add_run("on Windows, double-click the Start Jupyter shortcut (it has the orange Jupyter logo). Drag it to your desktop to keep it handy.")

doc.add_heading("Course map", level=1)
table([
    ["Notebook", "What you learn", "Time"],
    ["101 Introduction to Plotly Express", "History, popularity, and the 10 fundamental charts", "45 min"],
    ["102 Best Practices", "10 rules, each with a bad and a good chart", "45 min"],
    ["103 Effective AI Prompting", "Vague vs effective prompts for 10 chart types", "60 min"],
    ["201 Advanced Charts", "10 charts that upgrade the basics", "45 min"],
    ["202 Using Color Intentionally", "10 before and after color makeovers", "45 min"],
    ["300 level (coming soon, Gumroad)", "Build an AI skill, charts for data science, Plotly in web apps", ""],
], widths=[2.3, 3.6, 0.8])

# Page 2: the prompt checklist and house style
doc.add_page_break()
doc.add_heading("The 10 parts of an effective chart prompt", level=1)
doc.add_paragraph("You rarely need all 10. Goal, Data, and Chart do most of the work. Add the rest when the first draft misses.")
table([
    ["Part", "Say something like"],
    ["1. Goal", "Show which taco truck earned the most in 2025."],
    ["2. Tool", "Use Python and Plotly Express."],
    ["3. Data", "datasets/taco_truck_daily.csv, one row per truck per day, columns truck and revenue."],
    ["4. Chart", "A horizontal bar chart. (Or: recommend a chart and explain why.)"],
    ["5. Encodings", "x = total revenue, y = truck."],
    ["6. Sort", "Biggest bar on top. Days Mon to Sun. Months Jan to Dec."],
    ["7. Color", "Gray bars, highlight the winner in #440154."],
    ["8. Words", "A title that states the insight with a real number. Units in the subtitle."],
    ["9. Guardrails", "Start at zero. No legend. No tilted labels. No 3D."],
    ["10. Check", "Print the numbers behind the chart so I can verify it."],
], widths=[1.3, 5.4])

doc.add_heading("House style prompt (paste at the start of any chart chat)", level=2)
code_block(
    "You are helping me make charts in Python with Plotly Express. For every chart:\n"
    "- Use the plotly_white template and simple code with short comments.\n"
    "- Title = one sentence with the main insight and a real number. Units go in a subtitle.\n"
    "- One color unless color has a job. Use viridis or inferno. Highlight = #440154, others = #c9c6d6.\n"
    "- Sort bars by value unless the order is natural (days, months). Bar axes start at zero.\n"
    "- Long labels? Use horizontal bars. Never rotate text. No 3D, no dual axes.\n"
    "- More than 4 lines? Use small multiples (facet_col).\n"
    "- After the chart, print the numbers behind it so I can check them."
)

doc.add_heading("How to use a prompt (no coding needed)", level=2)
steps([
    "In Colab: run the Setup cell, click the Gemini button, paste the prompt, then press play on the code it writes.",
    "In ChatGPT, Claude, or Gemini: upload the CSV file the prompt names (from the datasets folder) and paste the prompt.",
    "Stuck on code? Paste it into any AI with: \"Explain this code like I have never coded before, one line at a time.\"",
])

# Page 3: chart chooser and best practices
doc.add_page_break()
doc.add_heading("Chart chooser", level=1)
table([
    ["Your question", "Chart", "Plotly Express"],
    ["Which is biggest?", "Bar (sorted)", "px.bar"],
    ["How did it change over time?", "Line", "px.line"],
    ["Do two numbers move together?", "Scatter", "px.scatter"],
    ["What does the spread look like?", "Histogram or box", "px.histogram, px.box"],
    ["What is it made of?", "Stacked bar or treemap", "px.bar, px.treemap"],
    ["Is there a pattern in a grid?", "Heatmap", "px.imshow"],
    ["Where is it happening?", "Map", "px.choropleth"],
    ["How did the rankings change?", "Bump chart", "px.line, reversed y axis"],
    ["Before vs after for many items?", "Dumbbell", "px.line + px.scatter"],
], widths=[2.6, 1.9, 2.2])

doc.add_heading("Best practice checklist (from notebook 102)", level=1)
for item in [
    "Right chart for the job (comparing amounts? use bars)",
    "Sorted with intention",
    "Bar axes start at zero",
    "Every color has a purpose",
    "No clutter: light gridlines, no borders, rounded numbers",
    "Lines labeled directly, no legend hunt",
    "No tilted or overlapping labels",
    "Small multiples instead of spaghetti",
    "The title says the point",
    "The spread is shown, not just the average",
]:
    doc.add_paragraph("☐  " + item)

doc.add_heading("If something goes wrong", level=1)
table([
    ["Problem", "Fix"],
    ["FileNotFoundError: datasets/...", "Run the first (setup) cell of the notebook again. In Colab it downloads the files."],
    ["Chart is blank or missing", "Run the cells in order from the top (Runtime > Run all in Colab)."],
    ["Title shows weird italic math", "Two $ signs in one title. Write \"dollars\" or use only one $."],
    ["Launcher stops with an error", "Unzip the whole folder first. It cannot run from inside a ZIP file. Still stuck? Use Colab."],
    ["AI chart looks wrong", "Tell it what one row means, ask for the numbers behind the chart, and check them."],
], widths=[2.3, 4.4])

footer = doc.add_paragraph()
footer.add_run("Course repo: " + REPO).font.color.rgb = MUTED

doc.save(OUT)
print("saved", OUT.relative_to(ROOT))
