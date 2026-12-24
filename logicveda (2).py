
import duckdb
import pandas as pd
from datetime import datetime

con = duckdb.connect("logicveda.duckdb")

con.execute("""
CREATE OR REPLACE TABLE monthly_data AS
SELECT * FROM read_csv_auto(
    '/content/monthly_data/*.csv',
    union_by_name=true
)
""")

count = con.execute(
    "SELECT COUNT(*) FROM monthly_data"
).fetchone()[0]

log = pd.DataFrame([{
    "run_time": datetime.now(),
    "total_rows": count,
    "status": "SUCCESS"
}])

log.to_csv("run_log.csv", index=False)

print("Rows:", count)
print("Pipeline completed!")
