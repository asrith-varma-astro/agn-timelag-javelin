# AGN Time Lag Analysis using JAVELIN & MCMC

Reverberation mapping of Active Galactic Nuclei (AGN) to measure time delays between UV/optical and X-ray continuum emissions, using JAVELIN (Just Another Vehicle for Estimating Lags In Nuclei) with MCMC-based Bayesian inference.

**Summer project supervised by Dr. Mayukh Pahari, IIT Hyderabad (May–July 2024)**

---

## 🔭 What This Project Does

AGN brightness varies across wavelengths over time. Light from the accretion disk's outer regions arrives later than light from inner regions — this time delay (lag) encodes the **physical size and geometry of the accretion disk** around the supermassive black hole.

This project:
1. Models AGN light curve variability using the **Damped Random Walk (DRW)** stochastic process
2. Fits multi-band light curves (UV W2 + Soft/Hard/Total X-rays) using **JAVELIN's MCMC sampler**
3. Estimates **time lags and posterior distributions** of DRW parameters (σ, τ)
4. Compares results between **unfiltered and filtered datasets**
5. Demonstrates the critical impact of **Bayesian priors** on lag recovery

---

## 🧠 Key Physics

### Damped Random Walk (DRW)
AGN variability is modelled as an Ornstein-Uhlenbeck process characterised by:
- **τ (characteristic timescale):** How quickly brightness reverts to its long-term mean
- **σ (variability amplitude):** Typical magnitude of brightness fluctuations

### Reverberation Mapping Transfer Equation
```
ΔL(V, t) = ∫ Ψ(V, τ) ΔC(t − τ) dτ
```
where ΔC(t) is the continuum light curve, ΔL(V,t) the emission-line response, and Ψ(V,τ) the transfer function (velocity-delay map).

### Why MCMC over Cross-Correlation?
Traditional cross-correlation methods fail with **unevenly sampled or gapped data** — a common problem in AGN monitoring. JAVELIN's MCMC approach handles gaps naturally by fitting a probabilistic model to the full light curve.

---

## 📊 Results Summary

### Practice Dataset (Mrk 509) — Rmap Model

| Chains | σ (med) | τ (med) | Lag (days, med) |
|--------|---------|---------|-----------------|
| 1,000  | 0.112   | 11.844  | −1072.9         |
| 10,000 | 0.112   | 11.839  | −1058.5         |

Increasing chains from 1,000 → 10,000 improved posterior convergence with no significant shift in parameter estimates, confirming chain stability.

### Original AGN Source — UV W2 vs X-ray Bands (Pmap Model, 10,000 chains)

#### Unfiltered Data
| Band Pair     | σ (med) | τ (med)  | Lag (days, med) |
|---------------|---------|----------|-----------------|
| W2 vs Soft X  | 1.475   | 6.107    | −0.547          |
| W2 vs Hard X  | 0.886   | 164.015  | +1.765          |
| W2 vs Total X | 1.453   | 7.003    | −0.533          |

#### Filtered Data
| Band Pair     | σ (med) | τ (med)  | Lag (days, med) |
|---------------|---------|----------|-----------------|
| W2 vs Soft X  | 0.273   | 3.103    | −0.516          |
| W2 vs Hard X  | 0.251   | 13.092   | −0.626          |
| W2 vs Total X | 0.278   | 5.331    | −0.514          |

**Key finding:** Filtering significantly reduced σ and τ scatter, bringing Hard X-ray lag estimates in line with Soft and Total X-ray results — indicating the unfiltered outliers were driven by noise.

### Impact of Priors on Lag Recovery
- **Without priors:** Estimated lag ~ 200 days (unphysical overestimate due to data gaps)
- **With informed priors:** Estimated lag ~ 0.5–1 day (physically consistent)

This demonstrates that **well-informed Bayesian priors are essential** for reliable lag estimation in sparsely sampled AGN data.

---

## 📁 Repository Structure

```
agn-timlag-javelin/
│
├── notebooks/
│   └── agn_timelag_analysis.ipynb   # Full pipeline: data loading → DRW fitting → lag estimation
│
├── src/
│   ├── drw_simulation.py            # Synthetic DRW light curve generation & visualisation
│   └── lag_analysis.py              # JAVELIN wrapper: Cont_Model, Rmap_Model, Pmap_Model
│
├── data/
│   └── README.md                    # Dataset format and sources
│
├── results/
│   └── hpd_summary.md               # All HPD tables from the analysis
│
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### 1. Install JAVELIN
```bash
# JAVELIN requires Python 3.x and is best installed via conda
conda create -n javelin_env python=3.8
conda activate javelin_env
pip install javelin
```

### 2. Clone this repo
```bash
git clone https://github.com/asrith-varma-astro/agn-timlag-javelin.git
cd agn-timlag-javelin
pip install -r requirements.txt
```

### 3. Run the notebook
```bash
jupyter notebook notebooks/agn_timelag_analysis.ipynb
```

---

## 🔬 JAVELIN Workflow (from this project)

```python
from javelin.zylc import get_data
from javelin.lcmodel import Cont_Model, Rmap_Model, Pmap_Model

# Step 1: Fit the continuum with DRW
c = get_data(["con.dat"])
cmod = Cont_Model(c)
cmod.do_mcmc(nwalkers=100, nburn=100, nchain=10000, fchain="cont_chain.dat")
cmod.show_hist()
conthpd = cmod.hpd

# Step 2a: Emission line lag (Rmap — spectroscopic)
cy = get_data(["con.dat", "emission.dat"])
rmap = Rmap_Model(cy)
rmap.do_mcmc(conthpd=conthpd, lagtobaseline=0.3, laglimit='baseline',
             nwalkers=100, nburn=100, nchain=10000, fchain="rmap_chain.dat")
rmap.show_hist()

# Step 2b: Continuum-to-continuum lag (Pmap — photometric, UV vs X-ray)
pmap_data = get_data(["con.dat", "xray_band.dat"])
pmap = Pmap_Model(pmap_data)
pmap.do_mcmc(conthpd=conthpd, lagtobaseline=0.3, laglimit='baseline',
             nwalkers=100, nburn=100, nchain=10000, fchain="pmap_chain.dat")
pmap.show_hist()
```

---

## 🛠️ Tech Stack

- **Python 3.8+**
- **JAVELIN** — reverberation mapping and MCMC lag estimation
- **NumPy, SciPy** — numerical methods
- **Matplotlib** — light curve and posterior visualisation
- **emcee** (via JAVELIN) — MCMC sampling backend

---

## 💡 Key Insights for Practitioners

1. **DRW vs alternatives:** Powered-Exponential, Matérn, and Pareto covariance functions are available in JAVELIN but DRW is the most physically motivated for AGN variability.
2. **Chain convergence:** Running 10,000 chains vs 1,000 is essential for stable posteriors — cheap to run overnight, important for publication-quality results.
3. **Prior sensitivity:** The single biggest factor in lag accuracy is the choice of `laglimit` and `lagtobaseline` priors. Always validate against physically expected ranges.
4. **Filtering matters:** Mean-subtraction and sigma-clipping before JAVELIN reduces σ artificially inflated by long-term trends, especially in Hard X-ray bands.

---

## 📚 References

1. Cackett, Bentz & Kara (2021) — Reverberation mapping review, *PASP* 133, 041001
2. Marshall, Ryle & Miller (2008) — Correlated X-ray and optical variability in Mrk 509, *ApJ* 677, 880
3. Peterson (1997) — *An Introduction to Active Galactic Nuclei*, Cambridge University Press
4. Zu, Kochanek & Peterson (2011) — JAVELIN methodology, *ApJ* 735, 80
5. Zu et al. (2016) — JAVELIN GitHub

---

## 👤 Author

**Samanthapudi Asrith Varma**  
BS-MS Physics + Data Science Minor, IISER Mohali  
Summer project at IIT Hyderabad under Dr. Mayukh Pahari  
[LinkedIn](https://www.linkedin.com/in/samanthapudi-asrith-varma-577068263) · [GitHub](https://github.com/asrith-varma-astro)
