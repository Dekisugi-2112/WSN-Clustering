from .node import Node


class BaseStation(Node):
    def __init__(self, id, x, y, bs_residual, bs_range, is_alive):
        super().__init__(id, x, y, bs_residual, bs_range, is_alive)

        self.hop_count = 0
        self.received_packets = []