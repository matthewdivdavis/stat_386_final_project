import streamlit as st 
from streamlit.tab2_helpers import filter_tab_2
import pandas as pd

def tab2_main(comp_data: pd.DataFrame): 
    # with st.expander("Filter Data"): 
    res_dict = filter_tab_2(comp_data)

    st.dataframe(comp_data)

    comp_types = comp_data['composition_type'].unique()

    st.dataframe(comp_types)
