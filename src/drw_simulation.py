"""
drw_simulation.py
-----------------
Simulate AGN light curves using the Damped Random Walk (DRW) /
Ornstein-Uhlenbeck stochastic process.

DRW is characterised by two parameters:
    sigma (σ): variability amplitude — typical size of flux fluctuations
    tau   (τ): characteristic damping timescale — how quickly brightness
               reverts to its long-term mean

Reference: Zu, Kochanek & Peterson (2011), ApJ 735, 80
"""

import numpy as np
import matplotlib.pyplot as plt


def simulate_drw(sigma: float, tau: float, n_points: int = 500,
                 t_end: float = 400.0, seed: int = None) -> tuple:
    """
    Simulate a DRW (Ornstein-Uhlenbeck) light curve.

    The DRW update rule:
        x(t + dt) = x(t) * exp(-dt/tau) + sigma * sqrt(1 - exp(-2dt/tau)) * N(0,1)

    Args:
        sigma:    Variability amplitude (flux units)
        tau:      Characteristic damping timescale (days)
        n_points: Number of time steps
        t_end:    Total observation baseline (days)
        seed:     Random seed for reproducibility

    Returns:
        (t, lc): time array and light curve flux array
    """
    rng = np.random.default_rng(seed)
    t = np.linspace(0, t_end, n_points)
    dt = t[1] - t[0]

    lc = np.zeros(n_points)
    lc[0] = 0.0

    exp_factor = np.exp(-dt / tau)
    noise_amp = sigma * np.sqrt(1.0 - np.exp(-2.0 * dt / tau))

    for i in range(1, n_points):
        lc[i] = lc[i - 1] * exp_factor + noise_amp * rng.standard_normal()

    return t, lc


def simulate_drw_with_gaps(sigma: float, tau: float, n_points: int = 300,
                            t_end: float = 400.0, gap_fraction: float = 0.3,
                            seed: int = None) -> tuple:
    """
    Simulate a DRW light curve with random data gaps (mimicking real observing).

    Args:
        sigma:         Variability amplitude
        tau:           Characteristic damping timescale (days)
        n_points:      Number of observed points (before gaps)
        t_end:         Total observation baseline (days)
        gap_fraction:  Fraction of points to remove as gaps
        seed:          Random seed

    Returns:
        (t_obs, lc_obs, t_full, lc_full): observed (gapped) and full arrays
    """
    rng = np.random.default_rng(seed)
    t_full, lc_full = simulate_drw(sigma, tau, n_points * 2, t_end, seed)

    # Randomly remove gap_fraction of points
    n_remove = int(len(t_full) * gap_fraction)
    gap_indices = rng.choice(len(t_full), size=n_remove, replace=False)
    mask = np.ones(len(t_full), dtype=bool)
    mask[gap_indices] = False

    return t_full[mask], lc_full[mask], t_full, lc_full


def compare_processes(sigma: float = 0.1, tau: float = 20.0,
                       n_points: int = 500, t_end: float = 400.0,
                       seed: int = 42):
    """
    Plot Wiener process vs DRW side by side to show mean reversion.

    Args:
        sigma, tau, n_points, t_end, seed: DRW parameters
    """
    rng = np.random.default_rng(seed)

    # Wiener process (undamped)
    t = np.linspace(0, t_end, n_points)
    n_walkers = 5
    colours = ['steelblue', 'tomato', 'darkorange', 'green', 'purple']

    fig, axes = plt.subplots(2, 1, figsize=(12, 7), sharex=True)

    # Wiener
    for i in range(n_walkers):
        steps = rng.standard_normal(n_points) * np.sqrt(t_end / n_points)
        wiener = np.cumsum(steps)
        axes[0].plot(t, wiener, color=colours[i], lw=0.8, alpha=0.8)
    axes[0].set_title('Wiener Process (undamped random walk)', fontsize=11)
    axes[0].set_ylabel('x')
    axes[0].axhline(0, color='gray', linestyle='--', alpha=0.4)
    axes[0].grid(True, alpha=0.3)

    # DRW (Ornstein-Uhlenbeck)
    for i in range(n_walkers):
        _, lc = simulate_drw(sigma, tau, n_points, t_end, seed=seed + i)
        axes[1].plot(t, lc, color=colours[i], lw=0.8, alpha=0.8)
    axes[1].set_title(f'DRW / Ornstein-Uhlenbeck Process (σ={sigma}, τ={tau} days)', fontsize=11)
    axes[1].set_xlabel('t (days)')
    axes[1].set_ylabel('x')
    axes[1].axhline(0, color='gray', linestyle='--', alpha=0.4, label='Long-term mean')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    fig.suptitle('Wiener vs DRW: DRW reverts to mean, Wiener diverges',
                 fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # Quick demo
    print('Simulating DRW with σ=0.112, τ=11.84 days (Mrk 509 parameters)...')
    t, lc = simulate_drw(sigma=0.112, tau=11.84, n_points=500, t_end=400, seed=0)
    plt.figure(figsize=(10, 4))
    plt.plot(t, lc, color='darkorange', lw=0.8)
    plt.axhline(0, color='gray', linestyle='--', alpha=0.5)
    plt.xlabel('t (days)')
    plt.ylabel('Flux (normalised)')
    plt.title('Synthetic DRW Light Curve (Mrk 509 parameters)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    compare_processes()
