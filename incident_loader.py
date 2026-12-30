import json
import logging 

logging.basicConfig(level=logging.INFO)

def load_incidents(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            incidents = json.load(file)
            validate_incidents(incidents)

    except FileNotFoundError:
        logging.error("Unable to find an incident source")
        raise
    except json.JSONDecodeError:
        logging.error("Invalid JSON format")
        raise
    return incidents

def validate_incidents(incidents):
    if not isinstance(incidents, list):
        raise ValueError("Incidents must be a list")

    for incident in incidents:
        if not isinstance(incident, dict):
            raise ValueError("One or more incidents are not dictionaries")

        if "severity" not in incident:
            raise ValueError("One or more incidents have severity missing")

        if "service" not in incident:
            raise ValueError("One or more incidents have service missing")

        if not isinstance(incident["service"], str) or incident["service"] == "":
            raise ValueError("Service must be a non-empty string")

        if not isinstance(incident["severity"], str) or incident["severity"] not in {"low", "medium", "critical", "high"}:
            raise ValueError("Invalid severity")

    return incidents

def save_incidents(file_path, incidents):
    validate_incidents(incidents)
    data = json.dumps(incidents, indent=4)

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(data)
    except OSError:
        logging.exception("Unable to save incidents to %s", file_path)
        raise


if __name__ == "__main__":
    incidents = load_incidents("data/incidents.json")
    print(incidents)


