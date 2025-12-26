from datetime import datetime

def parse_date(date_str):
    return datetime.strptime(date_str, "%Y-%m-%d")

def in_range(date, start, end):
    return start <= date <= end
