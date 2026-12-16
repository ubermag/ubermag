"""Meta package for the Ubermag project."""

import importlib.metadata

import pytest

from .info import debug_info as debug_info

__version__ = importlib.metadata.version(__package__)


def test(*pytest_args: str):
    """Run the Ubermag package tests.

    Parameters
    ----------
    *pytest_args : str
        Additional command-line arguments passed to pytest after the defaults.

    Examples
    --------
    1. Run all tests.

    >>> import ubermag
    ...
    >>> # ubermag.test()

    2. Select tests by name.

    >>> # ubermag.test("-k", "test_version")

    """
    return pytest.main(
        [
            "-m",
            "not travis and not docker",
            "-v",
            "--pyargs",
            "ubermagutil",
            "discretisedfield",
            "ubermagtable",
            "micromagneticmodel",
            "oommfc",
            "micromagnetictests",
            "micromagneticdata",
            "mag2exp",
            # "mumax3c",  # mumax3 is not necessarily available -> no tests
            "ubermag",
            "-l",
            *pytest_args,
        ]
    )  # pragma: no cover
