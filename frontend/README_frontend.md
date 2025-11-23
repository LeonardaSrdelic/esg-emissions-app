# Frontend (React - za kasnije)

Ovdje će biti React (ili Vue) aplikacija koja komunicira s FastAPI backendom.

Kad budeš spremna za frontend dio, preporuka je:

1. U root projekta (gdje je ova mapa `frontend`) pokreni:

   npm create vite@latest frontend -- --template react-ts

2. Zatim:

   cd frontend
   npm install
   npm run dev

U kodu ćeš moći pozivati backend, npr. na:

- http://127.0.0.1:8000/api/v1/companies
- http://127.0.0.1:8000/api/v1/emissions/calculate
- http://127.0.0.1:8000/api/v1/emissions/calculate-batch
