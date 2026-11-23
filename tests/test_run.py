from dissipy.dissipation_rate import dissipation_rates


def load_data() -> dict:
    # load all 7 moorings as dataframes
    list_of_moorings = src.helper.load_pickle(
        name="../../data/mooring/list_of_moorings.pkl"
    )
    mooring_C = src.helper.load_pickle(name="../preprocessing/mooring_C.pkl")
    region_categorization = pd.read_csv("../../derived_data/rcm_infos.csv", index_col=0)
    names = ["A", "B", "C", "D", "E", "F", "G"]
    moorings = {}
    for name, mooring in zip(names, list_of_moorings, strict=False):
        moorings[name] = mooring.set_index("time")
        print(mooring.location, list(mooring.columns))

    return moorings


def sanity_check_figures():
    """
    TODO: unfinished and only necessary for documentation
    """
    cmap = plt.cm.viridis
    color_list = [cmap(i / number_of_moorings) for i in range(number_of_moorings)]
    color_list.append("xkcd:rose")
    discrete_cmap = mcolors.LinearSegmentedColormap.from_list(
        "mooring_ids", color_list, N=number_of_moorings + 1
    )

    fig, ax = plt.subplots(1, figsize=(6, 3), layout="constrained")
    plt.ticklabel_format(axis="y", style="sci", scilimits=(0, 0), useMathText=True)


def test_run() -> None:

    data = load_test_data()
    nsq = data["nsq"]
    uv = data["uv"]
    barotropic_energy = data["barotropic_energy"]
    latitude = data["latitude"]

    dissipation_rate_time_series = dissipation_rates(
        nsq,
        uv,
        barotropic_energy,
        latitude,
    )

    dissipation_rate_time_series.to_csv(DERIVED_DISSIP_FILE)
