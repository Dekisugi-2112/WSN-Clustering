import random

from . import parameters as para

from node_type.sensor_node import SensorNode
from node_type.gateway import Gateway
from node_type.base_station import BaseStation

# --- Tham số môi trường ---
AREA_SIZE = para.AREA_SIZE
N_SENSORS = para.N_SENSORS
N_GATEWAYS = para.N_GATEWAYS
SENSOR_RANGE = para.SENSOR_RANGE
GATEWAY_RANGE = para.GATEWAY_RANGE
SENSOR_ENERGY = para.SENSOR_ENERGY
GATEWAY_ENERGY = para.GATEWAY_ENERGY

random.seed(42)

# --- Dữ liệu mẫu 1 ---
# Base Station tại tâm
bs = BaseStation(
    id=0, 
    x=200, 
    y=200, 
    bs_residual=float("inf"), 
    bs_range=float("inf"), 
    is_alive=True
)

# Sensors
sensors = [
    SensorNode(
        id = 1000 + i,
        x = round(random.uniform(0, AREA_SIZE), 2),
        y = round(random.uniform(0, AREA_SIZE), 2),
        sensor_residual = SENSOR_ENERGY, 
        sensor_range = SENSOR_RANGE, 
        is_alive = True
    )
    for i in range(N_SENSORS)
]

# Gateways
gateways = [
    Gateway(
        id = i,
        x = round(random.uniform(0, AREA_SIZE), 2),
        y = round(random.uniform(0, AREA_SIZE), 2),
        gateway_residual = GATEWAY_ENERGY, 
        gateway_range = GATEWAY_RANGE, 
        is_alive = True
    )
    for i in range(N_GATEWAYS)
]

# ============================================================
# KIỂM TRA NHANH
# ============================================================
def print_info():
    print(f"Tổng sensor:   {len(sensors)}")
    print(f"Tổng gateway:  {len(gateways)}")
    print(f"BS vị trí:     ({bs.x}, {bs.y})")
    print(f"Gateway[0]:    id={gateways[0].id}, x={gateways[0].x}, y={gateways[0].y}")
    print(f"Sensor[0]:     id={sensors[0].id},  x={sensors[0].x},  y={sensors[0].y}")
# Đếm thử COset / UnCOset
def count_coset():
    n_coset = 0
    for s in sensors:
        in_range = any(s.distance_to(gw) <= s.sensor_range for gw in gateways)
        if in_range:
            n_coset += 1
    print(f"\nCOset:   {n_coset} / {N_SENSORS}")
    print(f"UnCOset: {N_SENSORS - n_coset} / {N_SENSORS}")