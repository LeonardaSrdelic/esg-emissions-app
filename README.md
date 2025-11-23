# ESG automatizirani izvještaji - napredniji kostur

Ovo je napredniji kostur projekta s razdvojenim backend i frontend dijelom.

Struktura (skraćeno):

- backend/app
  - api/v1
    - companies.py      rute za poduzeća
    - emissions.py      rute za izračun emisija
  - core/config.py      konfiguracija (čita .env)
  - db/session.py       SQLAlchemy engine, SessionLocal, Base
  - models/             SQLAlchemy modeli (Company, ReportingPeriod, Activity, EmissionFactor)
  - schemas/            Pydantic sheme za ulaz/izlaz
  - services/emissions  logika izračuna emisija
- frontend              za budući React dio
- .env.example          primjer konfiguracije
- .gitignore            za Python, Node i editore

Preporuka je da ovaj direktorij koristiš kao Git repozitorij i eventualno ga digneš na GitHub.
