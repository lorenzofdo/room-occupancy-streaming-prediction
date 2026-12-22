<a id="readme-top"></a>

# Real-Time Room Occupancy Prediction with Kafka and Spark

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-7.6-231F20?logo=apachekafka&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Spark-Structured%20Streaming-E25A1C?logo=apachespark&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

A containerised **batch + streaming** architecture. A Random Forest is trained with **Spark MLlib** on a
**1-million-record** sensor history, then applied **in real time** to IoT events flowing through **Kafka**, with a live
dashboard that flags whether a room is occupied.

Big Data architectures course project, Universidad Alfonso X el Sabio.

## Architecture

```mermaid
flowchart LR
  P["producer.py<br/>(IoT simulator, ~10 events/s)"] -- JSON --> K[("Kafka<br/>topic: room_data")]
  Z[Zookeeper] --- K
  H[("Occupancy_1M.csv<br/>1M historical rows")] -- batch --> S
  K -- Structured Streaming --> S["Spark + JupyterLab<br/>Random Forest pipeline"]
  S -- memory sink --> T[(tabla_sensores)]
  T --> D["Live dashboard<br/>light, CO2, occupancy alert"]
```

1. **Batch layer**: Spark SQL exploratory analysis, then a `VectorAssembler` + `RandomForestClassifier` pipeline with
   **class weighting** (77 % empty / 23 % occupied), **3-fold cross-validation** over trees and depth, and model persistence.
2. **Speed layer**: `producer.py` sends sensor readings (temperature, humidity, light, CO2, humidity ratio) to Kafka;
   Spark Structured Streaming parses them with a strict schema and scores each micro-batch with the saved model.
3. **Serving**: predictions go to an in-memory table that a dashboard polls to plot light and CO2 and to raise an
   occupied/empty alert.

## Results

Test set (20 % random split of the 1M rows):

| Metric | Value |
|---|---|
| Accuracy | 0.9978 |
| F1-score | 0.9978 |
| ROC-AUC | 0.9999 |

| | Predicted empty | Predicted occupied |
|---|---|---|
| **Actually empty** | 153,417 | 287 |
| **Actually occupied** | 159 | 45,905 |

Feature importance: **light 82.5 %**, temperature 13.3 %, CO2 4.1 %, humidity 0.1 %, humidity ratio 0.1 %.

> **Read these numbers with care.** `Occupancy_1M.csv` is a **synthetic** dataset (one reading per minute,
> 2024–2025) where occupied and empty rooms follow clearly separated sensor ranges, so near-perfect scores are expected.
> The point of the project is the **end-to-end streaming architecture**, not the difficulty of the classification task.

## Getting started

Requirements: Docker with Docker Compose, and Python 3 on the host for the producer.

```bash
docker compose up -d                 # Zookeeper, Kafka and Spark + JupyterLab
pip install -r requirements.txt      # kafka-python, for the producer
```

1. Open JupyterLab at http://localhost:9999 (token `uax`, a fixed **local-only** token set in `docker-compose.yml`).
   The repository is mounted at `/home/jovyan/work`.
2. Place the historical dataset `Occupancy_1M.csv` in the repository root. It is **not included** (120 MB) and has the
   columns `date, Temperature, Humidity, Light, CO2, HumidityRatio, Occupancy`.
3. Run `notebook_spark.ipynb` up to the streaming cell. It trains and saves the model, or loads it if
   `modelo_random_forest_v1/` already exists.
4. Start the simulator on the host: `python producer.py`.
5. Run the dashboard cell to watch live predictions. Stop with `Ctrl+C` / interrupt the kernel, then `docker compose down`.

## Project structure

```
├── docker-compose.yml     # Zookeeper, Kafka (internal 29092 / external 9092) and Spark + JupyterLab
├── producer.py            # IoT sensor simulator → Kafka topic room_data
├── notebook_spark.ipynb   # EDA (Spark SQL), training, streaming and dashboard
└── requirements.txt       # host-side dependencies for the producer
```

The notebook and comments are in Spanish (the course language).

## Tech stack

Apache Kafka · Zookeeper · Apache Spark (Spark SQL, MLlib, Structured Streaming) · PySpark · Docker Compose ·
JupyterLab · pandas · matplotlib

## What I learned

- Kafka needs separate listeners for clients inside Docker (Spark, `kafka:29092`) and on the host (producer, `localhost:9092`).
- Training once in batch and reusing the persisted pipeline in streaming keeps preprocessing identical in both paths.
- On imbalanced data, class weights inside the Spark pipeline are a simple alternative to resampling a 1M-row dataset.
- A model is only as hard as its data: synthetic, well-separated data inflates metrics, so the architecture is the real deliverable.

## Next steps

- Commit the dataset generator so the 1M-row history is fully reproducible.
- Evaluate on the real UCI Occupancy Detection data.
- Replace the notebook dashboard with a standalone app (e.g. Streamlit) and add a smoke test in CI.

## License

[MIT](LICENSE)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
