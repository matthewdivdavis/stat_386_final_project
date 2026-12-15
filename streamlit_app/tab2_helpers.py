import streamlit as st 
import pandas as pd

def filter_tab_2(comp_data: pd.DataFrame, agent_data: pd.DataFrame) -> dict: 
    with st.sidebar: 
        st.write("Filter Options")

        data_year, year = select_year(comp_data.copy())

        event_names = select_event(data_year.copy()) 

        role_composition = select_composition(data_year.copy(), "Team Composition")

        agents, use_or = select_agents(agent_data.copy(), year, "Optional: Select Agents (5 max)")

        teams = select_team(data_year.copy(), "Optional: Select Teams")

        if st.toggle("Oponent Filters (Optional)"): 
            op_roles = select_composition(data_year.copy(), "Optional: Opponent Composition")
            op_agents = select_agents(agent_data.copy(), year, "Optional: Select Oppenent Agents (5 max)")
            op_teams = select_team(data_year.copy(), "Optional: Select Opponent Teams", teams)
        else: 
            op_roles, op_agents, op_teams = (None, None, None)

    res = {
        "year": year, 
        "event_names": event_names, 
        "role_composition": role_composition, 
        "agents": agents, 
        "use_or": use_or, 
        "teams": teams, 
        "op_role": op_roles, 
        "op_agents": op_agents, 
        "op_teams": op_teams
    }
    return res 


def select_year(comp_data):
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
    return data_year, year

def select_event(data_year: pd.DataFrame): 
    events = data_year.sort_values('date')['event_name'].unique()
    event_sel = list(st.multiselect("Select Events", options = events, key = "select_events"))
    if len(event_sel) == 0: 
        st.caption("*Default is ALL events*")
        return 'Any'
    else: 
        return event_sel

def select_composition(data_year: pd.DataFrame, label: str): 
    comp_list = list(data_year['composition_type'].unique())
    comp_list = ['Any'] + comp_list
    composition = st.selectbox(label, options = comp_list)
    return composition

def select_agents(agent_data: pd.DataFrame, year ,label ): 
    if year != 'All': 
        mask = pd.to_datetime(agent_data['series_date']).dt.year == year
        agents = agent_data.loc[mask, 'agent'].unique()
    else: 
        agents = agent_data['agent'].unique()

    agent_sel = list(st.multiselect(label, options = agents, max_selections=5))
    use_or = st.toggle("Use `OR` Logic")
    if len(agent_sel) == 0: 
        return 'Any', use_or
    return agent_sel, use_or

def select_team(data_year: pd.DataFrame, label, t = None): 
    teams = list(data_year['team_name'].sort_values().unique())
    if t is not None: 
        for i in t: 
            try: 
                teams.remove(i)
            except: 
                pass
    team_sel = st.multiselect(label, options = teams)
    if len(team_sel) == 0: 
        return 'Any'
    return team_sel 

def select_map(t1: str, t2: str, data_year: pd.DataFrame, a1: list[str], a2: list[str], label)-> list[str]: 
    mask = (
        (data_year['team_name'] == (t1 if t1 != 'Any' else data_year['team_name'])) | (data_year['team_name'] == (t2 if t2 != 'Any' else data_year['team_name'])) 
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



def get_team(data_year: pd.DataFrame)-> list: 
    teams = list(data_year['team_name'].sort_values().unique())
    teams = list(st.multiselect("Select Teams To View", options = teams))
    return teams
    