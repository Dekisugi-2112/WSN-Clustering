import math

# --- Tham số mô hình vô tuyến ---
E_ELEC = 50e-9  # năng lượng tiêu thụ
EPS_FS = 10e-12 # the free-space (khoảng cách ngắn)
EPS_MP = 0.0013e-12 # the Multi-path (khoảng cách xa)
E_DA = 5e-9 # năng lượng tổng hợp dữ liệu

# Khoảng cách ngưỡng: dưới d0 dùng free-space, trên d0 dùng multi-path
D0 = math.sqrt(EPS_FS / EPS_MP)


# --- Tham số môi trường ---
AREA_SIZE = 400
N_SENSORS = 400
N_GATEWAYS = 40
SENSOR_RANGE = 60
GATEWAY_RANGE = 100
SENSOR_ENERGY = 2.0
GATEWAY_ENERGY = 10.0

