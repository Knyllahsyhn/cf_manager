from fastapi import FastAPI, HTTPException, Header
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
import cloudflare
import os

app = FastAPI()

# --- Models ---

class RecordCreate(BaseModel):
    zone_id: str
    name: str
    type: str
    content: str
    proxied: bool = False
    ttl: int = 60
    priority: Optional[int] = None  # for MX

class RecordUpdate(BaseModel):
    zone_id: str
    name: str
    type: str
    content: str
    proxied: bool = False
    ttl: int = 60

# --- Helper ---

def get_client(token: str):
    return cloudflare.Cloudflare(api_token=token)

# --- Routes ---

@app.get("/api/zones")
def list_zones(x_cf_token: str = Header(...)):
    try:
        client = get_client(x_cf_token)
        zones = client.zones.list()
        return [{"id": z.id, "name": z.name, "status": z.status} for z in zones]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/zones/{zone_id}/records")
def list_records(zone_id: str, x_cf_token: str = Header(...)):
    try:
        client = get_client(x_cf_token)
        records = client.dns.records.list(zone_id=zone_id)
        return [
            {
                "id": r.id,
                "name": r.name,
                "type": r.type,
                "content": r.content,
                "proxied": r.proxied,
                "ttl": r.ttl,
            }
            for r in records
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/zones/{zone_id}/records")
def create_record(zone_id: str, record: RecordCreate, x_cf_token: str = Header(...)):
    try:
        client = get_client(x_cf_token)
        params = dict(
            zone_id=zone_id,
            type=record.type,
            name=record.name,
            content=record.content,
            proxied=record.proxied,
            ttl=record.ttl,
        )
        r = client.dns.records.create(**params)
        return {"id": r.id, "name": r.name, "type": r.type, "content": r.content}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/api/zones/{zone_id}/records/{record_id}")
def update_record(zone_id: str, record_id: str, record: RecordUpdate, x_cf_token: str = Header(...)):
    try:
        client = get_client(x_cf_token)
        r = client.dns.records.update(
            record_id,
            zone_id=zone_id,
            type=record.type,
            name=record.name,
            content=record.content,
            proxied=record.proxied,
            ttl=record.ttl,
        )
        return {"id": r.id, "name": r.name, "type": r.type, "content": r.content}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/api/zones/{zone_id}/records/{record_id}")
def delete_record(zone_id: str, record_id: str, x_cf_token: str = Header(...)):
    try:
        client = get_client(x_cf_token)
        client.dns.records.delete(record_id, zone_id=zone_id)
        return {"ok": True}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

#Frontend
app.mount("/", StaticFiles(directory="static", html=True), name="static")
