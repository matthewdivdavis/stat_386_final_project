import streamlit as st
import pandas as pd
from stat_386_final_project import box_plots, filter_tab_2, filter_year, filter_events, filter_agents, group_by_comp, group_by_all
from pathlib import Path

# st.set_page_config(layout="wide")

data_folder = Path('data')

agent_data = pd.read_csv(data_folder / 'agent_data.csv')
comp_data = pd.read_csv(data_folder / 'composition_data.csv')

res_dict = filter_tab_2(comp_data, agent_data)

year = res_dict['year']
event_names = res_dict['event_names']
role_comp = res_dict['role_composition']
agents = res_dict['agents']
other_group = res_dict['other_group']

comp_data['year'] = pd.to_datetime(comp_data['date']).dt.year

# year
data = filter_year(year, comp_data)
# event names
data = filter_events(data, event_names)
# agents
data = filter_agents(data, agents)
# teams
# data = filter_teams(data, teams)

if data is None or data.empty: 
    st.warning("There are no results. Please Change you filters.")
else: 
    if role_comp != 'Any':
        grouped = group_by_comp(role_comp, data.copy(), other_group)
    else: 
        grouped = group_by_all(data.copy(), other_group)

    grouped.sort_values('composition_type')

    st.subheader("Win Rates By Role Composition Summary")
    st.dataframe(grouped)

    box_plots(data, role_comp, other_group, res_dict)