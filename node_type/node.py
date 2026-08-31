import math


class Node:
    def __init__(self, id, x, y, residual_energy, comm_range, is_alive):
        self.id = id
        self.x = x
        self.y = y
        self.residual_energy = residual_energy
        self.comm_range = comm_range
        self.is_alive = is_alive

    # Công thức Euclid tính khoảng cách giữa 2 node dựa trên x and y
    def distance_to(self, other):
        # Tính khoảng cách Euclid
        dis_x = self.x - other.x
        dis_y = self.y - other.y
        return math.sqrt(dis_x ** 2 + dis_y ** 2)

    # Kiểm tra node có nằm trong phạm vi phủ không
    def is_in_rane(self, other):
        dis_to = self.distance_to(self, other)
        min_range = min(self.comm_range, other.comm_range)
        if dis_to <= min_range:
            return True
        return False


    

        

    










