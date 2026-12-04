from datetime import datetime
from typing import Self

import numpy as np
import pandas as pd

from stat_386_final_project import Agent


class Composition:

    def __init__(self, comp_type: str, agent: str|Agent|None=None):
        # retrieves data for the requested composition type. if agent is supplied, filters to the comp type with that agent present
        pass