from datetime import datetime
from typing import Self

import numpy as np
import pandas as pd

from stat_386_final_project import Agent


class Composition:

    def __init__(self, comp_type: str, agent: str|Agent|None=None):
        # retrieves data for the requested composition type. if agent is supplied, filters to the comp type with that agent present
        types = ["Double Initiator", "Double Controller", "Double Duelist", "Double Sentinel"]
        requestedComp = comp_type.capitalize()
        if requestedComp not in types:
            raise ValueError(f"The composition type must be one of the following: {", ".join(types)}")
        