from multiprocessing.sharedctypes import Value
import sys
from datetime import datetime

import numpy as np
import pandas as pd

from stat_386_final_project import Composition, utils

_AGENT_SET = {
    'Astra', 'Breach', 'Brimstone', 'Chamber', 'Clove',
    'Cypher', 'Deadlock', 'Fade', 'Gekko', 'Harbor',
    'Hush', 'Iso', 'Jett', 'KAY/O', 'Kayo', 'Killjoy', 'Miks',
    'Neon', 'Phoenix', 'Raze', 'Reyna', 'Sage', 'Skye',
    'Sova', 'Tejo', 'Veto', 'Viper', 'Vyse', 'Waylay', 'Yoru'
}


class _StatSummary:

        # This class provides a neat little package for summary stats 
        # so they can be easily accessed by name

        picks: int = 0
        avgKills: float = 0
        avgDeaths: float = 0
        totalKills: int = 0
        totalDeaths: int = 0
        KD: float = 0
        winrate: float = 0

        def __init__(self, picks, kills, deaths, wins):
            self.picks = picks
            self.totalKills = kills
            self.totalDeaths = deaths
            self.avgKills = np.divide(kills, picks) if picks != 0 else 0
            self.avgDeaths = np.divide(deaths, picks) if picks != 0 else 0
            self.KD = np.divide(kills, deaths) if deaths != 0 else 0
            self.winrate = np.divide(wins, picks) if picks != 0 else 0



class Agent:

    _stats = _StatSummary(0, 0, 0, 0)

    _agent_data = None
    
    _name = ""


    def __init__(self, agentName: str, period: tuple[datetime, datetime]|None=None):
        # Initializer. Takes the agent name and an optional time period, as a tuple of datetimes.
        # If no tuple is passed, returns Agent object with data from all rows.
        # 
        # If it is, limit data to within that time period
        agentRequested = agentName.capitalize()
        if agentRequested not in _AGENT_SET:
            raise ValueError("You must enter a valid agent name!")
        query = "agent == @agentRequested"
        start = ""
        end = ""
        if period is not None: 
            if len(period) != 2 or not isinstance(period[0], datetime) or not isinstance(period[1], datetime):
                raise ValueError("You must enter two dates for the period!")
            else:
                start = " and series_date > " + period[0]
                end = " and series_date < " + period[1]
        agent_df = utils.agent_data.query(query + start + end)
        self._stats = _StatSummary(agent_df["kills"].sum(), agent_df["deaths"].sum(), agent_df.shape[0], agent_df["map_won"].sum())

    def changes():
        # return list of agent changes as a df, including buff/nerf identificaiton, date, ability affected,
        # and description of change.
        pass