import math

from config import parameters as para

# --- Tham số mô hình vô tuyến ---
E_ELEC = para.E_ELEC  # năng lượng tiêu thụ
EPS_FS = para.EPS_FS # the free-space (khoảng cách ngắn)
EPS_MP = para.EPS_MP # the Multi-path (khoảng cách xa)
E_DA = para.E_DA # năng lượng tổng hợp dữ liệu

# Khoảng cách ngưỡng: dưới d0 dùng free-space, trên d0 dùng multi-path
D0 = para.D0


def energy_transmitter(l_bit, distance):
    # Năng lượng truyền đi
    # Phương trình 3.1 
    if distance < D0:
        return l_bit * E_ELEC + l_bit * EPS_FS * distance**2
    else:
        return l_bit * E_ELEC + l_bit * EPS_MP * distance**4

def energy_receiver(l_bit):
    # Năng lượng nhận
    # Phương trình 3.2
    return l_bit * E_ELEC

def energy_aggregate(l_bit, n_members):
    """
    Năng lượng tổng hợp dữ liệu tại CH
    l   : kích thước gới (bit)
    n_members:  số thành viên trong cụm
    """
    return l_bit * n_members * E_DA

def cosume_transmitter(node, l_bit, distance):
    # Trừ năng lượng truyền khỏi Node, trả về True nếu còn sống
    energy_cost = energy_transmitter(l_bit, distance)
    node.residual_energy -= energy_cost
    if node.residual_energy <= 0:
        node.residual_energy = 0
        node.is_alive = False
    return node.is_alive

def cosume_receiver(node, l_bit):
    # Trừ năng lượng nhân từ Node
    energy_cost = energy_receiver(l_bit)
    node.residual_energy -= energy_cost
    if node.residual_energy <= 0:
        node.residual_energy = 0
        node.is_alive = False
    return node.is_alive

