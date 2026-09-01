from .node import Node



class SensorNode(Node):
    def __init__(self, id, x, y, sensor_residual, sensor_range, is_alive):
        super().__init__(id, x, y, sensor_residual, sensor_range, is_alive)
        self.sensor_residual = sensor_residual
        self.sensor_range = sensor_range
        self.cluster_head_id = None     # ID của Gateway / Cluster Head mà sensor gia nhập

        # Trạng thái phân loại
        self.status = "unclassified"    # "coset | uncoset | inactive"
        self.backup_set = []    # danh sách sensor COset nằm trong phạm vi
        self.relay_node_id = None

    def print_axis(self):
        print(f"sensor x: {self.x}")
        print(f"sensor y: {self.y}")
        print(f"sensor range: {self.sensor_range}")

    def set_coset(self, gateway_id):
        self.status = "coset"
        self.cluster_head_id = gateway_id

    def set_uncoset(self):
        self.status = "uncoset"
        self.cluster_head_id = None

    def set_inactive(self):
        self.status = "inactive"

    def is_coset(self):
        return self.status == "coset"

    def is_uncoset(self):
        return self.status == "uncoset"

    def is_inactive(self):
        return self.status == "inactive"

