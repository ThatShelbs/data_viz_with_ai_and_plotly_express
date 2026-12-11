# CLAUDE.md

Guidance for Claude Code when working in this repository. 

## Project Purpose

This is an AI first python training for plotly express. 
We understand now that people want to learn and read code less than ever. 
This is a course that can be applicable to python programmers and AI vibe coders. 
By taking this course you will be better at data visualization even if you are just a viber and don't know python.
It is accessible to anyone, even if they have 0 python coding experience (the reading of the code blocks is optional!)
A person will walk away with important skills for an AI coding future.
	- better data visualization skills and mental models
	- understanding and awareness of Plotly, and plotly express 
	- understanding if they want to use plotly, and plotly express in their solution

## Project Methodology
- The .ipynb is the core interface where people learn
- We use markdown for the course writing, we use HTML texarea for AI Prompts, we use python code blocks
- We use uv data visualization images and save in image file and make viewable in .ipynb and .html portables`
- We generate an opening banner for each notebook that is consistent, professional, engaging, clean, but the banner does have the actual notebook name in it as well 
- We generate other illustrative digrams, flow charts, concept diagrams to supplement the text material beyond the actual data visualizations 
- The course is a github repo but we allow for links to a colab version so people can run in colab
- 300 level is not built yet, we built it later because it will be paywalled and not included in public repo 

## Project Rules
- For data visualization, we go above and beyond to make compelling and professional visualizations that follow data visualization best practices
	- We prefer to use virids and inferno as continuous and discrete color pallettes
	- Use color with purpose 
	- Legends with too many colors is not good
	- Sorting with intention
	- Knowing when to make it easy to decode the insight vs knowing when to show off with visual flair 
	- We avoid situations where labels collide, or are titled at 45 degrees
	- We ensure accuracy and validate our working
	- We know design principles like ink to data ratio, and the power of trellis or small multiples
	- We are aware of fundamentals and advanced charts
	- We put in a lot of extra work to move beyond a default chart to a thoughtful and powerful chart
	- We don't create misleading charts with axis manipulation or other data pitfalls
- We store files and make the repository very orderly and intuitive so the humans can easy onboard and work on this project
- We write the simplest and easiest to read code possible
	- We avoid paramterization, object oriented programming, and functions unless it is a best practice and highly relevant
	- We avoid overly engineered codes, and overly defensive codes that aren't necessary for the content 
	- We do write simple, easy to understand code, with clear and consise comments
- We write plain and engaging prose in markdown explaining the core concepts 
	- If something can be said in less words but still provide the same impact then do it
	- We avoid AI tells and AI slop writing, such as em dashes, overly symmetric statements, and stuff of that sort 
- We prove everything works before ending the objective
- We work in a few timely jokes and humor every now and then, learning should be functions
- We prefer interesting datasets that are fun to analyze
- Parking lot test, would a 6th grader or 80 year old understand this course even if I printed it out on paper and left it in the Walmart parking lot? 
- We search the web and utilize research, other blogs, public knowledge, social media, books to:
	- provide evidence and support our claims with facts and statistics
	- provide high quality supplemental sources and courses for continued learning or deeper reading 
	- bring in additional points of views or potential concepts to teach
- We love lists of 3, 5, 10, 15 for things 
- We make the onboarding to the course as easy as possible
	- we minimize the setup overhead as much as possible
	- we can utilize google colab for instant running of github ipynb
	- we make a basic job .docx word document job aid that anyone can follow 

## Repository Layout

This is a rough outline right now of what I would expect. 

- `datasets` - package imported, synthetic, and simply added datasets are saved as .csv and .parquet here.
- `images` - course banners, assets, data visualization, are all saved here and notated with which notebook they belong to and which order e.g. 101_1_intro_banner.png would be the very first image used in the first notebook.
- `portables` - each notebook is also made into a .html version and saved here 
- `101_introduction_to_altair.ipynb` - history of package, popularity of package, age of package, comparison with other similar packages, what makes it unique, make 10 fundamental charts (bar chart, time series, etc.)
- `102_data_visualation_best_practices_with_altair.ipynb` - run through 10 best practices of data visualization and also show a bad example and a good example of each rule in a chart
- `103_effective_ai_prompting_with_altair.ipynb` - given a dataset run through prompt engineering best practices and show an ineffective prompt and an effective prompt for 10 different chart types 
- `201_introduction_to_advanced_charts_with_altair.ipynb` - let's do very advanced and unusual charts that ought to be used more because they improve upon a fundamental chart or they simply just create a lot of cred and visual flair for fun
- `202_using_color_intentionally_with_altair.ipynb` - this is a deep dive of one of the most important best practices of data visualization, run through 10 examples of how to use color intentionally with before and after charts
- `301_building_an_altair_skill.ipynb` - don't build yet but can list as will be available on gumroad | this will walk you through how to build your own simple basic skill
- `302_using_altair_in_ds_ml.ipynb` - don't build yet but can list as will be available on gumroad | this is 15 charts, 5 EDA charts, 5 classifier charts, 5 regression charts focus more on charts that can secure buy in from the business vs just simple AUC charts (although those are good too)
- `303_vibing_altair_into_web_apps.ipynb` - don't build yet but can list as will be available on gumroad | we will explore how altair can be integrated into a vibed react application 
- `999_shelbs_altair_skill` - don't build yet but can list as will be available on gumroad | this is a folder with a skill.md which will be an advanced skill you can plug and play 