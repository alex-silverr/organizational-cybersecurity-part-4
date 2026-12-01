FROM python:3.13
WORKDIR /usr/local/app

COPY requirements.txt ./
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "test.py", "--server.port=8501", "--server.address=0.0.0.0"]

# COPY .env ./

# CMD ["python", "src/app.py"]
# CMD ["python", "-m", "src.app"]