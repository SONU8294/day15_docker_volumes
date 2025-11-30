# Day 15 - Docker Volumes

## Project Overview
This project demonstrates the use of **Docker Volumes** for persistent data storage in a containerized environment. We are using a **Flask** application connected to **Redis**. The Redis database stores data persistently using Docker volumes so that data is retained even if containers are stopped or removed.

---

## Technologies Used
- **Docker**
- **Docker Compose**
- **Python 3.10**
- **Flask**
- **Redis**

---

## Project Structure

ay15_docker_volumes/
│
├── app/
│ ├── app.py
│ ├── Dockerfile
│ ├── requirements.txt
│
├── docker-compose.yml
└── README.md


---

## Steps to Run the Project

1. **Navigate to the project directory**
```bash
cd day15_docker_volumes


2. **Start the Docker containers**

docker-compose up --build

3. **Access the Flask App**

Open your browser and go to: http://localhost:5000

4. **Stop the containers**
docker-compose down

Key Concepts

Docker Volumes: Used to persist data outside the container filesystem.

docker-compose.yml: Defines services, networks, and volumes for multi-container apps.

Flask App: Demonstrates interaction with Redis.

Redis: In-memory data store with persistent storage using Docker volumes.

##Notes

Redis data is stored in the Docker volume day15_docker_volumes_redis_data.

Even if the containers are removed, the data in the volume remains intact.

This setup is ideal for development and testing with persistent databases.


