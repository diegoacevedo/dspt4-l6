# FitInsurance – Accident Risk API

API REST que predice el riesgo de accidente de un cliente (`true`/`false`) según edad, tipo de vehículo y experiencia al volante. Contenerizada con Docker y pensada para desplegarse en AWS Lambda (vía imagen en ECR) detrás de API Gateway.

## Estructura

- `main.py` – API FastAPI con el endpoint `POST /riesgo`.
- `accident_risk_model.pkl` – modelo de clasificación binaria ya entrenado.
- `requirements.txt` – dependencias (FastAPI, scikit-learn, pandas, mangum, etc.).
- `Dockerfile` – imagen base `public.ecr.aws/lambda/python:3.10` con el modelo y el handler Lambda.

## Endpoint

**POST** `/riesgo`

Body:
```json
{
  "age": 35,
  "vehicle_type": "sedan",
  "driving_experience": "5-10 years"
}
```

Respuesta:
```json
{ "accident_risk": true }
```

## Build y despliegue (resumen)

1. Subir `accident_risk_model.pkl` a un bucket S3.
2. `docker build` con el Dockerfile incluido.
3. Crear repositorio en ECR y hacer `docker push` de la imagen.
4. Crear función Lambda a partir de la imagen en ECR.
5. Exponer `/riesgo` con API Gateway.
6. Probar con `test_insurance.json`.
7. Eliminar todos los recursos (S3, Lambda, ECR, API Gateway) al finalizar.

## Local

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
