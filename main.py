from fastapi import FastAPI
from incident_loader import load_incidents,save_incidents
from fastapi import HTTPException
from schemas import IncidentCreate,IncidentResponse

app=FastAPI()

@app.get("/health")
def say_health():
    return {"service": "aegis",
    "status": "healthy"}

@app.get("/incidents/{incident_id}",response_model=IncidentResponse)
def get_incident(incident_id:int):
    incidents=load_incidents("data/incidents.json")
    for incident in incidents:
        if incident["id"]==incident_id:
           return incident
    raise HTTPException(status_code=404,detail="incident not found")

@app.get("/incidents",response_model=list[IncidentResponse])
def get_incidents(service:str | None=None, severity:str |None=None):
    filtered=[]
    incidents=load_incidents("data/incidents.json")
    for incident in incidents:
        if service is not None and incident["service"] != service:
            continue
        if severity is not None and incident["severity"] != severity:
            continue
        filtered.append(incident)
    return filtered

@app.post("/incidents")
def create_incident(incident: IncidentCreate):
    incidents = load_incidents("data/incidents.json")
    max_id = 0

    for existing_incident in incidents:
        if existing_incident["id"] > max_id:
            max_id = existing_incident["id"]

    next_id = max_id + 1
    new_incident=incident.model_dump()
    new_incident["id"]=next_id
    incidents.append(new_incident)
    save_incidents("data/incidents.json",incidents)
    return new_incident



