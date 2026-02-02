# Streaming Room Occupancy Detection with Kafka and Spark

## Project Description
This project implements a real-time data processing system to detect room occupancy based on environmental sensor data. The system simulates IoT events and processes them using a scalable streaming architecture built on Apache Kafka and Apache Spark.

The objective is to demonstrate how batch-trained machine learning models can be deployed in a streaming context to perform live predictions over continuous data flows.

---

## System Design
The solution is structured as a data pipeline with the following stages:

1. **Event Generation**  
   A Python producer simulates sensor measurements (e.g. light, CO2, temperature, humidity) and publishes them as JSON messages to a Kafka topic.

2. **Stream Ingestion**  
   Kafka acts as the message broker, decoupling data producers from consumers and enabling fault-tolerant ingestion.

3. **Batch Model Training**  
   A supervised classification model is trained offline using historical sensor data with Spark ML.

4. **Real-Time Inference**  
   Spark Structured Streaming consumes Kafka messages, applies the same preprocessing pipeline, and generates occupancy predictions in near real time.

5. **Visualization / Output**  
   Predictions are written to an in-memory table and monitored during execution.

---

## Repository Contents
- `docker-compose.yml` – Containerized environment for Kafka and Spark
- `producer.py` – IoT sensor data simulator
- `notebook_spark.ipynb` – Data preprocessing, model training, evaluation, and streaming inference
---

## Machine Learning Approach
- **Problem type**: Binary classification
- **Target variable**: Room occupancy (occupied / not occupied)
- **Model**: Random Forest implemented with Spark ML
- **Training strategy**: Batch learning on historical data
- **Evaluation metrics**: Accuracy, F1-score, ROC-AUC
- **Imbalance handling**: Class weighting
- **Key insight**: Light intensity is the most influential feature for occupancy detection

---

## Technologies
- Apache Kafka
- Apache Spark (Spark SQL, Spark ML, Structured Streaming)
- Docker & Docker Compose
- Python
- Jupyter Notebook

---

## Academic Context
This repository was developed as part of an academic project focused on streaming architectures, scalable data processing, and real-time machine learning systems.

---

## Disclaimer
This project is for educational purposes only.

---

## Author
**Lorenzo Ferrer de Oya**  
Data Science and Artificial Intelligence Engineer
