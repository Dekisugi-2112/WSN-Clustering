import math


class Node:
    def __init__(self, node_id, x, y, residual_energy, comm_range, is_alive):
        self.id = node_id
        self.x = x
        self.y = y
        self.residual_energy = residual_energy
        self.node_range = comm_range
        self.is_alive = is_alive

    def distance_to(self, other):
        # Tính khoảng cách Euclid
        dis_x = self.x - other.x
        dis_y = self.y - other.y
        return math.sqrt(dis_x ** 2 + dis_y ** 2)

    

class SensorNode(Node):
    def __init__(self, node_id, x, y, residual_energy, comm_range, is_alive):
        super().__init__(node_id, x, y, residual_energy, comm_range, is_alive)
        self.cluster_head_id = None     # ID của Gateway / Cluster Head mà sensor gia nhập



class Gateway:
    def __init__(self, gateway_id, residual_energy, hop_count):
        self.id = gateway_id
        self. residual_energy = residual_energy
        self.hop_count = hop_count

class BaseStation(Node):
    def __init__(self, node_id, x, y, residual_energy, comm_range, is_alive):
        super().__init__(node_id, x, y, residual_energy, comm_range, is_alive)
        self.hop_count = 0
        self.received_packets = []



