from .node import Node

class Gateway(Node):
    def __init__(self, id, x, y, gateway_residual, gateway_range, is_alive):
        super().__init__(id, x, y, gateway_residual, gateway_range, is_alive)
        self.gateway_residual = gateway_residual
        self.gateway_range = gateway_range

        self.hop_count = float("inf")   
        self.members = []   # danh sách sensor đã được join
        self.dist_to_bs = []
        self.next_hop_id = None     # ID của Gateway / Cluster Head mà sensor gia nhập
        