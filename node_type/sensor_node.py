from .node import Node

class SensorNode(Node):
    def __init__(self, id, x, y, residual_energy, comm_range, is_alive):
        super().__init__(id, x, y, residual_energy, comm_range, is_alive)
        self.cluster_head_id = None     # ID của Gateway / Cluster Head mà sensor gia nhập

    def print_axis(self):
        print(f"sensor x: {self.x}")
        print(f"sensor y: {self.y}")