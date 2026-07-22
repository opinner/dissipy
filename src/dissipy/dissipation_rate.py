from typing import Any

import pandas as pd


def dissipation_rates(
    nsq: pd.Series,
    uv: pd.Series,
) -> tuple[pd.Series, dict[str, Any]]:
    """
    Compute dissipation rates from a buoyancy-frequency-squared series
    and a complex velocity series.

    Parameters
    ----------
    nsq : pd.Series
        Real-valued time series of N^2 (buoyancy frequency squared),
        indexed by time.
    uv : pd.Series
        Complex-valued time series, e.g. u + i*v velocity components,
        sharing nsq's index.

    Returns
    -------
    eps : pd.Series
        Real-valued time series of dissipation rates, same index as nsq.
    diag : dict[str, Any]
        Dictionary of diagnostic quantities (intermediate results,
        parameters used, quality flags, etc.).
    """

    assert nsq.index.equals(uv.index), "nsq and uv must share the same index"

    eps: pd.Series = pd.Series(0.0, index=nsq.index, dtype=float)
    diag: dict[str, Any] = {}

    raise NotImplementedError

    return eps, diag
