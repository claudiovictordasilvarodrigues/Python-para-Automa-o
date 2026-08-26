def get_unique_ips(events):
    return {event["ip"] for event in events}
    

def get_unique_ports(events):
    return {event["port"] for event in events}
    

def get_blocked_events(events):
    return [event for event in events if event["status"] ==
    "blocked"]
     

def get_protocols(events):
    return {event["protocol"] for event in events}
    


def analyzer(events):
    blocked_events = get_blocked_events(events)

    return {
        "unique_ips": get_unique_ips(events),
        "unique_ports": get_unique_ports(events),
        "blocked_events": blocked_events,
        "protocols": get_protocols(events),
        "total_events": len(events),
        "total_blocked": len(blocked_events)
    }

