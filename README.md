# ASP Ticketing — Flask + Cloudflare Tunnel

A minimal Flask web application served by Waitress and exposed publicly via a Cloudflare Tunnel at **https://app.ticket-asp.my.id**.

> **cloudflared** is bundled locally at `cloudflared\cloudflared.exe` — no system-wide install required.
> Use `.\cloudflared\cloudflared.exe` instead of `cloudflared` in all commands below.

---

## Project Structure

```
.
├── app.py                    # Flask routes (/ and /health)
├── server.py                 # Waitress production entry-point (port 5000)
├── requirements.txt          # Python dependencies
├── .venv/                    # Virtual environment (not committed)
├── templates/
│   └── index.html            # Home page template
├── static/
│   └── style.css             # Stylesheet
└── cloudflared/
    ├── cloudflared.exe       # cloudflared binary (not committed)
    └── config.yml            # Cloudflare Tunnel configuration
```

---

## 1 · Create & activate the virtual environment

```powershell
python -m venv .venv
.venv\Scripts\activate
```

> To deactivate later: `deactivate`

---

## 2 · Install dependencies

```powershell
pip install -r requirements.txt
```

---

## 3 · Run the app

**Development (Flask dev server):**
```powershell
flask run
```

**Production (Waitress — recommended):**
```powershell
python server.py
```

The app listens on `http://localhost:5000`.

---

## 4 · Set up the Cloudflare Tunnel

### 4a · Authenticate (first time only)
```powershell
.\cloudflared\cloudflared.exe tunnel login
```

### 4b · Create the tunnel
```powershell
.\cloudflared\cloudflared.exe tunnel create asp-ticketing
```

Copy the **Tunnel ID** and the credentials file path that are printed, then update [`cloudflared/config.yml`](cloudflared/config.yml):

```yaml
tunnel: <YOUR_TUNNEL_ID>
credentials-file: C:\Users\mifta\.cloudflared\<YOUR_TUNNEL_ID>.json
```

### 4c · Add a DNS CNAME record
```powershell
.\cloudflared\cloudflared.exe tunnel route dns asp-ticketing app.ticket-asp.my.id
```

### 4d · Start the tunnel
```powershell
.\cloudflared\cloudflared.exe tunnel --config cloudflared/config.yml run
```

---

## 5 · Run everything together (two terminals)

**Terminal 1 — Flask app:**
```powershell
.venv\Scripts\activate
python server.py
```

**Terminal 2 — Cloudflare Tunnel:**
```powershell
.\cloudflared\cloudflared.exe tunnel --config cloudflared/config.yml run
```

The app will be publicly accessible at **https://app.ticket-asp.my.id**.

---

## Endpoints

| Route | Description |
|-------|-------------|
| `GET /` | Home page with server status and current time |
| `GET /health` | JSON health-check response |

---

## Notes

- `.venv/`, `cloudflared.exe`, and Cloudflare credentials (`*.json`) are excluded from version control via `.gitignore`.
- Waitress is configured with **8 threads** — adjust `threads` in [`server.py`](server.py) as needed.
- The `http_status:404` catch-all rule in [`cloudflared/config.yml`](cloudflared/config.yml) returns 404 for any unmatched hostname.
- To re-download `cloudflared.exe`: `Invoke-WebRequest -Uri "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe" -OutFile "cloudflared\cloudflared.exe"`
