import streamlit as st
import pandas as pd
from tab1 import tab1_main
from tab2 import tab2_main
from pathlib import Path


data_folder = Path('data')

agent_data = pd.read_csv(data_folder / 'agent_data.csv')
comp_data = pd.read_csv(data_folder / 'composition_data.csv')


# tab1, tab2 = st.tabs(['Agent Data', 'Composition Data'])

# with tab1: 
#     tab1_main(agent_data)

# with tab2: 
#     tab2_main(comp_data)

tab2_main(comp_data, agent_data)

st.dataframe(agent_data)