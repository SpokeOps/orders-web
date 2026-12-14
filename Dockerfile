FROM mcr.microsoft.com/azurelinux/base/python:3.12
WORKDIR /app
COPY server.py VERSION ./
EXPOSE 80
CMD ["python3", "-u", "server.py"]
