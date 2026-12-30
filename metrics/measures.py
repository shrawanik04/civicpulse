
"""Central definitions for CivicPulse complaint metrics."""

import pandas as pd


def complaint_volume(df: pd.DataFrame) -> int:
    """Return the total number of eligible complaints."""
    return len(df)


def median_time_to_close(df: pd.DataFrame) -> float:
    """Return the median closure time in hours."""
    closed = df.loc[df["is_closed"], "closure_hours"].dropna()

    if closed.empty:
        return 0.0

    return float(closed.median())


def percentile_90_time_to_close(df: pd.DataFrame) -> float:
    """Return the 90th percentile closure time in hours."""
    closed = df.loc[df["is_closed"], "closure_hours"].dropna()

    if closed.empty:
        return 0.0

    return float(closed.quantile(0.90))


def open_backlog(df: pd.DataFrame) -> int:
    """Return the number of complaints still open."""
    return int((~df["is_closed"]).sum())


def share_closed_within_time(df: pd.DataFrame) -> float:
    """Return the percentage of closed complaints within their target."""
    closed = df.loc[df["is_closed"]].dropna(
        subset=["closure_hours", "allowed_hours"]
    )

    if closed.empty:
        return 0.0

    within_time = closed["closure_hours"] <= closed["allowed_hours"]

    return float(within_time.mean() * 100)
