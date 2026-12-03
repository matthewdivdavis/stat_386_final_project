from datetime import datetime

import numpy as np
import pandas as pd


class Agent:

    class _StatSummary:

        # This class provides a neat little package for summary stats 
        # so they can be easily accessed by name

        picks: int = 0
        avgKills: float = 0
        avgDeaths: float = 0
        totalKills: int = 0
        totalDeaths: int = 0
        KD: float = 0

        def __init(self, picks, kills, deaths):
            self.picks = picks
            self.totalKills = kills
            self.totalDeaths = deaths
            self.avgKills = np.divide(kills, picks) if picks != 0 else 0
            self.avgDeaths = np.divide(deaths, picks) if picks != 0 else 0
            self.KD = np.divide(kills, deaths) if deaths != 0 else 0


    _stats = _StatSummary(0, 0, 0)

    _agent_data = None
    
    _name = ""

    def __init__(self, agentName: str, period: tuple[datetime, datetime]|None=None):
        # Initializer. Takes the agent name and an optional time period, as a tuple of datetimes.
        # If no tuple is passed, returns Agent object with data from all rows.
        # 
        # If it is, limit data to within that time period
        pass

    def changes():
        # return list of agent changes as a df, including buff/nerf identificaiton, date, ability affected,
        # and description of change.
        pass

    def inComposition(self, comp_type: str):
        # narrows data down to matches where agent is present in requested composition type
        pass
    
    def againstComposition(self, comp_type: str):
        # narrows data down to matches where agent is present against requested composition type
        pass
