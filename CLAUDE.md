# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project Purpose

This is an AI first Python training for Plotly Express.
We understand now that people want to learn and read code less than ever.
This is a course that can be applicable to Python programmers and AI vibe coders.
By taking this course you will be better at data visualization even if you are just a viber and don't know Python.
It is accessible to anyone, even if they have 0 Python coding experience (the reading of the code blocks is optional!)
A person will walk away with important skills for an AI coding future.
	- better data visualization skills and mental models
	- understanding and awareness of Plotly, and Plotly Express
	- understanding if they want to use Plotly, and Plotly Express in their solution

## Project Methodology
- The .ipynb is the core interface where people learn
- We use markdown for the course writing, we use fenced ```` ```text ```` blocks for AI prompts, we use Python code blocks
	- Not HTML `<textarea>`: GitHub's notebook viewer deletes textareas and the prompt inside them, and Colab strips their width
	- Every prompt gets a bold label above it (in 103: **Vague prompt:** and **Effective prompt:**)
	- Every notebook has a "No coding? Use the AI prompts" section right after the intro
- We use uv to manage the environment, save every data visualization as an image file in `images/`, and make them viewable in the .ipynb and the .html portables
- We generate an opening banner for each notebook that is consistent, professional, engaging, clean, and has the actual notebook name in it
- We generate other illustrative diagrams, flow charts, and concept diagrams to supplement the text material beyond the actual data visualizations
- The course is a GitHub repo but every notebook links to a Colab version so people can run it in Colab
	- GitHub repo: `ThatShelbs/data_viz_with_ai_and_plotly_express`, branch `main`
	- Colab link pattern: `https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotly_express/blob/main/<notebook>.ipynb`
- 300 level is not built yet, we build it later because it will be paywalled and not included in the public repo

## Project Rules
- For data visualization, we go above and beyond to make compelling and professional visualizations that follow data visualization best practices
	- We prefer to use viridis and inferno as continuous and discrete color palettes
	- Use color with purpose
	- Legends with too many colors is not good
	- Sorting with intention
	- Knowing when to make it easy to decode the insight vs knowing when to show off with visual flair
	- We avoid situations where labels collide, or are tilted at 45 degrees
	- We ensure accuracy and validate our work
	- We know design principles like data-ink ratio, and the power of trellis or small multiples
	- We are aware of fundamentals and advanced charts
	- We put in a lot of extra work to move beyond a default chart to a thoughtful and powerful chart
	- We don't create misleading charts with axis manipulation or other data pitfalls
- We store files and make the repository very orderly and intuitive so the humans can easily onboard and work on this project
- We write the simplest and easiest to read code possible
	- We avoid parameterization, object oriented programming, and functions unless it is a best practice and highly relevant
	- We avoid over-engineered code, and overly defensive code that isn't necessary for the content
	- We do write simple, easy to understand code, with clear and concise comments
	- Notebook code must also run in Google Colab (stick to pandas + plotly, no local-only dependencies inside notebooks)
- We write plain and engaging prose in markdown explaining the core concepts
	- If something can be said in fewer words but still provide the same impact then do it
	- We avoid AI tells and AI slop writing, such as em dashes, overly symmetric statements, and stuff of that sort
- We prove everything works before ending the objective (run `scripts/build_course.py` and look at the images)
- We work in a few timely jokes and humor every now and then, learning should be fun
- We prefer interesting datasets that are fun to analyze
- Parking lot test, would a 6th grader or 80 year old understand this course even if I printed it out on paper and left it in the Walmart parking lot?
- We search the web and utilize research, other blogs, public knowledge, social media, books to:
	- provide evidence and support our claims with facts and statistics
	- provide high quality supplemental sources and courses for continued learning or deeper reading
	- bring in additional points of view or potential concepts to teach
- We love lists of 3, 5, 10, 15 for things
- We make the onboarding to the course as easy as possible
	- we minimize the setup overhead as much as possible
	- we can utilize Google Colab for instant running of GitHub .ipynb
	- we make a basic .docx Word document job aid that anyone can follow

## Repository Layout

- `datasets/` - package imported, synthetic, and downloaded datasets are saved as .csv and .parquet here (built by `scripts/build_datasets.py`)
- `images/` - course banners, diagrams, and data visualizations. Named `<notebook>_<order>_<description>.png` with a two digit order, e.g. `101_01_banner.png` is the very first image used in the first notebook
- `portables/` - each notebook is also exported as a self-contained .html version and saved here
- `scripts/` - the build scripts that make the datasets, artwork, notebook outputs, portables, and job aid
- `job_aid/` - the .docx job aid
- `start_jupyter.bat` / `start_jupyter.command` - double-click launchers (Windows / Mac) that install uv if missing, run `uv sync`, and open JupyterLab in the repo folder. The .bat also makes a gitignored `Start Jupyter.lnk` shortcut with the Jupyter logo (borrowed from the installed `jupyter_server` package)
- `101_introduction_to_plotly_express.ipynb` - history of package, popularity of package, age of package, comparison with other similar packages, what makes it unique, make 10 fundamental charts (bar chart, time series, etc.)
- `102_data_visualization_best_practices_with_plotly_express.ipynb` - run through 10 best practices of data visualization and also show a bad example and a good example of each rule in a chart
- `103_effective_ai_prompting_with_plotly_express.ipynb` - given a dataset run through prompt engineering best practices and show an ineffective prompt and an effective prompt for 10 different chart types
- `201_introduction_to_advanced_charts_with_plotly_express.ipynb` - very advanced and unusual charts that ought to be used more because they improve upon a fundamental chart or they simply create a lot of cred and visual flair for fun
- `202_using_color_intentionally_with_plotly_express.ipynb` - a deep dive of one of the most important best practices of data visualization, 10 examples of how to use color intentionally with before and after charts
- `301_building_a_plotly_express_skill.ipynb` - don't build yet, list as available on Gumroad | walks you through how to build your own simple basic skill
- `302_using_plotly_express_in_ds_ml.ipynb` - don't build yet, list as available on Gumroad | 15 charts, 5 EDA charts, 5 classifier charts, 5 regression charts, focused on charts that secure buy in from the business vs just simple AUC charts (although those are good too)
- `303_vibing_plotly_express_into_web_apps.ipynb` - don't build yet, list as available on Gumroad | how Plotly Express can be integrated into a vibed React application
- `999_shelbs_plotly_express_skill/` - don't build yet, list as available on Gumroad | a folder with a SKILL.md which will be an advanced skill you can plug and play

## How the Build Works

```
uv sync                                   # install everything
uv run python scripts/build_datasets.py   # (re)make datasets/
uv run python scripts/make_artwork.py     # banners and concept diagrams -> images/
uv run python scripts/build_course.py     # run notebooks, save chart PNGs to images/, export portables/
uv run python scripts/make_job_aid.py     # job_aid/*.docx
```

- Notebook code cells never call `write_image` (Colab has no Chrome for Kaleido). Instead `build_course.py` runs each notebook with a PNG renderer and saves every output of a cell tagged `image:<file_name>` to `images/<file_name>.png`
- When a learner runs a notebook themselves, the charts are interactive. The saved outputs are PNG so they show up on GitHub and in the portables
- Gotcha: Plotly reads any text with two `$` signs (like "$1 grew to $1.79") as LaTeX math and garbles it. Write "dollars" or use one `$` per string
