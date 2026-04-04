FROM python:3.12-slim 
WORKDIR /app 
COPY requirements.txt .
COPY . . 
EXPOSE 5001
RUN pip install -r requirements.txt
CMD ["python", "run.py"]