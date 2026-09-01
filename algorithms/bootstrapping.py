# algorithms/bootstrapping.py

from collections import deque   # hàng đợi BFS — lan truyền theo lớp

def bootstrapping(base_station, gateways):
    """
    Giai đoạn Bootstrapping — Phần 4.1, Paper Azharuddin et al. (2015)
    BS phát HopPacket, mỗi gateway ghi nhận HCount và khoảng cách tới BS.
    Dùng BFS (Breadth-First Search) để lan truyền đúng thứ tự hop.
    """

    # Bước 1: Reset tất cả gateway về trạng thái chưa biết
    for gw in gateways:
        gw.hop_count  = float('inf')
        gw.dist_to_bs = None

    # Bước 2: BS phát HopPacket — tìm gateway trong tầm BS
    queue = deque()   # hàng đợi xử lý theo thứ tự

    for gw in gateways:
        dist = gw.distance_to(base_station)
        if dist <= gw.gateway_range:
            # Gateway này "nghe" được BS trực tiếp → HCount = 1
            gw.hop_count  = 1
            gw.dist_to_bs = dist
            queue.append(gw)   # đưa vào hàng đợi để lan tiếp

    # Bước 3: Lan truyền BFS
    # Mỗi gateway trong queue phát HopPacket cho các gateway lân cận
    while queue:
        current_gw = queue.popleft()

        for neighbor_gw in gateways:
            if neighbor_gw.id == current_gw.id:
                continue   # bỏ qua chính mình

            dist_between = current_gw.distance_to(neighbor_gw)
            if dist_between > current_gw.gateway_range:
                continue   # ngoài tầm, không nghe được

            new_hop_count = current_gw.hop_count + 1

            # Cơ chế chống lặp: chỉ cập nhật nếu tìm được đường NGẮN HƠN
            if new_hop_count < neighbor_gw.hop_count:
                neighbor_gw.hop_count  = new_hop_count
                neighbor_gw.dist_to_bs = neighbor_gw.distance_to(base_station)
                queue.append(neighbor_gw)   # tiếp tục lan truyền từ đây