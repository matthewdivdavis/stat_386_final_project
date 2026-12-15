import numpy as np
import pandas as pd

_AGENT_SET = {
    'Astra', 'Breach', 'Brimstone', 'Chamber', 'Clove',
    'Cypher', 'Deadlock', 'Fade', 'Gekko', 'Harbor',
    'Hush', 'Iso', 'Jett', 'Kay/o', 'Kayo', 'Killjoy', 'Miks',
    'Neon', 'Phoenix', 'Raze', 'Reyna', 'Sage', 'Skye',
    'Sova', 'Tejo', 'Veto', 'Viper', 'Vyse', 'Waylay', 'Yoru'
}


_agent_data = pd.read_csv('data/agent_data.csv')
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

    _agent_data: pd.DataFrame = None
    
    _name = ""

    _change_list: pd.DataFrame = None


    def __init__(self, agentName: str):
        # Initializer. Takes the agent name.
        agentRequested = agentName.capitalize()
        if agentRequested not in _AGENT_SET:
            raise ValueError("You must enter a valid agent name!")
        if agentRequested == "Kay/o":
            agentRequested = "Kayo"
        self._name = agentRequested
        # Set _agent_data to rows involving said agent
        self._agent_data = _agent_data[_agent_data["agent"] == agentRequested]
        self.stats = _StatSummary(self._agent_data.shape[0], self._agent_data["kills"].sum(), self._agent_data["deaths"].sum(), self._agent_data["map_won"].sum())
        # Set _change_list to list of changes affecting agent 
        self._change_list = patch_data[patch_data["agent"] == agentRequested.upper()]


    # Getter functions that allow the dfs to be accessed without ability to overwrite them. Set to other object for convienience

    def getChanges(self):
        return self._change_list if self._change_list.shape[0] > 0 else None

    def getAgentData(self):
        return self._agent_data


    def getStatsByEvent(self):
        statsdf = self._agent_data.groupby("event_name").agg(
            event_date_approx=pd.NamedAgg("series_date", "min"),
            picks=pd.NamedAgg("agent", "count"),
            totalKills=pd.NamedAgg("kills", "sum"),
            totalDeaths=pd.NamedAgg("deaths", "sum"),
            avgKills=pd.NamedAgg("kills", "mean"),
            avgDeaths=pd.NamedAgg("deaths", "mean"),
            wins=pd.NamedAgg("map_won", "sum"),
            winrate=pd.NamedAgg("map_won", "mean")
        ).sort_values("event_date_approx")
        kdSeries = statsdf["totalKills"] / statsdf["totalDeaths"]
        statsdf.insert(6, "kd", kdSeries)
        return statsdf
        

    def getName(self):
        return self._name