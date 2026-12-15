from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"

agent_data = pd.read_csv(DATA_DIR / 'agent_data.csv')
comp_data = pd.read_csv(DATA_DIR / 'composition_data.csv')
patch_data = pd.read_csv(DATA_DIR / 'filtered_patch_notes.csv')