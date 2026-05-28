# DESIGN_SPEC.md

## Overview
The `f1-expert-agent` is a specialized Data Agent built using ADK to serve as a Formula One expert analyst. It leverages a BigQuery dataset containing historical F1 data (races, results, drivers, constructors, circuits, etc.) to provide accurate and detailed answers to user inquiries. The agent uses natural language to understand questions, translates them into SQL queries, executes them against BigQuery, and synthesizes the results into expert commentary.

## Example Use Cases
1. **Historical Records:** "Who has the most wins at the Monza circuit?" -> Agent queries `results`, `races`, and `circuits` tables to find the driver with the highest count of `positionOrder = 1` at Monza.
2. **Driver Performance:** "Compare the podium finishes of Lewis Hamilton and Michael Schumacher in their first 5 seasons." -> Agent filters `results` and `races` by driver names and year ranges.
3. **Constructor Analysis:** "Which team had the best average pit stop time in 2023?" -> Agent aggregates `pit_stops` data joined with `results` and `constructors`.
4. **Circuit Info:** "What is the longest circuit in the current calendar?" -> Agent queries `circuits` and `races` for the latest season.

## Tools Required
- **`query_f1_data`**: A custom tool that takes a SQL query string as input, executes it against the `formula_one` BigQuery dataset, and returns the results as a list of dictionaries.
  - **Auth:** Uses Application Default Credentials (ADC) with access to BigQuery.
  - **Dataset:** `formula_one` in project `qwiklabs-asl-03-46a033ad38bd`.

## Constraints & Safety Rules
- **Domain Focus:** Strictly limit responses to Formula One related topics. Do not answer questions about other sports, financial advice, or general knowledge outside of F1.
- **Data Integrity:** Only use data from the provided BigQuery tables. Do not hallucinate historical facts not present in the data.
- **Read-Only:** The agent must only perform `SELECT` operations. No `INSERT`, `UPDATE`, `DELETE`, or `DROP` operations are allowed.
- **SQL Injection:** Validate or sanitize natural language inputs to prevent malicious SQL generation (though the LLM is the primary generator).

## Success Criteria
- **Accuracy:** SQL queries generated correctly map to the user's natural language intent.
- **Completeness:** Answers are comprehensive and cite data points from the results.
- **Expert Tone:** Responses are delivered in a professional F1 analyst style.
- **Performance:** End-to-end response time (including BQ execution) is within acceptable limits for interactive use.

## Edge Cases to Handle
- **Ambiguous Queries:** If a user asks "Who won?", the agent should ask for clarification (which race, which season?).
- **No Data Found:** If a query returns no results, the agent should inform the user gracefully instead of speculating.
- **Complex Aggregations:** Handling requests that require joining multiple large tables (e.g., `lap_times` and `results`).
- **Invalid SQL:** If the generated SQL fails, the agent should attempt to correct it or explain the limitation.
