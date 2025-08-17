import re

_ALLOWED_PREFIXES = (
    r"^\s*ALTER\s+TABLE\s+(users|credits)\s+",
    r"^\s*CREATE\s+INDEX\s+",
    r"^\s*DROP\s+INDEX\s+",
)

def is_safe_ddl(sql: str) -> bool:
    sql = sql.strip()
    if ";" in sql[:-1]:
        return False
    for pat in _ALLOWED_PREFIXES:
        if re.match(pat, sql, flags=re.IGNORECASE):
            return True
    return False
