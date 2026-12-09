"""
Python API wrapper for biathlonresults.com
"""

from . import consts
from .api import (
    all_results,
    analytic_results,
    athletes,
    categories,
    cisbios,
    competitions,
    cup_results,
    cups,
    disciplines,
    event_types,
    events,
    live_data,
    organizers,
    reports,
    results,
    seasons,
    session_info,
    stat_items,
    stats,
    updates,
)

__all__ = [
    "all_results",
    "analytic_results",
    "athletes",
    "categories",
    "cisbios",
    "competitions",
    "consts",
    "cup_results",
    "cups",
    "disciplines",
    "event_types",
    "events",
    "live_data",
    "organizers",
    "reports",
    "results",
    "seasons",
    "session_info",
    "stat_items",
    "stats",
    "updates",
]

__author__ = "Ilya Porotikov"
__email__ = "ip.tspl@gmail.com"
__licence__ = "MIT"
__version__ = "0.2.0"
