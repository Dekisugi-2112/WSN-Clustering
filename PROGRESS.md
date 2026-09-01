# DFCR — Development Progress Log

Ghi lai toan bo quyet dinh thiet ke, ly do chon lua, va tien do thuc hien.

---

## DA HOAN THANH

---

### 1. Phan Tich Thanh Phan Chuong Trinh

Doc va phan tich DFCR_Theory_and_Algorithm.md, xac dinh 9 thanh phan can cai dat:

| # | Thanh phan | Mo ta |
|---|---|---|
| 1 | Data Models | Node, SensorNode, Gateway, BaseStation |
| 2 | Energy Model | E_TX (Eq.3.1), E_RX (Eq.3.2), E_DA |
| 3 | Bootstrapping | BS phat HopPacket, gateway gan HCount |
| 4 | Clustering | HELLO -> CHCost -> JOIN_REQ -> TDMA |
| 5 | Routing | RoutingCost (Eq.4.15), loop-free |
| 6 | Fault Tolerance | Weibull failure model + recovery |
| 7 | Simulation Loop | N rounds, moi round = Setup + Steady-State |
| 8 | Metrics | 6 chi so danh gia tu paper |
| 9 | Visualization | Topology + bieu do so sanh |

---

### 2. Thiet Ke Cau Truc Thu Muc

Nguyen tac ap dung:
- Separation of Concerns: moi thanh phan ly thuyet = 1 module rieng
- Phu thuoc 1 chieu: config -> node_type -> energy_model -> algorithms -> simulation -> metrics
- Khong co import vong

---

### 3. node_type/node.py — Lop Co So Node

Thuoc tinh: id, x, y, residual_energy, comm_range, is_alive
Methods: distance_to(other), is_in_range(self, other)

Loi da sua:
- is_in_range thieu self trong dinh nghia
- Goi self.distance_to(self, other) thua self

---

### 4. node_type/sensor_node.py — Lop SensorNode

Thuoc tinh rieng:
  self.sensor_range    = sensor_range   # R_S = 60m
  self.cluster_head_id = None
  self.status          = "unclassified" # coset | uncoset | inactive
  self.backup_set      = []             # Eq.4.8
  self.relay_node_id   = None

State methods: set_coset(), set_uncoset(), set_inactive()
Query methods: is_coset(), is_uncoset(), is_inactive()

Quyet dinh thiet ke:
- self.sensor_range luu them trong SensorNode de ten ro nghia
- Logic phan loai COset/UnCOset o NGOAI class (trong algorithms/)
- Class chi cung cap set_*() de thay doi trang thai

Loi da sua:
- is__inactive thua 1 dau _ -> is_inactive
- return self.status = "inactive" dung = thay == -> SyntaxError

---

### 5. node_type/gateway.py — Lop Gateway

Thuoc tinh hien tai:
  self.gateway_residual, self.gateway_range, self.ch_next_id

Thuoc tinh can them:
  self.hop_count   = float(inf)   # HCount — Eq.4.4
  self.dist_to_bs  = None
  self.members     = []
  self.back_ch_set = []           # BackCH — Eq.4.5

Loi da sua:
- import node sai -> from .node import Node
- class Gateway khong ke thua -> class Gateway(Node)
- Ten tham so khong nhat quan -> thong nhat gateway_range
- self.sensor_range = sensor_range sai -> da xoa

---

### 6. node_type/base_station.py — Lop BaseStation

Quyet dinh: CO nen lam class.
Ly do: cong thuc 4.13 can dis(g_i, BS) -> BS phai la object co x, y
  distance = gateway.distance_to(base_station)

Thuoc tinh: hop_count=0, received_packets=[]
BS co nguon dien vo han, khong bao gio chet.

Loi da sua: import node -> from .node import Node

---

### 7. energy_model/energy_model.py — Mo Hinh Nang Luong

Ham da cai dat:
  energy_transmitter(l_bit, distance)   -> Eq.3.1, phan nhanh theo d vs D0
  energy_receiver(l_bit)                -> Eq.3.2
  energy_aggregate(l_bit, n_members)    -> E_DA model
  consume_transmitter(node, l_bit, d)   -> Tru energy, cap nhat is_alive
  consume_receiver(node, l_bit)         -> Tru energy, cap nhat is_alive

Tham so tu config/parameters.py:
  E_ELEC = 50e-9, EPS_FS = 10e-12, EPS_MP = 0.0013e-12, E_DA = 5e-9

Loi chua sua: cosume_ -> consume_ (typo ten ham)

---

### 8. config/parameters.py — Hang So Vat Ly

Tap trung toan bo hang so tu Bang 1 cua paper.
Moi module khac deu import tu day — thay doi tham so chi can sua 1 cho.

---

### 9. config/scenarios.py — Kich Ban Mo Phong

WSN#1: 400x400m, 400 sensor, 40 gateway, BS tai (200,200)
- random.seed(42): dam bao tai tao duoc ket qua (reproducible)
- print_info(): in thong tin co ban
- count_coset(): dem nhanh COset/UnCOset

---

### 10. algorithms/clustering.py — Phan Cum (Dang Lam)

Da co:
- classify_sensors(): phan loai COset/UnCOset (Eq.4.6/4.7)
- cluster_head_cost(): tinh CHCost (Eq.4.13)
- find_gateway_belongs_to(): chon CH tot nhat

Loi chua sua:
- base_station chua duoc truyen vao ham -> NameError
- CH_Cost_scores.append(CH_Cost) sai bien -> phai la CH_score
- max(CH_Cost_scores) tra ve so khong phai gateway object

---

### 11. Thiet Ke Message Types

Quyet dinh: Dung class Python thay vi dict.
Can tao file: node_type/message.py

| Class | Ai gui | Ai nhan | Noi dung |
|---|---|---|---|
| HelloMessage | Gateway | Sensor | gateway_id, residual, dist_to_bs |
| HopPacket | BS/Gateway | Gateway | counter (HCount) |
| HelpMessage | Sensor UnCOset | Lan can | sender_id, x, y |
| JoinRequest | Sensor COset | Gateway | sensor_id, gateway_id |
| AckMessage | Gateway/Node | Nguoi gui | sender_id, receiver_id, success |

---

### 12. Thiet Ke Bootstrapping

Thuat toan: BFS tu BS ra ngoai
File can tao: algorithms/bootstrapping.py

Co che chong lap (Paper Phan 4.1):
- Nhan counter nho hon gia tri dang luu -> cap nhat va lan tiep
- Nhan counter lon hon hoac bang -> bo qua

---

## CHUA LAM

| Thanh phan | Trang thai |
|---|---|
| algorithms/bootstrapping.py | Thiet ke xong, chua viet code |
| Sua loi algorithms/clustering.py | Da xac dinh loi, chua sua |
| algorithms/routing.py | Chua bat dau |
| fault_tolerance/ | Chua bat dau |
| metrics/ | Chua bat dau |
| visualization/ | Chua bat dau |
| node_type/message.py | Thiet ke xong, chua viet code |
| TDMA scheduling | Chua bat dau |
| Simulation loop hoan chinh | main.py co khung, chua goi duoc cac phase |

---

## DANH SACH LOI DA PHAT HIEN

| File | Loi | Da sua? |
|---|---|---|
| node_type/node.py | is_in_range thieu self, goi sai distance_to | Yes |
| node_type/sensor_node.py | is__inactive thua _, dung = thay == | Yes |
| node_type/gateway.py | import sai, khong ke thua Node, ten tham so lon | Yes |
| node_type/base_station.py | import node sai | Yes |
| energy_model/energy_model.py | n_mambers typo, cosume_ typo | Partial |
| algorithms/clustering.py | base_station undefined, sai bien, max() sai logic | No |
