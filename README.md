# Energy Management Service — Python + MCP

A Python-based Energy Management Service that exposes electricity consumption and billing operations as tools through **Graftcode Gateway** and the Model Context Protocol (MCP).

The project demonstrates how ordinary Python classes can be exposed as backend services and made accessible to AI agents through MCP.

## Features

The `EnergyManager` class provides four core operations:

| Method | Description |
|---|---|
| `calculate_bill()` | Calculates an electricity bill using units consumed, rate per unit and fixed charges. |
| `estimate_monthly_bill()` | Estimates the total monthly bill based on current consumption. |
| `compare_consumption()` | Calculates the percentage change between previous and current consumption. |
| `get_energy_saving_tip()` | Provides energy-saving suggestions based on daily consumption. |

## Technology Stack

- Python 3.13
- Graftcode Gateway
- Model Context Protocol (MCP)
- Docker
- Git and GitHub

## Architecture

```text
        AI Agent / MCP Client
                 |
                 v
          MCP Protocol
                 |
                 v
         Graftcode Gateway
                 |
                 v
          EnergyManager
                 |
       +---------+----------+
       |         |          |
   Calculate  Estimate   Compare
     Bill      Bill    Consumption
                 |
                 v
        Energy Saving Tips
```

## Project Structure

```text
py-energy-service/
│
├── energy_service/
│   ├── __init__.py
│   ├── energy_manager.py
│   └── pyproject.toml
│
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd py-energy-service
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Configure Graftcode

Create a `.env` file in the project root:

```env
GC_PROJECT_KEY=YOUR_PROJECT_KEY
```

Keep this file private. Never commit your Project Key to GitHub.

### 4. Build the Docker image

```bash
docker build -t energy-service:test .
```

### 5. Run the Gateway

```bash
docker run -d -p 80:80 -p 81:81 --env-file .env --name energy-service energy-service:test
```

### 6. Verify the running container

```bash
docker ps
```

### 7. Access Graftcode Vision

Open:

```text
http://localhost:81/GV
```

The Gateway discovers the exposed methods of the Python module.

## MCP Endpoint

The local MCP endpoint is:

```text
http://localhost:80/mcp
```

This endpoint can be used by compatible MCP clients that can access the local Gateway.

## Example Operations

**Calculate an electricity bill**

```python
EnergyManager.calculate_bill(
    units_consumed=250,
    rate_per_unit=7,
    fixed_charge=100
)
```

Expected result:

```text
1850.0
```

**Compare electricity consumption**

```python
EnergyManager.compare_consumption(
    previous_units=200,
    current_units=250
)
```

Expected result:

```text
25.0
```

## Security

- Project credentials are stored in `.env`.
- `.env` is excluded using `.gitignore` and `.dockerignore`.
- Virtual environments and IDE configuration files are excluded from version control.
- Never expose private project credentials in public repositories.

## Future Scope

- Connect an AI agent to the MCP server.
- Enable natural-language electricity billing queries.
- Add more energy analytics operations.
- Integrate real-time electricity consumption data.
- Provide personalized energy optimization recommendations.

## Learning Outcomes

- Understanding Python service architecture.
- Exposing Python methods through Graftcode Gateway.
- Understanding MCP and AI tool discovery.
- Containerizing Python applications using Docker.
- Managing project credentials securely.
- Preparing Python services for AI-agent integration.

---

**Developed as part of the AI Agents & MCP project.**