# Docker Setup - Python Visualizer

Run the Python Visualizer using Docker with a single command.

## Quick Start

### 1. Start the Application

```bash
docker-compose up --build
```

This will:
- Build backend image (Python 3.13 + Flask)
- Build frontend image (Node 20 + React + Vite)
- Start both services
- Backend runs on `http://localhost:53576`
- Frontend runs on `http://localhost:5176`

### 2. Access the Application

Open your browser to: **`http://localhost:5176`**

### 3. Stop the Application

```bash
# Stop containers (Ctrl+C in terminal running docker-compose)
# Or in a new terminal:
docker-compose down
```

---

## Docker Commands

### Build and Start (Detached Mode)
```bash
docker-compose up -d --build
```

### View Logs
```bash
# All services
docker-compose logs -f

# Backend only
docker-compose logs -f backend

# Frontend only
docker-compose logs -f frontend
```

### Stop Containers
```bash
docker-compose down
```

### Restart Services
```bash
docker-compose restart
```

### Rebuild Without Cache
```bash
docker-compose build --no-cache
docker-compose up
```

---

## Docker Architecture

### Services

#### Backend Service
- **Image**: Python 3.13-slim
- **Port**: 53576
- **Framework**: Flask
- **Hot Reload**: Volume mounted to `/app/app`

#### Frontend Service
- **Image**: Node 20-slim
- **Port**: 5176
- **Framework**: React + Vite
- **Hot Reload**: Volume mounted to `/app/src` and `/app/public`

### Network
Both services communicate via `python-visualizer-network` bridge network.

---

## Development Workflow

### Code Changes
With Docker running:
- **Backend changes**: Edit files in `backend/app/` → Flask auto-reloads
- **Frontend changes**: Edit files in `frontend/src/` → Vite HMR updates browser

### Viewing Logs in Real-Time
```bash
docker-compose logs -f
```

### Accessing Container Shell

```bash
# Backend shell
docker exec -it python-visualizer-backend /bin/bash

# Frontend shell
docker exec -it python-visualizer-frontend /bin/sh
```

---

## Port Configuration

| Service  | Container Port | Host Port |
|----------|----------------|-----------|
| Backend  | 53576          | 53576     |
| Frontend | 5176           | 5176      |

### Changing Ports

Edit `docker-compose.yml`:

```yaml
services:
  backend:
    ports:
      - "YOUR_PORT:53576"  # Change YOUR_PORT

  frontend:
    ports:
      - "YOUR_PORT:5176"   # Change YOUR_PORT
```

---

## Troubleshooting

### Port Already in Use
```bash
# Check what's using the port
# Windows:
netstat -ano | findstr :5176
netstat -ano | findstr :53576

# macOS/Linux:
lsof -i :5176
lsof -i :53576

# Kill the process or change ports in docker-compose.yml
```

### Containers Won't Start
```bash
# Check container status
docker-compose ps

# View error logs
docker-compose logs

# Rebuild from scratch
docker-compose down
docker-compose build --no-cache
docker-compose up
```

### Frontend Can't Connect to Backend
- Ensure both containers are on same network
- Check `frontend/src/utils/pyExecutor.js` uses correct API URL
- Verify CORS settings in `backend/app/main.py`

### File Changes Not Reflecting
- Ensure volumes are mounted correctly in `docker-compose.yml`
- Restart containers: `docker-compose restart`

---

## Production Build

### Build for Production

```bash
# Frontend production build
cd frontend
npm run build

# Serve with nginx or host static files
```

### Production Docker Setup

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "53576:53576"
    environment:
      - FLASK_ENV=production
    restart: always

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile.prod
    ports:
      - "80:80"
    depends_on:
      - backend
    restart: always
```

---

## Cleanup

### Remove All Containers and Images
```bash
# Stop and remove containers
docker-compose down

# Remove images
docker rmi python-visualizer_backend python-visualizer_frontend

# Remove all unused images/volumes (careful!)
docker system prune -a --volumes
```

---

## Benefits of Docker

✅ **Consistent Environment**: Same setup on any machine
✅ **Easy Setup**: No manual Python/Node installation
✅ **Isolated**: Won't conflict with other projects
✅ **Single Command**: Start everything with `docker-compose up`
✅ **Hot Reload**: Code changes auto-update in containers
