


class HelloMessage:
    """
    Hello 1
    Transmitter: Base Station 
    Receiver: all gateway in bs'range
    Target: Giúp mỗi Gateway biết khoảng cách đến BS để chọn mức công suất phát phù hợp

    -------------------------------
    Hello 2:
    Transmitter: Gateway
    Receiver: sensor in ch'range
    Content: [gateway_id, gateway_energy, distance_to_bs]
    Target: sensor nhân được >= 1 HELLO -> COset, không nhận được -> UnCOset
    """
    def __init__(self, gateway_id, gateway_residual, dist_to_bs):
        self.gateway_id = gateway_id
        self.gateway_residual = gateway_residual
        self.dist_to_bs = dist_to_bs

def send_hello(base_station, gateway):
    pass



class HopPacket: 
    """
    Transmitter: Ban đầu là BS, sau đó mỗi Gateway phát tiếp
    Receiver: gateways in gateways' range
    Content: [counter]
    Target: Lan truyền thông tin số bước nhảy (HCount) từ BS ra toàn mạng Gateway
    cơ chế: Gateway chỉ phát tiếp nếu counter_nhận < counter_đang_lưu, ngược lại bỏ qua
    """
    def __init__(self, counter):
        self.counter = counter

class HelpMessage:
    """
    HELP 1: sensor thuộc UnCOset
    Transmitter: sensors thuộc UnCoset
    Receiver: sensor thuộc COset
    Target: tìm kiếm nút chuyển tiếp (relay)

    ------------------------
    HELP 2: CH lỗi (Fault Recovery)
    Transmitter: sensor có CH bị hỏng
    Receiver: Gateway còn sống thuộc ComCH(si) và sensor lần cận thuộc COset
    Target: Tìm CH mới hoặc nút relay sau khi CH hỏng
    """

    pass

class JoinRequest:
    """
    Transmitter: sensor thuộc COset
    Receiver: Gateway được chọn
    ProtocolMAC: CSMA/CA
    Target: gia nhập cluster của CH
    """
    pass

class AckMessage:
    """
    ACK tầng phân cụm, sensor to ch
    ch giửi ACK cho sensor sau khi nhận dữ liệu, sensor không nhận được ACK -> phát hiện CH hỏng

    ----------------
    CAK tầng định tuyến, gateway to gateway
    gateway giứi ACK cho gateway trước khi xác nhận đã nhận và chuyển tiếp dữ liệu,
    không nhận được ACK -> phát hiện next-hop hỏng



    """
    pass

