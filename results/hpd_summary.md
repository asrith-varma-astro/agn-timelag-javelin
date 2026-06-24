# HPD Results Summary

All results from Pmap_Model with 10,000 MCMC chains unless stated.

## Practice Dataset: Mrk 509 (Rmap Model)

| Chains | σ low | σ med | σ high | τ low | τ med | τ high | Lag low | Lag med | Lag high |
|--------|-------|-------|--------|-------|-------|--------|---------|---------|----------|
| 1,000  | 0.107 | 0.112 | 0.117  | 10.534| 11.844| 13.144 | −1242.7 | −1072.9 | 1292.1   |
| 10,000 | 0.107 | 0.112 | 0.117  | 10.659| 11.839| 13.107 | −1233.8 | −1058.5 | 1292.5   |

**Key observation:** σ and τ are fully stable across chain lengths. Lag posteriors are wide — reflecting the need for tighter priors.

---

## Original AGN Source — Unfiltered Data

### W2 (UV) vs Soft X-ray
| Parameter | Low | Med | High |
|-----------|-----|-----|------|
| σ | 1.307 | 1.475 | 1.691 |
| τ | 4.694 | 6.107 | 8.199 |
| Lag (days) | −0.559 | −0.547 | −0.528 |
| Width | 0.002 | 0.006 | 0.013 |
| Scale | 0.311 | 0.320 | 0.329 |
| α | 0.000 | 0.001 | 0.003 |

### W2 (UV) vs Hard X-ray
| Parameter | Low | Med | High |
|-----------|-----|-----|------|
| σ | 0.795 | 0.886 | 0.987 |
| τ | 131.394 | 164.015 | 205.02 |
| Lag (days) | 1.350 | 1.765 | 3.576 |
| Width | 0.033 | 0.139 | 0.431 |
| Scale | 0.102 | 0.108 | 0.113 |
| α | 0.001 | 0.003 | 0.009 |

### W2 (UV) vs Total X-ray
| Parameter | Low | Med | High |
|-----------|-----|-----|------|
| σ | 1.252 | 1.453 | 1.675 |
| τ | 5.265 | 7.003 | 10.334 |
| Lag (days) | −0.562 | −0.533 | 3.573 |
| Width | 0.002 | 0.008 | 0.025 |
| Scale | 0.434 | 0.456 | 0.473 |
| α | 0.000 | 0.002 | 0.006 |

---

## Original AGN Source — Filtered Data

### W2 (UV) vs Soft X-ray
| Parameter | Low | Med | High |
|-----------|-----|-----|------|
| σ | 0.249 | 0.273 | 0.305 |
| τ | 2.403 | 3.103 | 3.998 |
| Lag (days) | −0.541 | −0.516 | −0.479 |

### W2 (UV) vs Hard X-ray
| Parameter | Low | Med | High |
|-----------|-----|-----|------|
| σ | 0.224 | 0.251 | 0.283 |
| τ | 10.109 | 13.092 | 17.416 |
| Lag (days) | −1.227 | −0.626 | −0.497 |

### W2 (UV) vs Total X-ray
| Parameter | Low | Med | High |
|-----------|-----|-----|------|
| σ | 0.251 | 0.278 | 0.314 |
| τ | 4.127 | 5.331 | 7.174 |
| Lag (days) | −0.562 | −0.514 | −0.473 |

---

## Key Finding
Filtering removes long-term trends that inflate σ and bias Hard X-ray τ to ~164 days (unfiltered) vs ~13 days (filtered). After filtering, all three X-ray bands show consistent sub-day lags (~0.5 days), consistent with reprocessing close to the central engine.
