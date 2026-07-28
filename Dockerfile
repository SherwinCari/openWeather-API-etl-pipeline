FROM apache/airflow:slim-3.3.0-python3.12

USER airflow

COPY --chown=airflow:root requirements.txt /requirements.txt
RUN pip install --no-cache-dir --user -r /requirements.txt
