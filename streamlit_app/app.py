import streamlit as st
import pandas as pd
from tab2 import tab2_main
from pathlib import Path
from cool_plots import create_table

# st.set_page_config(layout="wide")

data_folder = Path('data')

agent_data = pd.read_csv(data_folder / 'agent_data.csv')
comp_data = pd.read_csv(data_folder / 'composition_data.csv')



tab2_main(comp_data, agent_data)