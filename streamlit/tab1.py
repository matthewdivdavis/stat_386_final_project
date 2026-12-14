import streamlit as st 
from streamlit.tab1_helpers import filter_tab_1

def tab1_main(agent_data):
    with st.expander("Filter Data"): 
        df_year, t1, t2, a1, a2, game_map = filter_tab_1(agent_data)

        mask = (
            (
                ((df_year['team_name'] == (t1 if t1 != "Any" else df_year['team_name'])) & (df_year['agent'].str.contains(("|".join(a1) if a1 != "Any" else "")))) | 
                ((df_year['team_name'] == (t2 if t2 != "Any" else df_year['team_name'])) & (df_year['agent'].str.contains(("|".join(a2) if a2 != "Any" else ""))))
            )
            &
            (df_year['map_name'].str.contains("|".join(game_map) if game_map != 'Any' else ""))
        )
        df_year = df_year.loc[mask, : ]

    st.subheader("Agent Data")
    st.dataframe(df_year)