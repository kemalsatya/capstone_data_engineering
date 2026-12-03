FROM eclipse-temurin:21-jre AS jre
FROM apache/airflow:3.1.2
ARG HOP_VERSION=2.19.0
USER root
COPY --from=jre /opt/java/openjdk /opt/java/openjdk
ENV JAVA_HOME=/opt/java/openjdk
ENV PATH="/opt/java/openjdk/bin:${PATH}"
RUN apt-get update && apt-get install -y --no-install-recommends curl unzip \
    && rm -rf /var/lib/apt/lists/*
RUN curl -fL --retry 4 \
       "https://downloads.apache.org/hop/${HOP_VERSION}/apache-hop-client-${HOP_VERSION}.zip" \
       -o /tmp/hop.zip \
    && unzip -q /tmp/hop.zip -d /opt \
    && chmod -R a+rX /opt/hop \
    && rm -f /tmp/hop.zip
COPY docker/airflow/bootstrap.sh /usr/local/bin/bootstrap-airflow.sh
RUN chmod 755 /usr/local/bin/bootstrap-airflow.sh

# Dependency workspace/python/ingestion/* (SRC-01..SRC-12) dan run_ingestion.py.
# Harus dipasang sebagai user airflow: image dasar menolak pip sebagai root, dan
# paket masuk ke /home/airflow/.local yang memang ada di PATH.
# Constraint resmi Airflow menjaga versi tetap kompatibel dengan image dasar.
ARG AIRFLOW_VERSION=3.1.2
ARG PYTHON_VERSION=3.12
COPY docker/airflow/requirements-ingestion.txt /tmp/requirements-ingestion.txt
USER airflow
RUN pip install --no-cache-dir \
       --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt" \
       -r /tmp/requirements-ingestion.txt
