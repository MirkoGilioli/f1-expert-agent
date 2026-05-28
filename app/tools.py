# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.cloud import bigquery
import os

def query_f1_data(sql_query: str) -> dict:
    """Executes a SQL query against the Formula One BigQuery dataset.
    
    The dataset is located in the 'formula_one' dataset of the current GCP project.
    Available tables: circuits, constructor_results, constructor_standings, constructors, 
    driver_standings, drivers, lap_times, pit_stops, qualifying, races, results, 
    seasons, sprint_results, status.

    Args:
        sql_query: A valid BigQuery SQL SELECT statement.

    Returns:
        A dictionary containing the query results or an error message.
    """
    client = bigquery.Client()
    try:
        # Safety check: only allow SELECT queries
        if not sql_query.strip().lower().startswith("select"):
            return {"error": "Only SELECT queries are allowed for safety reasons."}
            
        query_job = client.query(sql_query)
        results = query_job.result()
        
        rows = []
        for row in results:
            rows.append(dict(row))
            
        return {"status": "success", "data": rows}
    except Exception as e:
        return {"status": "error", "message": str(e)}
