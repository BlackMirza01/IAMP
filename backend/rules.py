WARNING_C = 75.0
CRITICAL_C = 85.0


def assess(signal: str, value: float) -> tuple[str, str]:
    if signal == "temperature" and value > CRITICAL_C:
        return "critical", f"Temperature above {CRITICAL_C:.0f} °C"
    if signal == "temperature" and value > WARNING_C:
        return "warning", f"Temperature above {WARNING_C:.0f} °C"
    return "ok", ""