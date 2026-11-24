from typing import Any

import numpy as np
import pandas as pd

import dissipy.equations
import dissipy.helper
import dissipy.wave_energy


def get_mean_N_squared_in_chunk(chunk_time_index, N_squared_series):

    try:
        assert N_squared_series.index[0] <= pd.to_datetime(chunk_time_index[0])
        assert N_squared_series.index[-1] >= pd.to_datetime(chunk_time_index[-1])
        return N_squared_series.loc[chunk_time_index[0] : chunk_time_index[-1]].mean()

    # requested chunk is outside the given time series
    except AssertionError as e:
        print(
            "FROM: available:",
            N_squared_series.index[0],
            "requested:",
            chunk_time_index[0],
            N_squared_series.index[0] - chunk_time_index[0],
        )
        print(
            "TO: available:",
            N_squared_series.index[-1],
            "requested:",
            chunk_time_index[-1],
        )

        # time difference is small, proceed anyway
        if np.abs(N_squared_series.index[0] - chunk_time_index[0]) < pd.Timedelta(
            days=1
        ):
            return N_squared_series.loc[
                chunk_time_index[0] : chunk_time_index[-1]
            ].mean()

        else:
            raise e
            # return np.nan


def dissipation_rates(
    nsq: pd.Series,
    uv: pd.Series,
    barotropic_energy: pd.Series,
    latitude: float,
) -> tuple[pd.Series, dict[str, Any]]:
    """
    TODO: Should include the contents from dissipation_rate.ipynb

    Compute dissipation rates from a buoyancy-frequency-squared series
    and a complex velocity series.

    Parameters
    ----------
    nsq : pd.Series
        Real-valued time series of N^2 (buoyancy frequency squared),
        indexed by time.
    uv : pd.Series
        Complex-valued time series of measured u + i*v velocity,
        sharing nsq's index.
    barotropic_energy: pd.Series
        Complex-valued time series of barotropic energy at the measurement location
        sharing nsq's index.
        #TODO depending on the method, either velocity or energy is easier to obtain

    Returns
    -------
    eps : pd.Series
        Real-valued time series of dissipation rates, same index as nsq.
    diag : dict[str, Any]
        Dictionary of diagnostic quantities (intermediate results,
        parameters used, quality flags, etc.).
    """

    assert nsq.index.equals(uv.index), "nsq and uv must share the same index"

    # TODO PLACEHOLDER Definitions
    # eps: pd.Series = pd.Series(0.0, index=nsq.index, dtype=float)
    diag: dict[str, Any] = {}

    coriolis_frequency_in_rads = dissipy.helper.get_coriolis_frequency(
        latitude, unit="rad/s", absolute=True
    )

    wave_energy_in_chunks = dissipy.wave_energy.wave_energy_time_series(
        nsq, uv, barotropic_energy
    )

    time_stamps = []
    dissipation_rates = []
    for index, wave_energy in wave_energy_in_chunks.iterrows():
        _, indexa, _, indexb, _ = index.split("'")  # time stamp is a time period
        mean_N_squared_in_rads = get_mean_N_squared_in_chunk((indexa, indexb), nsq)
        mean_N_in_rads = np.sqrt(mean_N_squared_in_rads)

        eps = dissipy.equations.calculate_dissipation_rate(
            coriolis_frequency=coriolis_frequency_in_rads,
            buoyancy_frequency=mean_N_in_rads,
            energy_level=wave_energy,
        )
        a = pd.to_datetime(indexa)
        b = pd.to_datetime(indexb)
        time_stamps.append(a + ((b - a) / 2))  # time stamp in the middle of chunk
        dissipation_rates.append(eps)

    eps = pd.Series(index=time_stamps, data=dissipation_rates)
    # dissipation_rate_time_series.to_csv(DERIVED_DISSIP_FILE)
    # print("dissip saved")

    return eps, diag
