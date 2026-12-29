"""Parametric NACA four-digit airfoil geometry."""

import numpy as np


def generate_naca_4digit(m, p, t, num_points=150):
    """Return closed-loop x/c and y/c coordinates for a NACA four-digit profile.

    Parameters
    ----------
    m : float
        Maximum camber as a fraction of chord (e.g. 0.02 for 2%).
    p : float
        Chordwise location of maximum camber (e.g. 0.4 for 40%).
        For a symmetric profile, set both m and p to zero.
    t : float
        Maximum thickness as a fraction of chord (e.g. 0.12 for 12%).
    num_points : int, optional
        Number of cosine-spaced points on each surface before joining.

    Returns
    -------
    tuple[numpy.ndarray, numpy.ndarray]
        Closed-loop x/c and y/c coordinates.
    """
    if not (0 <= m < 1 and 0 <= t < 1):
        raise ValueError("m and t must be fractions between 0 and 1.")
    if m == 0:
        p = 0.0
    elif not (0 < p < 1):
        raise ValueError("For a cambered airfoil, p must be between 0 and 1.")
    if num_points < 3:
        raise ValueError("num_points must be at least 3.")

    beta = np.linspace(0.0, np.pi, num_points)
    x = 0.5 * (1.0 - np.cos(beta))

    yt = 5.0 * t * (
        0.2969 * np.sqrt(x)
        - 0.1260 * x
        - 0.3516 * x**2
        + 0.2843 * x**3
        - 0.1015 * x**4
    )

    yc = np.zeros_like(x)
    slope = np.zeros_like(x)

    if m > 0:
        front = x <= p
        back = ~front

        yc[front] = (m / p**2) * (
            2.0 * p * x[front] - x[front] ** 2
        )
        slope[front] = (2.0 * m / p**2) * (p - x[front])

        yc[back] = (m / (1.0 - p) ** 2) * (
            (1.0 - 2.0 * p)
            + 2.0 * p * x[back]
            - x[back] ** 2
        )
        slope[back] = (2.0 * m / (1.0 - p) ** 2) * (p - x[back])

    theta = np.arctan(slope)

    xu = x - yt * np.sin(theta)
    yu = yc + yt * np.cos(theta)
    xl = x + yt * np.sin(theta)
    yl = yc - yt * np.cos(theta)

    x_coords = np.concatenate((xu[::-1], xl[1:]))
    y_coords = np.concatenate((yu[::-1], yl[1:]))

    return x_coords, y_coords
