import sqlite3
import statistics
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter


ROOT = Path(__file__).resolve().parent
DATABASE = ROOT / "clients.db"
OUTPUT = ROOT / "comparacion_dongguan.png"
FONT = Path(r"C:\Windows\Fonts\msyh.ttc")

PERIODS = (
    ("spent_last_3_years", "过去3年 / Last 3 years"),
    ("spent_last_12_months", "过去12个月 / Last 12 months"),
    ("spent_last_90_days", "过去90天 / Last 90 days"),
)


def load_data():
    with sqlite3.connect(DATABASE.as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        company_rows = db.execute(
            """SELECT supplier_id, name, city, spent_last_3_years,
                      spent_last_12_months, spent_last_90_days
               FROM suppliers_china WHERE id = ? AND supplier_id = ?""",
            (15373, "345300"),
        ).fetchall()
        if len(company_rows) != 1:
            raise ValueError("No se encontró exactamente una fila para id 15373 y supplier_id 345300.")

        rows = db.execute(
            """SELECT supplier_id, spent_last_3_years, spent_last_12_months,
                      spent_last_90_days
               FROM suppliers_china WHERE city LIKE ?""",
            ("%dongguan%",),
        ).fetchall()

    suppliers = {}
    for row in rows:
        supplier_id = row["supplier_id"]
        if not supplier_id:
            raise ValueError("Hay un proveedor de Dongguan sin supplier_id.")
        values = tuple(row[column] for column, _ in PERIODS)
        if supplier_id in suppliers and suppliers[supplier_id] != values:
            raise ValueError(f"El proveedor {supplier_id} tiene gastos duplicados inconsistentes.")
        suppliers[supplier_id] = values
    return company_rows[0], suppliers


def main():
    if not FONT.is_file():
        raise FileNotFoundError(f"No se encontró la fuente china: {FONT}")
    font_manager.fontManager.addfont(str(FONT))
    plt.rcParams["font.family"] = font_manager.FontProperties(fname=str(FONT)).get_name()
    plt.rcParams["axes.unicode_minus"] = False

    company, suppliers = load_data()
    print(f"Empresa: {company['name']} (id 15373, supplier_id 345300; {company['city']})")
    print(f"Proveedores distintos de Dongguan: {len(suppliers)}")

    fig, axes = plt.subplots(3, 1, figsize=(13, 13), constrained_layout=True)
    fig.get_layout_engine().set(rect=(0, 0.055, 1, 0.945))
    fig.suptitle("东莞供应商支出对比 / Dongguan supplier spending comparison", fontsize=17)

    for index, (column, title) in enumerate(PERIODS):
        values = [v[index] for v in suppliers.values() if v[index] is not None and v[index] > 0]
        target = company[column]
        if not values or target is None or target <= 0:
            raise ValueError(f"No hay datos positivos suficientes para {column}.")
        mean = statistics.mean(values)
        median = statistics.median(values)
        lower = sum(value < target for value in values)
        rank = 1 + sum(value > target for value in values)
        percentile = 100 * lower / len(values)
        print(
            f"{column}: empresa={target:,.2f}; n={len(values)}; media={mean:,.2f}; "
            f"mediana={median:,.2f}; puesto={rank}/{len(values) + 1}; "
            f"inferiores={percentile:.1f}%"
        )

        ax = axes[index]
        low = min(min(values), target)
        high = max(max(values), target)
        if low == high:
            low, high = low / 2, high * 2
        bins = np.geomspace(low * 0.9, high * 1.1, 21)
        ax.hist(values, bins=bins, color="#a6c8df", edgecolor="white", label="东莞供应商 / Dongguan suppliers")
        ax.axvline(mean, color="#e08214", linewidth=2, label=f"平均值 / Mean: {mean:,.2f}")
        ax.axvline(median, color="#259263", linewidth=2, label=f"中位数 / Median: {median:,.2f}")
        ax.axvline(target, color="#c42c39", linewidth=2.5, label=f"YUNGKU: {target:,.2f}")
        ax.set_xscale("log")
        ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}" if value >= 1 else f"{value:g}"))
        ax.set_title(
            f"{title}  |  n={len(values)}  |  排名 / Rank: {rank}/{len(values) + 1}"
            f"  |  低于 YUNGKU / Below YUNGKU: {percentile:.1f}%"
        )
        ax.set_xlabel("支出金额（对数刻度） / Spending (log scale)")
        ax.set_ylabel("供应商数量 / Suppliers")
        ax.grid(axis="y", alpha=0.25)
        ax.legend(loc="upper left", fontsize=9)

    fig.text(
        0.5,
        0.01,
        "仅包含当期支出大于零的东莞供应商；YUNGKU 位于深圳。货币未注明。"
        "\nDongguan suppliers with positive spending in each period; YUNGKU is in Shenzhen. Currency unspecified.",
        ha="center",
        fontsize=10,
    )
    fig.savefig(OUTPUT, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"Gráfico guardado en: {OUTPUT}")


if __name__ == "__main__":
    main()
