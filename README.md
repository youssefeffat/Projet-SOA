# Viveris Carbone - Backend Architecture

A modern, robust backend system built using a domain-driven **Microservices Architecture**. 

## 📋 Table of Contents

- [Architecture Overview](#architecture-overview)
- [Microservices Structure](#microservices-structure)
- [Technology Stack](#technology-stack)
- [Development Guide](#development-guide)
- [Docker Deployment](#docker-deployment)
- [Environment Configuration](#environment-configuration)
- [Branching Strategy](#branching-strategy)

---

## 🏗️ Architecture Overview

The backend is built around a microservices architecture, breaking down the application into distinct, autonomous domains. This ensures better scalability, maintainability, and separation of concerns.

An **API Gateway** (Nginx) acts as the single entry point for all frontend client requests, routing traffic securely to the appropriate downstream microservice.

---

## 🧩 Microservices Structure

The backend is composed of the following services, located in the `backend/` directory:

- **`api-gateway`**: Nginx-based API Gateway. Handles reverse proxying and routing of incoming requests to the appropriate microservices based on URL paths.
- **`auth-service`**: Handles user authentication, registration, token generation, and stateless session management using JWTs.
- **`user-service`**: Manages user profiles, information, and core user-related data.
- **`community-service`**: Handles social interactions, friend lists, and friend requests.
- **`emissions-service`**: Tracks carbon footprints, handles calculations, and stores emission logs.
- **`gamification-service`**: Manages the gamified aspects of the application, including challenges, badges, leaderboards, and quizzes.

---

## 💻 Technology Stack

- **Core Framework**: Python 3.11+, FastAPI (Fast, modern, async)
- **Database Layer**: Supabase (PostgreSQL)
- **Data Validation**: Pydantic
- **API Gateway**: Nginx
- **Containerization**: Docker & Docker Compose
- **Testing**: Pytest

---

## 🛠️ Development Guide

### Clean Layered Architecture
Each microservice is structured internally using a clean, layered approach to keep business logic decoupled from data access and routing. For more details on the coding standards and AI development workflow, please refer to the [ARCHITECTURE.md](./backend/ARCHITECTURE.md).

Typical structure for a service:
- **`Schemas/`**: Pydantic models for request/response validation.
- **`Routes/`**: Thin FastAPI endpoint definitions.
- **`Controllers/`**: Business logic and error handling.
- **`Repositories/`**: Database interactions with Supabase.

### Local Development Setup

To run a specific service locally for development:

```bash
cd backend/<service-name>

# Create and activate virtual environment
python -m venv venv
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn main:app --reload --port <service-port>
```

---

## 🐳 Docker Deployment

The entire microservices ecosystem is orchestrated using Docker Compose.

### Local Environment Deployment

To build and start all services (including the API Gateway) locally:

```bash
# Build and start all services
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build
```

The unified API will be available via the API Gateway.
For individual services, the **API Documentation (Swagger UI)** is accessible locally at `http://localhost:<port>/docs` (replace `<port>` with the specific service's port).

### Stop the Application

```bash
docker-compose down
```

### Production Deployment

1. **Environment Variables**: Setup the root `.env` securely on the server based on `.env.example`.
2. **Push to DockerHub**: Build and push images to your registry.
3. **Run Production Compose**:
   Use the `docker-compose.prod.yml` which is optimized for production workloads:
   
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

---

## 🔐 Environment Configuration

Configuration is managed via environment variables.

### Root Configuration (`.env`)
Copy the `.env.example` at the root to `.env` to configure the Gateway and Global settings:

```env
PORT=8000
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
ENVIRONMENT=development
```

### Service-level Configuration
Each microservice requires its own `.env` file (e.g., inside `backend/auth-service/.env`). Ensure you copy and populate the `.env.example` inside each service to configure specific Database URLs and API keys (like Supabase credentials).

