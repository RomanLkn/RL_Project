FROM node:24-slim

RUN apt update && apt install -y python3 \
python3-venv \
g++ \
libgl1 \
libglu1-mesa

RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt \
