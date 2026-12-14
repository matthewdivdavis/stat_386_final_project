import streamlit as st 
import pandas as pd

def filter_tab_2(comp_data: pd.DataFrame) -> dict: 
    st.write("Options")

    # Selecting the year
    years = list(set(pd.to_datetime(comp_data['date'].unique()).year))
    years.sort()
    years = ['All'] + years
    year = st.select_slider("Match Year", options = years, key = "select_comp_year")


    if year != 'All': 
        mask = pd.to_datetime(comp_data['date']).dt.year == year
        data_year = comp_data.loc[mask, :]
    else: 
        data_year = comp_data.copy()

    event_names = select_event(data_year.copy()) 

    comp_types = data_year['composition_type'].unique()

    st.write("Team Composition")
    c1, c2 = st.columns(2)
    with c1: 
        if st.toggle("Agent Composition", key = "team_1_agent_toggle"): 
            pass
        else: 
            st.caption("Team 1 Composition")
            st.multiselect(label = "None", label_visibility='collapsed', options=comp_types, key = "team_1_select_comp")

    with c2: 
        if st.toggle("Agent Composition", key = "team_2_agent_toggle"): 
            pass
        else: 
            st.caption("Team 2 Composition")
            st.multiselect(label = "None", label_visibility='collapsed', options=comp_types, key = "team_2_select_comp")

    game_map = select_map('Any', 'Any', data_year.copy(), 'Any', 'Any', "Select Map")

def select_map(t1: str, t2: str, data_year: pd.DataFrame, a1: list[str], a2: list[str], label)-> list[str]: 
    mask = (
        (data_year['team_name'] == (t1 if t1 != 'Any' else data_year['team_name'])) | (data_year['team_name'] == (t2 if t2 != 'Any' else data_year['team_name'])) 
        # &
        # (data_year['agent'].str.contains(("|".join(a1) if a1 != 'Any' else ""))) | (data_year['agent'].str.contains(("|".join(a2) if a2 != 'Any' else "")))
    )
    maps = list(data_year.loc[mask, 'map_name'].sort_values().unique())
    maps = ['Any'] + maps

    sel_map = list(st.multiselect(label, options=maps, key = "map_select"))

    if len(sel_map) == 1 and sel_map[0] == 'Any': 
        return 'Any'
    elif len(sel_map) == 0: 
        return 'Any'
    else: 
        return sel_map

def select_event(data_year): 
    pass

def get_team(data_year: pd.DataFrame)-> list: 
    teams = list(data_year['team_name'].sort_values().unique())
    teams = list(st.multiselect("Select Teams To View", options = teams))
    return teams
    