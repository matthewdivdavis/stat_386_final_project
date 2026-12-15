import pandas as pd

from stat_386_final_project import Agent

full_data = pd.read_csv('data/composition_data.csv')

class Composition:

    _comp_data: pd.DataFrame = None

    picks: int = 0
    wins: int = 0
    winrate: float = 0

    _type: str = ""

    def __init__(self, comp_type: str, agent: str|Agent|None=None, exclude_mirror: bool=False):
        # retrieves data for the requested composition type. if agent is supplied, filters to the comp type with that agent present
        types = ["Double Initiator", "Double Controller", "Double Duelist", "Double Sentinel", "No Initiator", "No Controller", "No Duelist", "No Sentinel"]
        requestedComp = comp_type.title()
        if requestedComp not in types:
            raise ValueError(f"The composition type must be one of the following: {", ".join(types)}")
        self._type = requestedComp
        self._comp_data = full_data[full_data["composition_type"] == requestedComp]
        if agent:
            if isinstance(agent, str):
                requestedAgent = Agent(agent)
            elif isinstance(agent, Agent):
                requestedAgent = agent
            else:
                raise ValueError("The agent field must either be an agent name or Agent object.")
            mask = self._comp_data["agents"].apply(lambda agent_list: requestedAgent.getName() in agent_list)
            self._comp_data = self._comp_data[mask]
            self._type += f" with {requestedAgent}"
        if exclude_mirror:
            self._comp_data = self._comp_data[self._comp_data["enemy_composition_type"] != self._type]
            self._type += " (Non-Mirror)"
        self.picks = self._comp_data.shape[0]
        self.wins = self._comp_data["is_win"].sum()
        self.winrate = self.wins / self.picks if self._comp_data.shape[0] > 0 else 0


    def getStatsByEvent(self):
        return self._comp_data.groupby("event_name").agg(
            event_date_approx=pd.NamedAgg("date", "min"),
            picks=pd.NamedAgg("composition_type", "count"),
            wins=pd.NamedAgg("is_win", "sum"),
            winrate=pd.NamedAgg("is_win", "mean")
        ).sort_values("event_date_approx")

    def getCompData(self) -> pd.DataFrame:
        return self._comp_data if self._comp_data.shape[0] > 0 else None

    def getType(self):
        return self._type