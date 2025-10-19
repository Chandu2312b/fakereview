FROM python:3.10-slim

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Copy your app files
COPY . .

# Install Python packages
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Download nltk data manually
RUN python -c "import nltk; nltk.download('all')"

# Set environment variable to tell nltk where to look
ENV NLTK_DATA=/usr/local/nltk_data

# Expose the port Flask runs on
EXPOSE 5000

# Run your app
CMD ["python", "app.py"]
