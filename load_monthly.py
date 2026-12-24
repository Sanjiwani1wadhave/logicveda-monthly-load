import duckdb
import pandas as pd
from datetime import datetime

# Connect to DuckDB
con = duckdb.connect("logicveda.duckdb")

# Create run log table
con.execute("""
CREATE TABLE IF NOT EXISTS run_log (
    run_id INTEGER,
    run_time TIMESTAMP,
    rows_read INTEGER,
    rows_loaded INTEGER,
    rows_set_aside INTEGER
)
""")

print("DuckDB connected successfully!")
print("Run log table created successfully!")

con.close()
