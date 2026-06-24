"""
lag_analysis.py
---------------
Convenience wrappers around JAVELIN's Cont_Model, Rmap_Model, and Pmap_Model
for AGN reverberation mapping time lag analysis.

Models:
    Cont_Model  — fits DRW continuum; produces sigma/tau HPD priors
    Rmap_Model  — spectroscopic lag (continuum → emission line)
    Pmap_Model  — photometric lag (continuum → continuum, e.g. UV vs X-ray)

Reference: Zu et al. (2016), github.com/nye17/javelin
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from javelin.zylc import get_data
from javelin.lcmodel import Cont_Model, Rmap_Model, Pmap_Model


# ── Continuum fitting ─────────────────────────────────────────────────────────

def fit_continuum(con_file: str, nwalkers: int = 100, nburn: int = 100,
                  nchain: int = 10000, fchain: str = 'cont_chain.dat',
                  show_hist: bool = True) -> np.ndarray:
    """
    Fit the continuum light curve with a DRW model using MCMC.

    Args:
        con_file:  Path to continuum .dat file (columns: time, flux, err)
        nwalkers:  Number of MCMC walkers
        nburn:     Burn-in steps per walker
        nchain:    Production chain steps per walker
        fchain:    Output chain filename
        show_hist: If True, plot 1D posterior histograms

    Returns:
        conthpd: HPD array, shape (3, n_params), rows = [low, med, high]
    """
    c = get_data([con_file])
    cmod = Cont_Model(c)
    cmod.do_mcmc(nwalkers=nwalkers, nburn=nburn, nchain=nchain, fchain=fchain)

    if show_hist:
        cmod.show_hist()

    conthpd = cmod.hpd
    print(f'\nContinuum HPD (sigma, tau):')
    print(f'  Low:  {conthpd[0]}')
    print(f'  Med:  {conthpd[1]}')
    print(f'  High: {conthpd[2]}')
    return conthpd


# ── Spectroscopic lag (continuum → emission line) ─────────────────────────────

def emission_line_lag(con_file: str, line_file: str, conthpd: np.ndarray,
                       nwalkers: int = 100, nburn: int = 100, nchain: int = 10000,
                       lagtobaseline: float = 0.3, laglimit: str = 'baseline',
                       fchain: str = 'rmap_chain.dat', show_hist: bool = True) -> dict:
    """
    Estimate emission-line lag using JAVELIN Rmap_Model (spectroscopic).

    Args:
        con_file:       Path to continuum .dat file
        line_file:      Path to emission-line .dat file
        conthpd:        HPD array from fit_continuum()
        nwalkers:       MCMC walkers
        nburn:          Burn-in steps
        nchain:         Production chain steps
        lagtobaseline:  Log-prior penalty factor for large lags
        laglimit:       Lag boundary ('baseline' = observing window)
        fchain:         Output chain filename
        show_hist:      If True, plot posterior histograms

    Returns:
        dict with keys 'hpd', 'lag_med', 'width_med', 'scale_med'
    """
    cy = get_data([con_file, line_file])
    rmap = Rmap_Model(cy)
    rmap.do_mcmc(
        conthpd=conthpd,
        lagtobaseline=lagtobaseline,
        laglimit=laglimit,
        nwalkers=nwalkers, nburn=nburn, nchain=nchain,
        fchain=fchain
    )

    if show_hist:
        rmap.show_hist()

    hpd = rmap.hpd
    print(f'\nRmap HPD [log_sigma, log_tau, lag, width, scale]:')
    for label, row in zip(['Low', 'Med', 'High'], hpd):
        print(f'  {label}: {row}')

    return {
        'hpd': hpd,
        'lag_med': hpd[1][2],
        'width_med': hpd[1][3],
        'scale_med': hpd[1][4],
    }


# ── Photometric lag (UV vs X-ray continua) ────────────────────────────────────

def continuum_lag(con_file: str, band_file: str, conthpd: np.ndarray,
                   band_name: str = 'X-ray', nwalkers: int = 100,
                   nburn: int = 100, nchain: int = 10000,
                   lagtobaseline: float = 0.3, laglimit: str = 'baseline',
                   fchain: str = None, show_hist: bool = True) -> dict:
    """
    Estimate UV-to-X-ray continuum lag using JAVELIN Pmap_Model (photometric).

    Args:
        con_file:       Path to UV continuum .dat file
        band_file:      Path to X-ray band .dat file
        conthpd:        HPD array from fit_continuum()
        band_name:      Label for the X-ray band (for display)
        nwalkers:       MCMC walkers
        nburn:          Burn-in steps
        nchain:         Production chain steps
        lagtobaseline:  Log-prior penalty factor for large lags
        laglimit:       Lag boundary
        fchain:         Output chain filename (auto-generated if None)
        show_hist:      If True, plot posterior histograms

    Returns:
        dict with HPD values and median lag
    """
    if fchain is None:
        fchain = f'pmap_{band_name.replace(" ", "_").lower()}_chain.dat'

    data = get_data([con_file, band_file])
    pmap = Pmap_Model(data)
    pmap.do_mcmc(
        conthpd=conthpd,
        lagtobaseline=lagtobaseline,
        laglimit=laglimit,
        nwalkers=nwalkers, nburn=nburn, nchain=nchain,
        fchain=fchain
    )

    if show_hist:
        pmap.show_hist()

    hpd = pmap.hpd
    print(f'\nPmap HPD — UV W2 vs {band_name}:')
    for label, row in zip(['Low', 'Med', 'High'], hpd):
        print(f'  {label}: {row}')

    return {
        'band': band_name,
        'hpd': hpd,
        'sigma_med': hpd[1][0],
        'tau_med': hpd[1][1],
        'lag_med': hpd[1][2],
    }


# ── Summary plot ──────────────────────────────────────────────────────────────

def plot_lag_comparison(results_unfiltered: list, results_filtered: list):
    """
    Bar chart comparing median lags between unfiltered and filtered datasets.

    Args:
        results_unfiltered: list of dicts from continuum_lag() for unfiltered data
        results_filtered:   list of dicts from continuum_lag() for filtered data
    """
    bands   = [r['band'] for r in results_unfiltered]
    lags_u  = [r['lag_med'] for r in results_unfiltered]
    lags_f  = [r['lag_med'] for r in results_filtered]

    x = np.arange(len(bands))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(x - width/2, lags_u, width, label='Unfiltered', color='steelblue', alpha=0.8)
    ax.bar(x + width/2, lags_f, width, label='Filtered',   color='darkorange', alpha=0.8)
    ax.axhline(0, color='black', lw=0.8, linestyle='--')
    ax.set_xticks(x)
    ax.set_xticklabels([f'W2 vs {b}' for b in bands])
    ax.set_ylabel('Median Lag (days)')
    ax.set_title('UV W2 vs X-ray Lags: Unfiltered vs Filtered (Pmap, 10,000 chains)')
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.show()
