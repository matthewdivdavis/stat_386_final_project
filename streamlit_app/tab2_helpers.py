import streamlit as st 
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

GROUP_BY_OPTIONS = ['None', 
                    'event_name', 
                    'map_name', 
                    'year', 
                    'enemy_composition_type']

def filter_tab_2(comp_data: pd.DataFrame, agent_data: pd.DataFrame) -> dict: 
    with st.sidebar: 
        st.write("Filter Options")

        data_year, year = select_year(comp_data.copy())

        event_names = select_event(data_year.copy()) 

        role_composition = select_composition(data_year.copy(), "Team Composition")

        agents = select_agents(agent_data.copy(), year, "Optional: Select Agents (5 max)", "friendly")

        # teams = select_team(data_year.copy(), "Optional: Select Teams")

        # if st.toggle("Oponent Filters (Optional)", key = "opponent filter"): 
        #     op_roles = select_composition(data_year.copy(), "Optional: Opponent Composition")
        #     op_agents = select_agents(agent_data.copy(), year, "Optional: Select Oppenent Agents (5 max)", "ops")
        #     op_teams = select_team(data_year.copy(), "Optional: Select Opponent Teams", teams)
        # else: 
        #     op_roles, op_agents, op_teams = (None, None, None)

        other_group = select_group_term(data_year.copy(), "Select Grouping Term", agent_data)

    res = {
        "year": year, 
        "event_names": event_names, 
        "role_composition": role_composition, 
        "agents": agents, 
        # "teams": teams, 
        # "op_role": op_roles, 
        # "op_agents": op_agents, 
        # "op_teams": op_teams, 
        "other_group": other_group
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

def group_by_all(data: pd.DataFrame, other = None):
    if other: 
        g = data.groupby(['composition_type', other])
    else: 
        g = data.groupby('composition_type')
    grouped = g.agg(
        total_wins = ('is_win', 'sum'), 
        series_won = ('won_series', 'sum'), 
        total_rounds_won = ('rounds_won', 'sum'), 
        total_rounds_lost = ('rounds_lost', 'sum'),
    ).assign(
        win_loss_ratio=lambda x: x['total_rounds_won'] / x['total_rounds_lost']
    )
    return grouped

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

def select_agents(agent_data: pd.DataFrame, year ,label, k): 
    if year != 'All': 
        try: 
            mask = pd.to_datetime(agent_data['date']).dt.year == year
        except: 
            mask = pd.to_datetime(agent_data['series_date']).dt.year == year
        agents = agent_data.loc[mask, 'agent'].unique()
    else: 
        agents = agent_data['agent'].unique()

    agent_sel = list(st.multiselect(label, options = agents, max_selections=5))
    if len(agent_sel) == 0: 
        return 'Any'
    return agent_sel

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

def select_group_term(data_year: pd.DataFrame, label: str, agent_data: pd.DataFrame)-> str: 
    options = GROUP_BY_OPTIONS
    group_term = st.selectbox(label=label, options=options)
    if group_term == "None":
        return ""
    return group_term

def filter_year(year: str|int, df: pd.DataFrame)-> pd.DataFrame: 
    if year != 'All':
        mask = pd.to_datetime(df['date']).dt.year == year
        data = df.loc[mask, :]
    else: 
        data = df.copy()
    return data

def filter_events(data: pd.DataFrame, event_names):
    if data is None or  data.empty: 
        return 
    mask = data['event_name'].str.contains("|".join(event_names))
    data = data.loc[mask, :]
    return data

def filter_agents(data: pd.DataFrame, agents): 
    if  data is None or data.empty: 
        return 
    if agents != 'Any': 
            mask = data['agents'].str.contains("|".join(agents))
            data = data.loc[mask, :]
    return data

def filter_teams(data: pd.DataFrame, teams): 
    if data is None or data.empty: 
        return 
    if teams != 'Any': 
        mask = data['team_name'].str.contains("|".join(teams))
        data = data.loc[mask, :]
    return data
    