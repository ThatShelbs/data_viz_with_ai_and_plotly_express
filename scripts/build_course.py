"""Run every course notebook, save its charts to images/, and export portables/*.html.

Run with:  uv run python scripts/build_course.py            (all notebooks)
           uv run python scripts/build_course.py 102        (only notebooks starting with 102)

What it does for each notebook
1. Runs it top to bottom with a PNG chart renderer, so the saved outputs show up
   on GitHub and in the HTML portables. (Learners who run it get interactive charts.)
2. Saves the chart from every code cell tagged "image:<file_name>" to images/<file_name>.png
3. Saves the notebook with its outputs
4. Exports a self-contained HTML copy (images embedded, web links open in a new tab,
   AI prompts in gray boxes) to portables/
"""

import base64
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
PORTABLES = ROOT / "portables"
PORTABLES.mkdir(exist_ok=True)

# Runs before the notebook's own code, then gets removed again
RENDER_SETUP = """
import plotly.io as pio
pio.renderers.default = "png"
pio.renderers["png"].scale = 2
pio.templates["plotly_white"].layout.width = 1000
"""

PROMPT_STYLE = """<style>
.jp-RenderedMarkdown pre { background: #f4f3f8; border-radius: 6px; padding: 12px 14px; white-space: pre-wrap; }
</style>
"""

only = sys.argv[1] if len(sys.argv) > 1 else ""
notebooks = sorted(p for p in ROOT.glob("[12]0*.ipynb") if p.name.startswith(only))

for path in notebooks:
    print(f"running {path.name} ...")
    nb = nbformat.read(path, as_version=4)

    nb.cells.insert(0, nbformat.v4.new_code_cell(RENDER_SETUP))
    NotebookClient(nb, timeout=900, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}}).execute()
    nb.cells.pop(0)

    count = 0
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        count += 1
        cell.execution_count = count
        for output in cell.get("outputs", []):
            if "execution_count" in output:
                output["execution_count"] = count

        names = [t.split(":", 1)[1] for t in cell.metadata.get("tags", []) if t.startswith("image:")]
        pngs = [o["data"]["image/png"] for o in cell.get("outputs", []) if "image/png" in o.get("data", {})]
        if names and len(pngs) != len(names):
            raise RuntimeError(f"{path.name}: cell tagged {names} made {len(pngs)} images")
        for name, png in zip(names, pngs):
            (IMAGES / f"{name}.png").write_bytes(base64.b64decode(png))

    nbformat.write(nb, path)

    exporter = HTMLExporter(template_name="lab")
    exporter.embed_images = True
    html, _ = exporter.from_notebook_node(nb, resources={"metadata": {"path": str(ROOT)}})
    # Open web links (like the Colab badge) in a new tab. Colab refuses to load inside
    # a frame, so without this the badge does nothing in previews like Outlook, Teams or OneDrive
    html = html.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    # Show the AI prompts (text blocks in markdown cells) as gray boxes that wrap long lines, like GitHub and Colab do
    html = html.replace("</head>", PROMPT_STYLE + "</head>", 1)
    (PORTABLES / f"{path.stem}.html").write_text(html, encoding="utf-8")
    print(f"  done: {count} code cells, portable saved")
