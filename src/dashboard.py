"""Tableau de bord d'indicateurs sociaux synthétiques, rapport HTML."""

from __future__ import annotations

import random
from pathlib import Path

TERRITORIES = [f"Territoire {i:02d}" for i in range(1, 13)]


def generate(seed: int = 11) -> dict[str, list[dict[str, float]]]:
    rng = random.Random(seed)
    data: dict[str, list[dict[str, float]]] = {}
    for name in TERRITORIES:
        demandes = rng.uniform(400, 1600)
        delai = rng.uniform(8, 35)
        couverture = rng.uniform(55, 92)
        satisfaction = rng.uniform(58, 90)
        drift = rng.uniform(-0.03, 0.05)
        months = []
        for _ in range(12):
            demandes *= 1 + drift + rng.gauss(0, 0.02)
            delai = max(4.0, delai * (1 + drift / 2 + rng.gauss(0, 0.03)))
            couverture = min(99.0, max(35.0, couverture - drift * 30 + rng.gauss(0, 0.8)))
            satisfaction = min(99.0, max(30.0, satisfaction - drift * 25 + rng.gauss(0, 1.0)))
            months.append(
                {
                    "demandes": demandes,
                    "delai_jours": delai,
                    "couverture": couverture,
                    "satisfaction": satisfaction,
                }
            )
        data[name] = months
    return data


def vigilance(months: list[dict[str, float]]) -> float:
    """Indice 0-100 : plus il est élevé, plus il faut surveiller le territoire."""
    last = months[-1]
    growth = (months[-1]["demandes"] / months[-4]["demandes"] - 1) * 100
    score = (
        max(0.0, growth) * 1.4
        + max(0.0, last["delai_jours"] - 15) * 1.2
        + max(0.0, 80 - last["couverture"]) * 0.9
        + max(0.0, 75 - last["satisfaction"]) * 0.8
    )
    return round(min(100.0, score), 1)


def alert(score: float) -> str:
    if score >= 45:
        return "🔴 Action prioritaire"
    if score >= 22:
        return "🟠 À surveiller"
    return "🟢 Situation stable"


def build_report(data: dict[str, list[dict[str, float]]]) -> str:
    rows = []
    ranked = sorted(data.items(), key=lambda item: vigilance(item[1]), reverse=True)
    for name, months in ranked:
        last = months[-1]
        score = vigilance(months)
        growth = (months[-1]["demandes"] / months[-4]["demandes"] - 1) * 100
        rows.append(
            "<tr>"
            f"<td>{name}</td><td>{last['demandes']:.0f}</td>"
            f"<td>{growth:+.1f} %</td><td>{last['delai_jours']:.1f} j</td>"
            f"<td>{last['couverture']:.1f} %</td><td>{last['satisfaction']:.1f} %</td>"
            f"<td><strong>{score}</strong></td><td>{alert(score)}</td></tr>"
        )
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>Indicateurs sociaux</title>
<style>body{{font-family:Arial,sans-serif;margin:40px;color:#1f2937}}
table{{border-collapse:collapse;width:100%}}th,td{{border:1px solid #d1d5db;padding:10px;text-align:left}}
th{{background:#14532d;color:white}}tr:nth-child(even){{background:#f3f4f6}}</style></head>
<body><h1>Tableau de bord des indicateurs sociaux</h1>
<p>Données synthétiques de démonstration, classées par indice de vigilance.</p>
<table><tr><th>Territoire</th><th>Demandes</th><th>Évolution 3 mois</th>
<th>Délai moyen</th><th>Couverture</th><th>Satisfaction</th><th>Vigilance</th><th>Alerte</th></tr>
{''.join(rows)}</table></body></html>"""


def main() -> None:
    report = build_report(generate())
    output = Path(__file__).parents[1] / "rapport.html"
    output.write_text(report, encoding="utf-8")
    print(f"Rapport généré : {output}")


if __name__ == "__main__":
    main()
