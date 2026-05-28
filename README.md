# F1 Expert Analyst Data Agent

The **F1 Expert Analyst** is a specialized AI agent built using the [Agent Development Kit (ADK)](https://github.com/google-adk) and Google Cloud's [Vertex AI](https://cloud.google.com/vertex-ai). It serves as a Formula One broadcast analyst, providing deep historical insights and answering complex data-driven questions by querying a curated F1 dataset in BigQuery.

## 🏁 Capabilities

The agent is capable of analyzing the following F1 data domains:
- **Historical Records:** Winners of specific Grands Prix, lap records, and season results.
- **Driver Performance:** Career statistics, pole positions, wins, and championship standings.
- **Constructor Analysis:** Team successes, total points, and historical dominance.
- **Race Strategy:** Pit stop timings and volume analysis (e.g., the chaotic 2023 Dutch GP).
- **Circuit Insights:** Track details and master list of F1 venues.

## 🛠️ Architecture

- **LLM:** [Gemini 3 Flash](https://cloud.google.com/vertex-ai/docs/generative-ai/model-reference/gemini) for reasoning and SQL generation.
- **Data Source:** Google BigQuery (Project: `qwiklabs-asl-03-46a033ad38bd`, Dataset: `formula_one`).
- **Framework:** Agent Development Kit (ADK) for Python.
- **Deployment:** Containerized with Docker and deployed to **Google Cloud Run**.
- **Interface:** ADK Web GUI for interactive analysis.

## 🚀 Quick Start

### Local Development

1. **Install Dependencies:**
   ```bash
   make install
   ```

2. **Run Interactive Playground:**
   ```bash
   make playground
   ```
   *Note: Select the `app` folder in the UI to start chatting.*

### Running via CLI

You can run individual queries or replay session logs using the ADK CLI:
```bash
uv run adk run app --replay test_query.json
```

## 🏗️ Project Structure

```
f1_expert_agent/
├── app/                  # Core agent logic
│   ├── agent.py          # Root agent definition & persona
│   ├── tools.py          # BigQuery 'query_f1_data' tool
│   └── fast_api_app.py   # Backend API server
├── tests/                # Unit and integration tests
├── Dockerfile            # Container definition for Cloud Run
├── Makefile              # Development and deployment commands
├── AGENT_PERFORMANCE_REPORT.md # Sample agent outputs & SQL
└── DESIGN_SPEC.md        # Original design requirements
```

## 📋 Example Questions

- *"Who has the most wins at the Monza circuit?"*
- *"Who are the top 5 drivers with the highest number of career pole positions?"*
- *"What is the largest number of pit stops recorded in a single race?"*
- *"Compare the average points per race for Lewis Hamilton and Max Verstappen."*

## 📦 Deployment

The agent is deployed to Cloud Run using a dedicated service account with read-only access to BigQuery.

To redeploy:
```bash
make deploy
```

---
Generated with [`googleCloudPlatform/agent-starter-pack`](https://github.com/GoogleCloudPlatform/agent-starter-pack).
