import node


class BaseStation(Node):
    def __init__(self, node_id, x, y, residual_energy, comm_range, is_alive):
        super().__init__(node_id, x, y, residual_energy, comm_range, is_alive)
        self.hop_count = 0
        self.received_packets = []