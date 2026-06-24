# Data

## Format

JAVELIN expects plain-text `.dat` files with 3 whitespace-separated columns:

```
time(MJD)   flux   flux_error
57845.1     2.34   0.12
57846.3     2.41   0.11
...
```

## Files used in this project

| File | Description | Source |
|------|-------------|--------|
| `mrk509_con.dat` | Mrk 509 optical continuum (practice dataset) | Peterson et al. archives |
| `mrk509_emission.dat` | Mrk 509 emission line light curve | Peterson et al. archives |
| `con_uv.dat` | UV W2 continuum — original AGN source | XMM-Newton / Swift |
| `soft_xray.dat` | Soft X-ray (0.3–2 keV) light curve | XMM-Newton EPIC |
| `hard_xray.dat` | Hard X-ray (2–10 keV) light curve | XMM-Newton EPIC |
| `total_xray.dat` | Total X-ray (0.3–10 keV) light curve | XMM-Newton EPIC |

## Data not committed

Raw `.dat` files are not committed to this repository. They can be obtained from:
- **Mrk 509:** AGN Watch database (http://www.astronomy.ohio-state.edu/~agnwatch/)
- **XMM-Newton data:** ESA XMM-Newton Science Archive (https://www.cosmos.esa.int/web/xmm-newton/xsa)

Place data files in this `data/` directory and update paths in the notebook accordingly.
