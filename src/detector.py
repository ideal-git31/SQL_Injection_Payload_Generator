SQL_ERRORS = [
    "mysql_fetch",
    "syntax error",
    "PDOException",
    "You have an error in your SQL syntax",
    "Warning: mysql",
    "Unclosed quotation mark",
    "ORA-01756",
    "ODBC SQL Server Driver"
]


def vulnerability_detected(original_len, response_text):
    text_lower = response_text.lower()

    # Signature-based SQL error detection
    for err in SQL_ERRORS:
        if err.lower() in text_lower:
            return True

    # Size-based heuristic detection
    size_change = abs(len(response_text) - original_len)
    if size_change > original_len * 0.40:
        return True

    return False
