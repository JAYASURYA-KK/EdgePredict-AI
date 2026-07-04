"""
EdgePredict AI - Synthetic Vehicle Sensor Data Generator
Generates realistic CAN bus / OBD-II style sensor data for:
- Engine RPM
- Coolant Temperature
- Battery Voltage
- Fuel Pressure
- Intake Air Temperature
- Oxygen Sensor
- Throttle Position
- Vehicle Speed

Includes both normal operation and anomalous/fault conditions.
"""

import numpy as np
import pandas as pd
import os
from datetime import datetime, timedelta

# Ensure deterministic reproducibility
np.random.seed(42)


def generate_normal_sample(timestamp: float) -> dict:
    """Generate a single sample of normal vehicle sensor readings."""
    # Engine RPM: 700-3000 RPM under normal operation
    rpm = np.random.normal(1500, 400)
    rpm = np.clip(rpm, 600, 3500)

    # Coolant Temperature: 80-100°C (normal operating range)
    coolant_temp = np.random.normal(90, 5)
    coolant_temp = np.clip(coolant_temp, 75, 105)

    # Battery Voltage: 12.0-14.5V (healthy alternator charging)
    battery_voltage = np.random.normal(13.2, 0.6)
    battery_voltage = np.clip(battery_voltage, 12.0, 14.8)

    # Fuel Pressure: 30-80 PSI
    fuel_pressure = np.random.normal(55, 10)
    fuel_pressure = np.clip(fuel_pressure, 25, 85)

    # Intake Air Temperature: 20-50°C
    intake_air_temp = np.random.normal(35, 8)
    intake_air_temp = np.clip(intake_air_temp, 15, 55)

    # Oxygen Sensor: 0.1-0.9V (narrowband O2 sensor)
    o2_sensor = np.random.normal(0.5, 0.2)
    o2_sensor = np.clip(o2_sensor, 0.05, 0.95)

    # Throttle Position: 0-100%
    throttle_pos = np.random.normal(25, 15)
    throttle_pos = np.clip(throttle_pos, 0, 100)

    # Vehicle Speed: 0-120 km/h
    speed = np.random.normal(60, 30)
    speed = np.clip(speed, 0, 130)

    return {
        "timestamp": timestamp,
        "engine_rpm": round(rpm, 2),
        "coolant_temp": round(coolant_temp, 2),
        "battery_voltage": round(battery_voltage, 3),
        "fuel_pressure": round(fuel_pressure, 2),
        "intake_air_temp": round(intake_air_temp, 2),
        "o2_sensor_voltage": round(o2_sensor, 3),
        "throttle_position": round(throttle_pos, 2),
        "speed": round(speed, 2),
        "label": 0,  # 0 = normal
    }


def generate_engine_anomaly(timestamp: float) -> dict:
    """Engine misfire or overheating - elevated RPM, high coolant temp."""
    sample = generate_normal_sample(timestamp)
    # Spike RPM and coolant temp
    sample["engine_rpm"] = round(np.random.uniform(3500, 6000), 2)
    sample["coolant_temp"] = round(np.random.uniform(105, 130), 2)
    sample["label"] = 1  # 1 = engine anomaly
    return sample


def generate_battery_anomaly(timestamp: float) -> dict:
    """Battery/alternator failure - low or overcharging voltage."""
    sample = generate_normal_sample(timestamp)
    sample["battery_voltage"] = round(np.random.uniform(9.0, 11.5), 3)
    sample["label"] = 2  # 2 = battery anomaly
    return sample


def generate_temperature_anomaly(timestamp: float) -> dict:
    """Cooling system failure - very high intake and coolant temps."""
    sample = generate_normal_sample(timestamp)
    sample["coolant_temp"] = round(np.random.uniform(110, 140), 2)
    sample["intake_air_temp"] = round(np.random.uniform(55, 85), 2)
    sample["label"] = 3  # 3 = temperature anomaly
    return sample


def generate_sensor_anomaly(timestamp: float) -> dict:
    """Sensor failure - erratic or stuck readings (O2 sensor)."""
    sample = generate_normal_sample(timestamp)
    # O2 sensor stuck high or low
    sample["o2_sensor_voltage"] = round(np.random.choice([0.0, 1.0, 0.92, 0.08]), 3)
    # Sometimes throttle position also stuck
    if np.random.random() > 0.5:
        sample["throttle_position"] = round(np.random.choice([0.0, 100.0]), 2)
    sample["label"] = 4  # 4 = sensor anomaly
    return sample


def generate_dataset(
    num_normal: int = 5000,
    num_engine_anomaly: int = 200,
    num_battery_anomaly: int = 200,
    num_temp_anomaly: int = 200,
    num_sensor_anomaly: int = 200,
    start_time: datetime = None,
    interval_seconds: int = 1,
    output_path: str = "data/vehicle_sensor_data.csv",
    seed: int = 42,
):
    """
    Generate a complete synthetic vehicle sensor dataset.

    Parameters:
        num_normal: Number of normal samples
        num_engine_anomaly: Number of engine anomaly samples
        num_battery_anomaly: Number of battery anomaly samples
        num_temp_anomaly: Number of temperature anomaly samples
        num_sensor_anomaly: Number of sensor anomaly samples
        start_time: Start timestamp for data generation
        interval_seconds: Time interval between samples (seconds)
        output_path: Path to save the CSV file
        seed: Random seed for reproducibility
    """
    np.random.seed(seed)

    if start_time is None:
        start_time = datetime(2026, 6, 1, 8, 0, 0)

    timestamp = start_time.timestamp()

    records = []

    # Generate normal data
    print(f"Generating {num_normal} normal samples...")
    for i in range(num_normal):
        records.append(generate_normal_sample(timestamp))
        timestamp += interval_seconds

    # Generate engine anomalies
    print(f"Generating {num_engine_anomaly} engine anomaly samples...")
    for i in range(num_engine_anomaly):
        records.append(generate_engine_anomaly(timestamp))
        timestamp += interval_seconds

    # Generate battery anomalies
    print(f"Generating {num_battery_anomaly} battery anomaly samples...")
    for i in range(num_battery_anomaly):
        records.append(generate_battery_anomaly(timestamp))
        timestamp += interval_seconds

    # Generate temperature anomalies
    print(f"Generating {num_temp_anomaly} temperature anomaly samples...")
    for i in range(num_temp_anomaly):
        records.append(generate_temperature_anomaly(timestamp))
        timestamp += interval_seconds

    # Generate sensor anomalies
    print(f"Generating {num_sensor_anomaly} sensor anomaly samples...")
    for i in range(num_sensor_anomaly):
        records.append(generate_sensor_anomaly(timestamp))
        timestamp += interval_seconds

    # Shuffle the dataset
    np.random.shuffle(records)

    # Create DataFrame
    df = pd.DataFrame(records)

    # Convert timestamps back to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="s")

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"Dataset saved to {output_path}")
    print(f"Total samples: {len(df)}")
    print(f"Normal samples: {(df['label'] == 0).sum()}")
    print(f"Engine anomalies: {(df['label'] == 1).sum()}")
    print(f"Battery anomalies: {(df['label'] == 2).sum()}")
    print(f"Temperature anomalies: {(df['label'] == 3).sum()}")
    print(f"Sensor anomalies: {(df['label'] == 4).sum()}")

    return df


def generate_live_stream_sample(is_anomaly: bool = False, anomaly_type: str = None) -> dict:
    """
    Generate a single sample suitable for live streaming / real-time prediction.

    Parameters:
        is_anomaly: Whether to generate an anomalous sample
        anomaly_type: Type of anomaly: 'engine', 'battery', 'temperature', 'sensor'
    """
    timestamp = datetime.now().timestamp()

    if not is_anomaly:
        return generate_normal_sample(timestamp)

    if anomaly_type == "engine" or anomaly_type is None:
        return generate_engine_anomaly(timestamp)
    elif anomaly_type == "battery":
        return generate_battery_anomaly(timestamp)
    elif anomaly_type == "temperature":
        return generate_temperature_anomaly(timestamp)
    elif anomaly_type == "sensor":
        return generate_sensor_anomaly(timestamp)
    else:
        return generate_normal_sample(timestamp)


if __name__ == "__main__":
    print("=" * 60)
    print("EdgePredict AI - Synthetic Dataset Generator")
    print("=" * 60)

    # Generate a comprehensive dataset
    df = generate_dataset(
        num_normal=5000,
        num_engine_anomaly=300,
        num_battery_anomaly=300,
        num_temp_anomaly=300,
        num_sensor_anomaly=300,
        interval_seconds=2,
        output_path="data/vehicle_sensor_data.csv",
    )

    # Also generate a smaller test set
    df_test = generate_dataset(
        num_normal=1000,
        num_engine_anomaly=50,
        num_battery_anomaly=50,
        num_temp_anomaly=50,
        num_sensor_anomaly=50,
        start_time=datetime(2026, 7, 1, 8, 0, 0),
        interval_seconds=2,
        output_path="data/vehicle_sensor_data_test.csv",
    )

    print("\n✅ Dataset generation complete!")
    print("\nFeature columns: engine_rpm, coolant_temp, battery_voltage, fuel_pressure, intake_air_temp, o2_sensor_voltage, throttle_position, speed")
    print("Label mapping: 0=Normal, 1=Engine, 2=Battery, 3=Temperature, 4=Sensor")
