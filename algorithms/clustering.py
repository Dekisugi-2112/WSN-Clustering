

def classify_sensors(sensors, gateways):
    """
    Phân loại sensor vào COset hoặc UnCOset
    Phương trình 4.6 / 4.7
    """
    for sensor in sensors:
        # Tìm gateway gần sensor nhất
        gws_in_range = [gw for gw in gateways if sensor.distance_to(gw) <= sensor.sensor_range]

        if len(gws_in_range) > 0:
            # Dựa vào hàm chi phí để tìm ra CH thuộc về
            CH_belongs = find_gateway_belongs_to(sensor, gws_in_range)
            sensor.set_coset(CH_belongs)
        else:
            sensor.set_uncoset()

# sensor thuộc COset tìm cluster head
def cluster_head_cost(sensor, gateway):
    # Phương trình 4.13
    CH_Cost = gateway.gateway_residual / (sensor.distance_to(gateway) * gateway.distance_to(base_station))
    return CH_Cost

def find_gateway_belongs_to(sensor, gateways):
    # Chọn CH dựa vào công thức 4.13
    CH_Cost_scores = []
    for gateway in gateways:
        CH_score = cluster_head_cost(sensor, gateway)
        CH_Cost_scores.append(CH_Cost)
    CH_belongs = max(CH_Cost_scores)
    return CH_belongs

# sensor thuộc UnCOset tìm sensor thuộc COseet
