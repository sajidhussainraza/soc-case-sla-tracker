"""SOC case SLA tracking."""
from datetime import datetime
DEFAULT_SLA = {"P1": (30, 240), "P2": (60, 480), "P3": (240, 1440), "P4": (480, 4320)}

def _dt(s):
    try:
        return datetime.fromisoformat(str(s))
    except (ValueError, TypeError):
        return None

def _minutes(start, end):
    return round((end - start).total_seconds() / 60, 1) if start and end else None

def analyze(data):
    cases = data.get("cases", []) if isinstance(data, dict) else data
    ref = _dt(data.get("reference_time", "")) if isinstance(data, dict) else None
    rows, response_breaches, resolution_breaches = [], [], []
    respond_times, resolve_times = {}, {}
    for c in cases:
        priority = str(c.get("priority", "P4")).upper()
        resp_sla, res_sla = DEFAULT_SLA.get(priority, DEFAULT_SLA["P4"])
        created = _dt(c.get("created", ""))
        response = _minutes(created, _dt(c.get("first_response", "")))
        resolution = _minutes(created, _dt(c.get("resolved", "")))
        age = _minutes(created, ref) if resolution is None else None
        resp_breach = response is not None and response > resp_sla
        res_breach = (resolution is not None and resolution > res_sla) or (age is not None and age > res_sla)
        if resp_breach: response_breaches.append(c.get("id", ""))
        if res_breach: resolution_breaches.append(c.get("id", ""))
        if response is not None: respond_times.setdefault(priority, []).append(response)
        if resolution is not None: resolve_times.setdefault(priority, []).append(resolution)
        rows.append({"id": c.get("id", ""), "priority": priority,
                     "response_minutes": response, "resolution_minutes": resolution,
                     "open_age_minutes": age, "response_sla_breached": resp_breach,
                     "resolution_sla_breached": res_breach})
    def averages(d):
        return {k: round(sum(v) / len(v), 1) for k, v in d.items()}
    total = len(rows)
    return {"total_cases": total,
            "open_cases": [r["id"] for r in rows if r["resolution_minutes"] is None],
            "response_breaches": response_breaches,
            "resolution_breaches": resolution_breaches,
            "response_compliance_percent": round(100 * (total - len(response_breaches)) / total, 1) if total else 100,
            "resolution_compliance_percent": round(100 * (total - len(resolution_breaches)) / total, 1) if total else 100,
            "mean_response_minutes_by_priority": averages(respond_times),
            "mean_resolution_minutes_by_priority": averages(resolve_times),
            "cases": rows}
