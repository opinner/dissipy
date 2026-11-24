import itertools
from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import dissipy.spectra


def wave_energy_time_series(
    nsq: pd.Series,
    uv: pd.Series,
    barotropic_energy: pd.Series,
    TIME_BANDWIDTH_PRODUCT: int = 3,
    MEASUREMENT_PERIOD: float = 1 / 12,  # 2 hour timestep
    window_width_days: int = 30,
) -> pd.Series:
    """
    TODO Should include the contents of IW_energy.ipynb
    """
