import streamlit as st 
from tab2_helpers import filter_tab_2
import pandas as pd

def tab2_main(comp_data: pd.DataFrame, agent_data: pd.DataFrame): 
    res_dict = filter_tab_2(comp_data, agent_data)

    year = res_dict['year']
    event_names = res_dict['event_names']
    role_comp = res_dict['role_composition']
    agents = res_dict['agents']
    use_or = res_dict['use_or']
    teams = res_dict['teams']
    op_role = res_dict['op_role']
    op_agents = res_dict['op_agents']
    op_teams = res_dict['op_teams']

    # now what? First step is filter
    # year
    if year != 'All':
        mask = pd.to_datetime(comp_data['date']).dt.year == year
        data = comp_data.loc[mask, :]
    else: 
        data = comp_data.copy()
    # event names
    mask = data['event_name'].str.contains("|".join(event_names))
    data = data.loc[mask, :]
    # agents
    if agents != 'Any': 
        if not use_or:
            mask = data['agents'].str.contains("")
            d = data.loc[mask, :]
            for agent in agents: 
                mask = data['agents'].str.contains(agent)
                d = d.loc[mask, :]
            data = d
        else: 
            mask = data['agents'].str.contains("|".join(agents))
            data = data.loc[mask, :]
    # teams
    if teams != 'Any': 
        mask = data['team_name'].str.contains("|".join(teams))
        data = data.loc[mask, :]

    mask = data['composition_type'] == role_comp
    data = data.loc[mask, :]
    g = data.groupby('composition_type')

    match_count = g.count()['event_id'].iloc[0]
    st.write(f"Number of matches with {role_comp} composition: {match_count}")
    if teams == 'Any':
        st.write(f"Teams with {role_comp} composition:")
        st.write(f"{str(teams)}")


    st.subheader("Filtered Data")
    # st.dataframe(grouped)
    st.dataframe(data)