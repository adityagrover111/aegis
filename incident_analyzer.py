from incident_loader import load_incidents



def summarize_incidents(incidents:list[dict])->dict:
    total_incidents = len(incidents)
    critical_incidents = 0
    by_service = {}
    by_severity= {}

    for incident in incidents:
        service = incident["service"]
        by_service[service] = by_service.get(service, 0) + 1
        severity=incident["severity"]
        by_severity[severity]=by_severity.get(severity,0)+1
    critical_incidents=by_severity.get("critical",0)

    return {
        "total_incidents": total_incidents,
        "critical_incidents": critical_incidents,
        "by_service": by_service,
        "by_severity":by_severity
    }

if __name__ == "__main__":
    incidents = load_incidents("data/incidents.json")
    summary = summarize_incidents(incidents)
    print(summary)