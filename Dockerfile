# Use a lightweight version of Python
FROM python:3.11-slim

# Set the active folder inside the container
WORKDIR /app

# Copy your requirements file from your Mac into the container
COPY requirements.txt .

# Tell Docker to read the file and install everything listed in it
RUN pip install --no-cache-dir -r requirements.txt

# Keep the container awake in the background
CMD ["tail", "-f", "/dev/null"]