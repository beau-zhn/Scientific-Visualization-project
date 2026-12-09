# Energy profiles and wellbeing — a clustering study of 160 countries

Scientific and Data Visualization project · Università degli Studi di Milano

📊 **Presentation:** [slides on Google Slides](https://docs.google.com/presentation/d/1EuawcC5LSQAtMU4F2KDtqj_56hdsPpvk/edit?usp=sharing)

**Question.** Do countries that use energy in a similar way also live similarly well?

We group countries by their **energy profile only** (how much energy and electricity
per person, and which sources produce their electricity). Then we check whether
those groups differ in **wellbeing** — GDP per person, Human Development Index,
life expectancy, child mortality, internet access — variables the grouping never saw.

## Two blocks of variables

| Block | Role | Variables |
|---|---|---|
| Energy profile | builds the clusters | energy use / person, electricity / person (log10), % of electricity from coal, gas, oil, nuclear, hydro, wind + solar, bioenergy & other |
| Wellbeing | describes and validates the clusters | GDP / person (PPP), HDI, life expectancy, child mortality, internet users |

Keeping the blocks apart avoids circular conclusions: a variable used to build the
clusters cannot be used to show that the clusters are meaningful.

## Notebooks

| # | Notebook | What it does |
|---|---|---|
| 01 | `notebooks/01_data_preparation.ipynb` | removes regional aggregates and countries < 1 M people, averages 2018–2022, builds both blocks |
| 02 | `notebooks/02_pca.ipynb` | PCA with parallel analysis, loadings, correlation circle, PC1–PC2 map coloured by HDI |
| 03 | `notebooks/03_clustering.ipynb` | k-means (k = 5) on 4 PCs: elbow, silhouette, bootstrap stability, mean-shift comparison, cluster profiles, world map |
| 04 | `notebooks/04_validation.ipynb` | external validation on wellbeing: Kruskal–Wallis + BH, ε², pairwise Mann–Whitney + Holm with Cliff's δ, energy-adjusted residuals |
| 05 | `notebooks/05_explaining_clusters.ipynb` | surrogate models with cross-validation vs baseline; random-forest permutation importance; 6-leaf decision tree; multinomial Lasso odds ratios (forest plot); univariate vs multivariate evidence |

**Clusters found (energy data only):** Oil (23), Hydro (39), Wind, solar & bio (28),
Gas (34), Coal & nuclear (36) — see `figures/15_cluster_map.png`.

**Main findings**
1. The five clusters differ strongly in all five wellbeing measures (ε² 0.33–0.50, all q < 1e-9),
   although wellbeing was never used to build them.
2. At the **same energy use per person**, the *Wind, solar & bio* cluster lives better than expected
   and the *Gas* cluster worse (`figures/19_mix_beyond_amount.png`). This is an association, not a
   causal effect: wealth, geography and resource dependence run through both groups.
3. The clusters are defined by the electricity **mix**, not by the amount of energy: six simple
   share rules recover them with balanced accuracy 0.82 on unseen countries
   (`figures/22_decision_tree_rules.png`).
4. With all wellbeing measures in one model, the *Oil* cluster stands out by low HDI and the
   *Gas* cluster by high child mortality, compared with the best-off cluster
   (`figures/23_lasso_odds_ratios.png`).

All figures are saved to `figures/` as PNG and SVG.

## Data

Snapshots of the raw files are in `data/raw/` so results are reproducible.

- **Our World in Data — Energy dataset**, [owid/energy-data](https://github.com/owid/energy-data)
  (Energy Institute Statistical Review, Ember, EIA).
- **Gapminder** — [Systema Globalis](https://github.com/open-numbers/ddf--gapminder--systema_globalis)
  (HDI from UNDP, internet users from ITU) and
  [Fasttrack](https://github.com/open-numbers/ddf--gapminder--fasttrack)
  (life expectancy, child mortality, GDP per person PPP).
- **Natural Earth** 1:110m country shapes, [nvkelso/natural-earth-vector](https://github.com/nvkelso/natural-earth-vector), for the map.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab   # open the notebooks in order: 01, 02, …
```
