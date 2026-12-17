import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 
import textwrap

def box_plots(df: pd.DataFrame, comp_type, other, filter_results): 
    if comp_type == 'Any': 
        fig = box_plot_all_comps(df, other)
        st.pyplot(fig)
        plt.close(fig)
        return 
    else: 
        fig = box_plot_comp(df, other, comp_type)
        st.pyplot(fig)
        plt.close(fig)

def box_plot_comp(df: pd.DataFrame, other_g, comp_type): 
    mask = df['composition_type'] == comp_type
    df = df.loc[mask, :]
    if other_g != "":
        fig, ax = plt.subplots(figsize = (8, 1+.25*df[other_g].nunique()))
        sns.boxplot(
            data = df, 
            x = "rounds_won", 
            y = other_g, 
            hue=other_g,
            orient = "h", 
            gap = 0.15, 
            ax = ax
        )
    else: 
        fig, ax = plt.subplots(figsize = (4, 1.5))
        sns.boxplot(
            data = df, 
            x = "rounds_won", 
            # y = other_g, 
            # hue=other_g,
            orient = "h", 
            gap = 0.15, 
            ax = ax
        )

    if other_g!= "" and (df[other_g].nunique() > 1 or other_g == 'year'): 
        ax.legend(title=other_g, bbox_to_anchor=(1.02, 1), loc="upper left")

    ax.set_xlabel("Value")
    ax.set_ylabel("")
    ax.set_title(f"Number of Rounds Won With {comp_type}")
    ax.grid(axis="x", linestyle="--", linewidth=0.7, alpha=0.6)
    ax.set_axisbelow(True)
    
    fig.tight_layout()
    return fig 


def box_plot_all_comps(df: pd.DataFrame, other_g: str|None, var = "rounds_won"): 
    ops = df['composition_type'].unique()
    ops.sort()
    # comps_to_show = list(st.multiselect("Select Composition", options=ops, default=ops))
    comps_to_show = ops
    comps_to_show.sort()
    mask_duel = df['composition_type'] == 'Double Duelist'
    dub_duel = df.loc[mask_duel, :]

    mask_init = df['composition_type'] == 'Double Initiator'
    dub_init = df.loc[mask_init, : ]

    mask_sent = df['composition_type'] == 'Double Sentinel'
    dub_sent = df.loc[mask_sent, :]

    mask_cont = df['composition_type'] == 'Double Controller'
    dub_cont = df.loc[mask_cont, :]

    mask_no_duel = df['composition_type'] == 'No Duelist'
    no_duel = df.loc[mask_no_duel, :]

    mask_no_init = df['composition_type'] == 'No Initiator'
    no_init = df.loc[mask_no_init, :]

    mask_no_sent = df['composition_type'] == 'No Sentinel'
    no_sent = df.loc[mask_no_sent, :]

    mask_no_cont = df['composition_type'] == 'No Controller'
    no_cont = df.loc[mask_no_cont, :]

    dfs = {}

    for comp in comps_to_show: 
        if comp == "Double Duelist": 
            dfs['Double Duelist'] = dub_duel
        elif comp == "Double Controller": 
            dfs['Double Controller'] = dub_cont
        elif comp == "Double Initiator": 
            dfs['Double Initiator'] = dub_init
        elif comp == "Double Sentinel": 
            dfs['Double Sentinel'] = dub_sent
        elif comp == "No Controller": 
            dfs['No Controller'] = no_cont
        elif comp == "No Duelist": 
            dfs['No Duelist'] = no_duel
        elif comp == "No Initiator": 
            dfs['No Initiator'] = no_init
        elif comp == "No Sentinel": 
            dfs['No Sentinel'] = no_sent



    # stack into one long df with a 'category' column

    long = (
        pd.concat(dfs, names=["category"])
        .reset_index(level="category")
    )

    if other_g == "": 
        fig, ax = plt.subplots(figsize = (8, 1+ 0.5 *long['category'].nunique()))
        sns.boxplot(
            data = long, 
            x = var, 
            y = "category", 
            hue="category",
            orient = "h", 
            gap = 0.15, 
            ax = ax
        )
    else: 
        fig, ax = plt.subplots(figsize=(8, 1+ 0.15 * long[other_g].nunique() * long["category"].nunique()))
        sns.boxplot(
            data=long,
            x=var,
            y=other_g,
            hue="category",
            orient="h",
            gap=0.15,
            ax=ax,
        )
    ax.set_xlabel("Value")
    ax.set_ylabel("")
    ax.set_title(f"Number of {var.title()}")
    ax.grid(axis="x", linestyle="--", linewidth=0.7, alpha=0.6)
    ax.set_axisbelow(True)
    
    if other_g != "": 
        ax.legend(title="Category", bbox_to_anchor=(1.02, 1), loc="upper left")
        ax.set_yticks(ax.get_yticks())  # avoids a FixedLocator warning
        ax.set_yticklabels(
            [textwrap.fill(t.get_text(), width=15) for t in ax.get_yticklabels()]
        )
    fig.tight_layout()
    plt.close(fig)
    return fig
