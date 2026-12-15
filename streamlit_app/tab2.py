import streamlit as st 
from tab2_helpers import filter_tab_2, filter_year, filter_events, filter_agents, filter_teams, cool_plots
import pandas as pd

def tab2_main(comp_data: pd.DataFrame, agent_data: pd.DataFrame): 
    res_dict = filter_tab_2(comp_data, agent_data)

    year = res_dict['year']
    event_names = res_dict['event_names']
    role_comp = res_dict['role_composition']
    agents = res_dict['agents']
    # teams = res_dict['teams']
    # op_role = res_dict['op_role']
    # op_agents = res_dict['op_agents']
    # op_teams = res_dict['op_teams']
    other_group = res_dict['other_group']

    comp_data['year'] = pd.to_datetime(comp_data['date']).dt.year

    # now what? First step is filter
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
        return 

    if role_comp != 'Any':
        grouped = group_by_comp(role_comp, data.copy(), other_group)
    else: 
        grouped = group_by_all(data.copy())

    st.dataframe(grouped)

    st.subheader("Plots")

    cool_plots(grouped, role_comp, other_group)

    st.subheader("Filtered Data")
    st.dataframe(data)

def group_by_comp(role_comp: list|str, data: pd.DataFrame, other: str|list = ""): 
    mask = data['composition_type'] == role_comp
    data = data.loc[mask, :]
    if data.empty: 
        st.warning("There are no results. Please Change you filters.")
        return
    if other != "":
        g = data.groupby(['composition_type', other])
    else: 
        g = data.groupby('composition_type')

    grouped = g.agg(
        total_wins = ('is_win', 'sum'), 
        series_won = ('won_series', 'sum'), 
        total_rounds_won = ('rounds_won', 'sum'), 
        total_rounds_lost = ('rounds_lost', 'sum')
    ).assign(
        win_loss_ratio = lambda x: x['total_rounds_won'] / x['total_rounds_lost']
    )
    return grouped


    

def group_by_all(data: pd.DataFrame):
    grouped = data.groupby('composition_type').agg(
        total_wins = ('is_win', 'sum'), 
        series_won = ('won_series', 'sum'), 
        total_rounds_won = ('rounds_won', 'sum'), 
        total_rounds_lost = ('rounds_lost', 'sum'),
    ).assign(
        win_loss_ratio=lambda x: x['total_rounds_won'] / x['total_rounds_lost']
    ).sort_values(by = 'win_loss_ratio', ascending=False)
    return grouped