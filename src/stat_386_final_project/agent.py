from multiprocessing.sharedctypes import Value
import sys
from datetime import datetime

import numpy as np
import pandas as pd


_AGENT_SET = {
    'Astra', 'Breach', 'Brimstone', 'Chamber', 'Clove',
    'Cypher', 'Deadlock', 'Fade', 'Gekko', 'Harbor',
    'Hush', 'Iso', 'Jett', 'Kay/o', 'Kayo', 'Killjoy', 'Miks',
    'Neon', 'Phoenix', 'Raze', 'Reyna', 'Sage', 'Skye',
    'Sova', 'Tejo', 'Veto', 'Viper', 'Vyse', 'Waylay', 'Yoru'
}


agent_data = pd.read_csv('data/agent_data.csv')
patch_data = pd.read_csv('data/filtered_patch_notes.csv')

class _StatSummary:

        # This class provides a neat little package for summary stats 
        # so they can be easily accessed by name

        picks: int = 0
        avgKills: float = 0
        avgDeaths: float = 0
        totalKills: int = 0
        totalDeaths: int = 0
        KD: float = 0
        wins: int = 0
        winrate: float = 0

        def __init__(self, picks, kills, deaths, wins):
            self.picks = picks
            self.totalKills = kills
            self.totalDeaths = deaths
            self.avgKills = np.divide(kills, picks) if picks != 0 else 0
            self.avgDeaths = np.divide(deaths, picks) if picks != 0 else 0
            self.KD = np.divide(kills, deaths) if deaths != 0 else 0
            self.wins = wins
            self.winrate = np.divide(wins, picks) if picks != 0 else 0



class Agent:

    stats = _StatSummary(0, 0, 0, 0)

    agent_data = None
    
    _name = ""

    change_list = None


    def __init__(self, agentName: str):
        # Initializer. Takes the agent name.
        agentRequested = agentName.capitalize()
        if agentRequested not in _AGENT_SET:
            raise ValueError("You must enter a valid agent name!")
        if agentRequested == "Kay/o":
            agentRequested = "Kayo"
        _name = agentRequested
        # Set agent_data to rows involving said agent
        self.agent_data = agent_data.query("agent == @agentRequested")
        self.stats = _StatSummary(self.agent_data.shape[0], self.agent_data["kills"].sum(), self.agent_data["deaths"].sum(), self.agent_data["map_won"].sum())
        # Set change_list to list of changes affecting agent 
        self.change_list = patch_data[patch_data["agent"] == agentRequested]
