# dissipy

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24840692.svg)](https://doi.org/10.5281/zenodo.24840692)

[![PyPI version][pypi-version]][pypi-link]
[![Conda-Forge][conda-badge]][conda-link]
[![PyPI platforms][pypi-platforms]][pypi-link]

This package provides a method to derive time series of dissipation rates from moored measurements, 

> [!WARNING]
> The underlying theory is described in the **upcoming** publication *Surface-driven near-inertial waves determine the seasonal variability of bottom-near turbulence in the Weddell Sea Bottom Water Gravity Current*  by Pinner & Kanzow.
> Because the publication is still under review, *dissipy* is also not yet final. Unused code is not yet fully cleaned up, breaking changes can occur at any time, and the documentation is not yet available.
> An application of *dissipy* to in-situ data is documented in the [research code to the paper](https://github.com/opinner/pinner2027_JPO_code). A minimal working example will be added to the package documentation.


## Todo list

- [ ] Documentation with application examples
- [ ] add numerical error/ uncertainty calculation 

## Structure

The development of this package follows the [Scientific Python Library Development Guide](https://learn.scientific-python.org/development/), with its structure based on the associated library template [cookie](https://github.com/scientific-python/cookie)

## Status

[![Actions Status][actions-badge]][actions-link]
[![Documentation Status][rtd-badge]][rtd-link]

[![GitHub Discussion][github-discussions-badge]][github-discussions-link]

[![Coverage][coverage-badge]][coverage-link]


<!-- prettier-ignore-start -->
[actions-badge]:            https://github.com/opinner/Dissipy/actions/workflows/ci.yml/badge.svg
[actions-link]:             https://github.com/opinner/Dissipy/actions
[conda-badge]:              https://img.shields.io/conda/vn/conda-forge/Dissipy
[conda-link]:               https://github.com/conda-forge/Dissipy-feedstock
[github-discussions-badge]: https://img.shields.io/static/v1?label=Discussions&message=Ask&color=blue&logo=github
[github-discussions-link]:  https://github.com/opinner/Dissipy/discussions
[pypi-link]:                https://pypi.org/project/Dissipy/
[pypi-platforms]:           https://img.shields.io/pypi/pyversions/Dissipy
[pypi-version]:             https://img.shields.io/pypi/v/Dissipy
[rtd-badge]:                https://readthedocs.org/projects/Dissipy/badge/?version=latest
[rtd-link]:                 https://Dissipy.readthedocs.io/en/latest/?badge=latest
[coverage-badge]:           https://codecov.io/github/org/Dissipy/branch/main/graph/badge.svg
[coverage-link]:            https://codecov.io/github/org/Dissipy

<!-- prettier-ignore-end -->
