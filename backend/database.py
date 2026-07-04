"""
EdgePredict AI - SQLite Database Layer
Stores vehicle data, predictions, and alerts.
"""

import sqlite3
import os
import json
from datetime import datetime
from typing import List, Dict, Optional, Any

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "edgepredict.db")


def get_connection():
    """Get a database connection with row factory enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    return conn


def init_database():
    """Initialize database tables."""
    conn = get_connection()
    cursor = conn.cursor()

    # Vehicle Sensor Data
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicle_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            engine_rpm REAL,
            coolant_temp REAL,
            battery_voltage REAL,
            fuel_pressure REAL,
            intake_air_temp REAL,
            o2_sensor_voltage REAL,
            throttle_position REAL,
            speed REAL
        )
    """)

    # Predictions
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_data_id INTEGER,
            timestamp TEXT NOT NULL,
            model_used TEXT NOT NULL,
            predicted_label INTEGER NOT NULL,
            health_score REAL NOT NULL,
            confidence REAL,
            is_anomaly INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (vehicle_data_id) REFERENCES vehicle_data(id)
        )
    """)

    # Alerts
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            alert_type TEXT NOT NULL,
            severity TEXT NOT NULL DEFAULT 'warning',
            component TEXT NOT NULL,
            message TEXT NOT NULL,
            health_score REAL,
            predicted_label INTEGER,
            is_read INTEGER DEFAULT 0,
            resolved INTEGER DEFAULT 0
        )
    """)

    # Indexes for faster queries
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_predictions_timestamp 
        ON predictions(timestamp DESC)
    """)
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_alerts_timestamp 
        ON alerts(timestamp DESC)
    """)
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_alerts_severity 
        ON alerts(severity)
    """)

    conn.commit()
    conn.close()
    print(f"[OK] Database initialized at {DB_PATH}")


def insert_vehicle_data(data: Dict[str, Any]) -> int:
    """Insert vehicle sensor data record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO vehicle_data (timestamp, engine_rpm, coolant_temp, battery_voltage,
                                   fuel_pressure, intake_air_temp, o2_sensor_voltage,
                                   throttle_position, speed)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("timestamp", datetime.now().isoformat()),
        data.get("engine_rpm"),
        data.get("coolant_temp"),
        data.get("battery_voltage"),
        data.get("fuel_pressure"),
        data.get("intake_air_temp"),
        data.get("o2_sensor_voltage"),
        data.get("throttle_position"),
        data.get("speed"),
    ))
    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id


def insert_prediction(pred: Dict[str, Any]) -> int:
    """Insert a prediction record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO predictions (vehicle_data_id, timestamp, model_used,
                                  predicted_label, health_score, confidence, is_anomaly)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        pred.get("vehicle_data_id"),
        pred.get("timestamp", datetime.now().isoformat()),
        pred.get("model_used", "xgboost"),
        pred.get("predicted_label", 0),
        pred.get("health_score", 100.0),
        pred.get("confidence", 0.0),
        pred.get("is_anomaly", 0),
    ))
    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id


def insert_alert(alert: Dict[str, Any]) -> int:
    """Insert an alert record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO alerts (timestamp, alert_type, severity, component, message,
                             health_score, predicted_label)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        alert.get("timestamp", datetime.now().isoformat()),
        alert.get("alert_type", "maintenance"),
        alert.get("severity", "warning"),
        alert.get("component", "unknown"),
        alert.get("message", ""),
        alert.get("health_score", 100.0),
        alert.get("predicted_label", 0),
    ))
    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id


def get_recent_predictions(limit: int = 100) -> List[Dict]:
    """Get most recent predictions."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.*, v.engine_rpm, v.coolant_temp, v.battery_voltage, v.speed
        FROM predictions p
        LEFT JOIN vehicle_data v ON p.vehicle_data_id = v.id
        ORDER BY p.timestamp DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_recent_alerts(limit: int = 50, unresolved_only: bool = False) -> List[Dict]:
    """Get most recent alerts."""
    conn = get_connection()
    cursor = conn.cursor()
    if unresolved_only:
        cursor.execute("""
            SELECT * FROM alerts
            WHERE resolved = 0
            ORDER BY timestamp DESC
            LIMIT ?
        """, (limit,))
    else:
        cursor.execute("""
            SELECT * FROM alerts
            ORDER BY timestamp DESC
            LIMIT ?
        """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_health_history(limit: int = 200) -> List[Dict]:
    """Get health score history for charts."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT timestamp, health_score, predicted_label, is_anomaly
        FROM predictions
        ORDER BY timestamp DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    # Return in chronological order
    result = [dict(row) for row in rows]
    result.reverse()
    return result


def resolve_alert(alert_id: int) -> bool:
    """Mark an alert as resolved."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE alerts SET resolved = 1 WHERE id = ?", (alert_id,))
    conn.commit()
    affected = cursor.rowcount
    conn.close()
    return affected > 0


def get_latest_health() -> Dict:
    """Get the latest health score."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT timestamp, health_score, predicted_label, is_anomaly
        FROM predictions
        ORDER BY timestamp DESC
        LIMIT 1
    """)
    row = cursor.fetchone()
    conn.close()
    if row:
        return dict(row)
    return {"timestamp": datetime.now().isoformat(), "health_score": 100.0, "predicted_label": 0, "is_anomaly": 0}


def clear_old_data(days: int = 30):
    """Clear data older than specified days."""
    conn = get_connection()
    cursor = conn.cursor()
    cutoff = (datetime.now().timestamp() - days * 86400) * 1000
    cursor.execute("DELETE FROM alerts WHERE timestamp < ?", (cutoff,))
    cursor.execute("DELETE FROM predictions WHERE timestamp < ?", (cutoff,))
    cursor.execute("DELETE FROM vehicle_data WHERE timestamp < ?", (cutoff,))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_database()
