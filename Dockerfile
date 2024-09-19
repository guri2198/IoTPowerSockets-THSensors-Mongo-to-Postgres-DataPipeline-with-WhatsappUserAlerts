# USE EXISTING BASE IMAGE

FROM python:3.9-slim 

# Set environment variable to avoid Python buffering its output
ENV PYTHONUNBUFFERED 1

# Set the working directory in the container
WORKDIR /pipeline

# Install system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy the current directory contents into the container at /app
COPY . /pipeline

# Install Python dependencies
RUN pip install --no-cache-dir \
    pymongo \
    psycopg2 \
    pandas

# Command to run your script
CMD ["python", "test.py"]
