# cf-dns-manager

A minimal web UI for managing Cloudflare DNS records. Built with FastAPI + vanilla JS.

![screenshot](https://img.shields.io/badge/stack-FastAPI%20%2B%20Cloudflare%20API-f6821f?style=flat-square)

## Features

- View all DNS zones and records
- Create, edit, delete records (A, AAAA, CNAME, MX, TXT, ...)
- Toggle Cloudflare proxy per record
- Filter/search records
- API token stored in localStorage (never sent to the server backend, only to Cloudflare directly... wait, it is sent to the backend - see Security note below)

## Requirements

- Docker + Docker Compose, **or**
- Python 3.11+

## Quickstart

### Docker

```bash
git clone https://github.com/YOUR_USER/cf-dns-manager.git
cd cf-dns-manager
docker compose up -d
```

### Without Docker

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

Open [http://localhost:8000](http://localhost:8000), enter your Cloudflare API Token and hit **Connect**.

## Cloudflare API Token

Create a token at [dash.cloudflare.com](https://dash.cloudflare.com/profile/api-tokens):

- Template: **Edit zone DNS**
- Zone Resources: restrict to specific zone(s) as needed

## Security Note

The API token is sent from your browser to the FastAPI backend via the `X-CF-Token` header, which then forwards requests to the Cloudflare API. **Only run this on a trusted network or behind authentication** (e.g. Cloudflare Access, Authelia, or VPN-only exposure). Do not expose port 8000 publicly.

## Project Structure

```
cf-dns-manager/
├── main.py            # FastAPI backend
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── static/
    └── index.html     # Frontend (single file, no build step)
```

## License

MIT
