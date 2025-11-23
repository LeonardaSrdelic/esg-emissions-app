import subprocess
from datetime import date
from pathlib import Path
from typing import Dict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from jinja2 import Environment, FileSystemLoader
from sqlalchemy.orm import Session

from .aggregates import get_aggregates_for_company_year
from ..db.session import SessionLocal

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_DIR = BASE_DIR / "templates"
OUTPUT_DIR = BASE_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def make_total_emissions_plot(by_scope: Dict[int, float], output_path: Path) -> None:
    scopes = ["Scope 1", "Scope 2", "Scope 3"]
    values = [
        by_scope.get(1, 0.0),
        by_scope.get(2, 0.0),
        by_scope.get(3, 0.0),
    ]

    plt.figure()
    plt.bar(scopes, values, color="#2563eb")
    plt.ylabel("t CO2e")
    plt.title("Emisije po scopeu")
    plt.tight_layout()
    plt.savefig(output_path, format="pdf")
    plt.close()


def make_category_plot(by_category: Dict[str, float], output_path: Path) -> None:
    labels = list(by_category.keys())
    values = list(by_category.values())

    plt.figure()
    plt.bar(labels, values, color="#16a34a")
    plt.ylabel("t CO2e")
    plt.title("Emisije po kategorijama")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(output_path, format="pdf")
    plt.close()


def render_latex(db: Session, company_id: int, year: int) -> Path:
    by_scope, total, by_category = get_aggregates_for_company_year(db=db, company_id=company_id, year=year)

    fig_total_name = f"fig_total_{company_id}_{year}.pdf"
    fig_cat_name = f"fig_category_{company_id}_{year}.pdf"
    fig_total_path = OUTPUT_DIR / fig_total_name
    fig_cat_path = OUTPUT_DIR / fig_cat_name

    make_total_emissions_plot(by_scope, fig_total_path)
    make_category_plot(by_category, fig_cat_path)

    context = {
        "company_name": f"Poduzeće {company_id}",
        "year": year,
        "report_date": date.today().strftime("%d.%m.%Y."),
        "sector_name": "Primjer sektora",
        "country_name": "Hrvatska",
        "total_emissions": f"{total:.2f}",
        "scope1": f"{by_scope.get(1, 0.0):.2f}",
        "scope2": f"{by_scope.get(2, 0.0):.2f}",
        "scope3": f"{by_scope.get(3, 0.0):.2f}",
        "fig_total_filename": fig_total_name,
        "fig_category_filename": fig_cat_name,
    }

    env = Environment(
        loader=FileSystemLoader(TEMPLATE_DIR),
        autoescape=False,
        variable_start_string="<<",
        variable_end_string=">>",
    )

    template = env.get_template("esg_report_template.tex.j2")
    rendered_tex = template.render(**context)

    tex_path = OUTPUT_DIR / f"esg_report_{company_id}_{year}.tex"
    tex_path.write_text(rendered_tex, encoding="utf8")
    return tex_path


def compile_pdf(tex_path: Path) -> Path:
    """
    Poziva pdflatex u direktoriju OUTPUT_DIR.
    """
    tex_file = tex_path.name
    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", tex_file],
            cwd=OUTPUT_DIR,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    return tex_path.with_suffix(".pdf")


def generate_esg_report(db: Session, company_id: int, year: int) -> Path:
    tex_path = render_latex(db, company_id, year)
    pdf_path = compile_pdf(tex_path)
    return pdf_path


if __name__ == "__main__":
    db = SessionLocal()
    try:
        path = generate_esg_report(db=db, company_id=1, year=2024)
        print("Generiran izvještaj:", path)
    finally:
        db.close()
