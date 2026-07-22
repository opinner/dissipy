"""Copyright (c) 2026 Ole Pinner under the MIT license

Dissipy: Dissipation rate time series from moored point measurements of velocity, T and S.
"""

from __future__ import annotations

from . import dissipation_rate, horizontal_kinetic_wave_energy, nsq
from ._version import version as __version__

__all__ = ["__version__", "dissipation_rate", "horizontal_kinetic_wave_energy", "nsq"]
