"""
Python API wrapper for biathlonresults.com
"""

from . import consts
from .api import (
    all_results,
    analytic_results,
    athletes,
    cisbios,
    competitions,
    cup_results,
    cups,
    events,
    organizers,
    results,
    seasons,
    stats,
)

__all__ = [
    "all_results",
    "analytic_results",
    "athletes",
    "cisbios",
    "competitions",
    "consts",
    "cup_results",
    "cups",
    "events",
    "organizers",
    "results",
    "seasons",
    "stats",
]

__author__ = "Ilya Porotikov"
__email__ = "ip.tspl@gmail.com"
__licence__ = "MIT"
__version__ = "0.1.1"
