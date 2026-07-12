FROM public.ecr.aws/lambda/python:3.10

COPY model/accident_risk_model.pkl ./model/
COPY app/main.py .
COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["main.handler"]