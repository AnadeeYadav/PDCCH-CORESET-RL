
import numpy as np


def random_policy(configurations, rng):
    """
    Selects a random CORESET configuration.
    """
    return int(rng.integers(0, len(configurations)))


def rule_based_policy(test_data, current_step, configurations):
    """
    Selects a CORESET configuration based on SNR.
    """

    current_row = test_data.iloc[current_step]
    snr = current_row["SNR"]

    if snr < 10:
        selected_level = 4

    elif snr < 20:
        selected_level = 2

    else:
        selected_level = 1

    matching = configurations[
        configurations["Aggregation_Level"] == selected_level
    ]

    return int(matching["Total_CCE"].idxmax())
