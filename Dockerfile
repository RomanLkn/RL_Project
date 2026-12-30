FROM node:24-slim

RUN apt update && apt-get install -y python3 \
python3-venv \
g++
s
RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt \
