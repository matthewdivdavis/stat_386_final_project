import streamlit as st
import pandas as pd

def filter_tab_1(agent_data: pd.DataFrame):
    with st.sidebar:
        st.write("Options")

        years = list(set(pd.to_datetime(agent_data['series_date'].unique()).year))
        years.sort()
        years = ['All'] + years
        year = st.select_slider("Match Year", options=years, key = "select_agent_year")

        if year != "All": 
            mask = pd.to_datetime(agent_data['series_date']).dt.year == year
            data_year = agent_data.loc[mask, :]
        else: 
            data_year = agent_data.copy()
        c1, c2 = st.columns(2)
        with c1: 
            team1 = get_team(data_year.copy(), "Team 1")
        with c2: 
            team2 = get_team(data_year.copy(), "Team 2", team1)
        if year != "All": 
                st.caption("*If you can't find a team name you're expecting, that may be because they did not compete in the year you have selected. Toggle the year and search again*")
        if team1 != 'None' or team2 != 'None': 
            st.write("Team Composition")
            st.caption("Select agents to compare compositions")
            c1, c2 = st.columns(2)
            with c1: 
                if team1 != 'None': 
                    agents1 = select_agents(team1, data_year.copy(), "Select Team 1 Agents")
                else: 
                    agents1 = 'Any'
            with c2: 
                if team2 != 'Any': 
                    agents2 = select_agents(team2, data_year.copy(), "Select Team 2 Agents")
                else: 
                    agents2 = 'Any'
        else: 
            agents1 = 'Any'
            agents2 = 'Any'

        game_map = select_map(team1, team2, data_year.copy(), agents1, agents2, "Select Map")

    return data_year, team1, team2, agents1, agents2, game_map

def get_team(data_year: pd.DataFrame, label: str, skip_t: str = "")-> str: 
    teams = list(data_year['team_name'].sort_values().unique())
    try: 
        teams.remove(skip_t)
    except: 
        pass
    teams = ["Any"] + teams
    team = st.selectbox(label, options = teams)
    return team

def select_agents(team: str, df: pd.DataFrame, label: str) -> list [str]: 
    if team != "Any": 
        mask = df['team_name'] == team
        df = df.loc[mask, 'agent'].sort_values().unique()
    else: 
        df = df['agent'].sort_values().unique()
    ops = list(df)
    # ops = ['Any'] + list(df)
    agents = list(st.multiselect(label, options = df, default= ops))
    if len(agents) == 0: 
        st.badge("None selected, will show all breakdowns.")
        return 'Any'
    return agents

def select_map(t1: str, t2: str, data_year: pd.DataFrame, a1: list[str], a2: list[str], label)-> list[str]: 
    mask = (
        (data_year['team_name'] == (t1 if t1 != 'Any' else data_year['team_name'])) | (data_year['team_name'] == (t2 if t2 != 'Any' else data_year['team_name'])) 
        &
        (data_year['agent'].str.contains(("|".join(a1) if a1 != 'Any' else ""))) | (data_year['agent'].str.contains(("|".join(a2) if a2 != 'Any' else "")))
    )
    maps = list(data_year.loc[mask, 'map_name'].sort_values().unique())
    maps = ['Any'] + maps

    sel_map = list(st.multiselect(label, options=maps))

    if len(sel_map) == 1 and sel_map[0] == 'Any': 
        return 'Any'
    elif len(sel_map) == 0: 
        return 'Any'
    else: 
        return sel_map