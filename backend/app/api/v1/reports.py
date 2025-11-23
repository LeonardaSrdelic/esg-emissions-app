from fastapi import APIRouter, Response, HTTPException, Depends
from sqlalchemy.orm import Session

from ...services.generate_esg_report import generate_esg_report
from ...db.session import get_db

router = APIRouter()


@router.get("/reports/{company_id}/{year}")
def get_esg_report(company_id: int, year: int, db: Session = Depends(get_db)):
    try:
        pdf_path = generate_esg_report(db=db, company_id=company_id, year=year)
    except FileNotFoundError as e:
        raise HTTPException(status_code=500, detail=f"Nedostaje predložak: {e}") from e
    except Exception as e:
        # pdflatex ili grafovi mogu baciti iznimku ako nisu instalirani dependencyji
        raise HTTPException(status_code=500, detail=str(e)) from e

    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{pdf_path.name}"'},
    )
