"""Shared plotting style for all notebooks.

One place for colours and figure defaults, so every figure in the project
uses the same visual grammar (same grey context, same diverging scale,
same cluster colours later on).
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "figures"
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"

# Text and context inks
INK = "#191919"
INK_2 = "#666666"
GRID = "#e6e6e6"
CONTEXT = "#b8b8b8"      # grey for "all other countries"

# Single accent (one series) and sequential ramp (blue, light -> dark)
ACCENT = "#257de0"
SEQ_BLUE = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]

# Categorical slots in fixed order (validated palette). Used for clusters later.
CATEGORICAL = ["#257de0", "#f47230", "#00b894", "#f2a600",
               "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]

# Cluster colours: five hues chosen with the palette validator so that all
# pairs stay distinguishable (also with colour-vision deficiency) on scatter
# plots and maps. Every cluster also gets its own marker and a direct label.
CLUSTER_COLORS = {
    "Oil": "#e24d8b",
    "Hydro": "#1757ac",
    "Gas": "#9887ef",
    "Wind, solar & bio": "#008a17",
    "Coal & nuclear": "#f2a600",
}
CLUSTER_MARKERS = {"Oil": "o", "Hydro": "s", "Gas": "^",
                   "Wind, solar & bio": "D", "Coal & nuclear": "v"}

# Diverging blue <-> red with a grey midpoint (only where zero is meaningful)
DIVERGING = LinearSegmentedColormap.from_list(
    "blue_grey_red", ["#0e3d7e", "#338ced", "#efefef", "#ec4647", "#8f1d1e"])
SEQUENTIAL = LinearSegmentedColormap.from_list("blue_seq", SEQ_BLUE)

# Readable feature names for axes and tables
LABELS = {
    "log_energy_pc": "Energy use per person (log10 kWh)",
    "log_elec_pc": "Electricity generated per person (log10 kWh)",
    "coal_share": "Coal, % of electricity",
    "gas_share": "Gas, % of electricity",
    "oil_share": "Oil, % of electricity",
    "nuclear_share": "Nuclear, % of electricity",
    "hydro_share": "Hydro, % of electricity",
    "wind_solar_share": "Wind + solar, % of electricity",
    "other_renew_share": "Bioenergy & other renewables, % of electricity",
    "gdp_pc": "GDP per person (PPP $)",
    "hdi": "Human Development Index",
    "life_exp": "Life expectancy (years)",
    "child_mort": "Child mortality (per 1,000 born)",
    "internet": "Internet users (% of people)",
}
SHORT = {
    "log_energy_pc": "Energy/person", "log_elec_pc": "Electricity/person",
    "coal_share": "Coal", "gas_share": "Gas", "oil_share": "Oil",
    "nuclear_share": "Nuclear", "hydro_share": "Hydro",
    "wind_solar_share": "Wind+solar", "other_renew_share": "Bio & other",
    "gdp_pc": "GDP/person", "hdi": "HDI", "life_exp": "Life exp.",
    "child_mort": "Child mort.", "internet": "Internet",
}


def apply():
    """Set matplotlib defaults: thin marks, recessive axes, no top/right spines."""
    mpl.rcParams.update({
        "figure.dpi": 110,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.labelcolor": INK,
        "axes.edgecolor": INK_2,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": False,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": INK_2,
        "ytick.color": INK_2,
        "text.color": INK,
        "legend.frameon": False,
        "lines.linewidth": 2,
    })


# Figures for slides are drawn at the exact size of their box on a 13.33-inch
# (16:9) slide, so point sizes are true: 12 pt on the slide ≈ 24 px when the
# slide is shown at 1920 × 1080.
SLIDE_W = 11.28          # inches: width of the picture box on the slide
SLIDE_RC = {
    "font.size": 12,
    "axes.titlesize": 13,
    "axes.labelsize": 12,
    "xtick.labelsize": 12,
    "ytick.labelsize": 12,
    "legend.fontsize": 12,
    "axes.linewidth": 0.9,
}


def save_slide(fig, name):
    """Save a presentation version of a figure into figures/slides/."""
    out = FIG_DIR / "slides"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.png", dpi=200)


def save(fig, name):
    """Save a figure as PNG (for slides) and SVG (vector) into figures/."""
    FIG_DIR.mkdir(exist_ok=True)
    fig.savefig(FIG_DIR / f"{name}.png")
    fig.savefig(FIG_DIR / f"{name}.svg")
