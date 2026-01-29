# CV Automation & Job Application System

A production-ready system for automated job applications, designed to run on a VPS (like Contabo). It leverages Moltbot for orchestration, Gemini 1.5 for AI logic, and `browser-use` for web automation.

## Features
- **CV Tailoring**: Uses Gemini 1.5 Pro to refine your Master CV for specific Job Descriptions, with a heavy emphasis on logistics data experience (Snowflake/SQL).
- **Automated Applications**: Navigates LinkedIn and Shopee career portals using `browser-use` and Gemini 1.5 Flash.
- **WhatsApp Approval**: "Human-in-the-loop" approval via WhatsApp before any application is submitted.
- **Secure Access**: Nginx reverse proxy for the Moltbot dashboard.

## Architecture
- **Moltbot Gateway**: Central orchestration agent running in Docker.
- **Python Worker**: Handles CV tailoring (PDF processing) and browser automation.
- **Nginx**: Exposes the dashboard and handles SSL.

## Setup Instructions

### 1. Prerequisites
- Docker & Docker Compose installed on your VPS.
- A Google API Key (for Gemini 1.5).

### 2. Configuration
- Place your `Master_CV.pdf` in the `data/` directory.
- Rename `.env.example` to `.env` and add your `GOOGLE_API_KEY`.
- Configure Nginx SSL certificates in `nginx/certs/` for production.

### 3. Deployment
```bash
docker-compose up -d --build
```

### 4. Link WhatsApp
- Access the Moltbot dashboard (via your VPS IP or domain).
- Scan the QR code to link your WhatsApp account for notifications and approvals.

## Project Structure
- `src/cv_tailor`: AI logic for CV parsing and tailoring.
- `src/automation`: `browser-use` scripts for LinkedIn/Shopee.
- `moltbot_config`: Configuration for the gateway and skills.
- `nginx/`: Reverse proxy configuration.
- `data/`: Storage for master and tailored CVs.
