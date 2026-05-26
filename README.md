
# Python Flask + Nginx Reverse Proxy

## Run on Azure VM

1. Install Docker
2. Extract project
3. Run:
   docker-compose up --build
4. Visit:
   http://<VM-IP>

Routes:
- / → Flask frontend
- /api → Flask backend
