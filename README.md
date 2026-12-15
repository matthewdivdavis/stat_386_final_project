# Valorant Agent Analysis

The purpose of this project is to analyze the effect agent selection has on the outcome of games. Do certain agents perform better against other ones? What about certain agent compositions?

To answer these questions, we gathered data from professional VALORANT matches at international events. We defined 8 categories of composition types and then compared them against each other in our EDA to see how they compare at a surface level. We also looked at certain compositions with certain agents present to see if performance differences were affected by specific agent selection.

The technical report for the whole project can be found [here](https://matthewdivdavis.github.io/stat_386_final_project), which is the GitHub Project Page for this repo.

## Prereqs
If running the data acquisition yourself, please note that a Google Gemini API key must be loaded into your evnironment. You can get one [here](https://aistudio.google.com/welcome)

## Package
Our package provides two classes for easy analysis of the data. **Agent** filters our collected data to player performances where the requested agent was used, and provides stats in a named attribute for easy access. **Composition** filters the collected data to team performances where the requested composition was used, with the option to specify that a certain agent be present or that only non-mirror matches (i.e. where the enemy composition is different from the primary team's) be included.

Documentation for the package can be accessed [here](https://matthewdivdavis.github.io/stat_386_final_project/package_docs.html)

## Repository Organization
This repo is organized into 7 folders. Below is a table of all relevant folders and files.
| Folder/File | Description |
| :---- | :---- |
| **data** | Folder with acquired data, organized into csv format |
| [agent_data](data/agent_data.csv) | CSV with data from vlr.gg of player performances in professional VALORANT matches |
| [composition_data](data/composition_data.csv) | Same data as agent_data, aggregated by team to show team and composition performances |
| [patch_notes](data/patch_notes.csv) | Raw scraped data from VALORANT's patch note website |
| [filtered_patch_notes](data/filtered_patch_notes.csv) | Cleaned version of patch_notes used in analysis |
| **notebooks** | Folder with jupyter notebook files where code for obtaining data was written |
| [scrape_updates](notebooks/scrape_updates.ipynb) | Notebook containing Claude-generated code for obtaining patch note data |
| [add_buff_nerf_to_patch_notes](notebooks/add_buff_nerf_to_patch_notes.ipynb) | Notebook containing code for adding the buff and nef indicator to the patch data |
| [explore_patch](notebooks/explore_patch.ipynb) | Notebook containing code for EDA on patch data |
| [obtain_match_data](notebooks/obtain_match_data.ipynb) | Notebook containing code for obtaining data using the vlrdevapi package |
| [add_roles_and_comp_types](notebooks/add_roles_and_comp_types.ipynb) | Notebook containing code for imputing player roles and team compositions |
| **src** | Folder containing implementation of our package |
| **dist** | Folder containing distribution files of our package |
| **streamlit_app** | Folder containing streamlit app implementation |
| **website** | Folder containing website implementation, including report and package documentation markdown files |
| **docs** | Folder containing HTML for project website | 