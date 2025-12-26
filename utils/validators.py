def validate_source(source):
    allowed = ["g2", "capterra", "trustpilot"]
    if source.lower() not in allowed:
        raise ValueError(f"Source must be one of {allowed}")
