# Cơ Sở Lý Thuyết và Nguyên Lý Hoạt Động Thuật Toán DFCR 

> **Nguồn tham khảo gốc duy nhất:**
> Azharuddin, M., Kuila, P., & Jana, P. K. (2015). *Energy efficient fault tolerant clustering and routing algorithms for wireless sensor networks*. **Computers & Electrical Engineering**, 41, 177–190. https://doi.org/10.1016/j.compeleceng.2014.07.019

---

## 1. Bối Cảnh và Vấn Đề Nghiên Cứu (Introduction)

### 1.1. Tại sao WSN cần thuật toán phân cụm?

Mạng cảm biến không dây (WSN) được ứng dụng rộng rãi trong giám sát môi trường, quân sự, y tế và quản lý thảm họa. Ràng buộc lớn nhất là **nguồn năng lượng giới hạn và không thể thay thế** của các nút cảm biến *(Paper, Phần 1, trang 1)*.

Kỹ thuật **phân cụm (clustering)** mang lại 3 lợi ích chính *(Paper, Phần 1, trang 1)*:
1. **Tổng hợp dữ liệu tại CH:** Loại bỏ dữ liệu dư thừa, giảm số lượng bản tin cần truyền.
2. **Đơn giản hóa định tuyến:** Chỉ các CH cần duy trì thông tin tuyến truyền cục bộ → tăng khả năng mở rộng mạng.
3. **Tiết kiệm băng thông:** Sensor chỉ giao tiếp với CH của mình, tránh trao đổi thông điệp dư thừa.

### 1.2. Vấn đề còn tồn tại trong các thuật toán trước

Bài báo xác định 2 thách thức lớn mà các thuật toán hiện có chưa giải quyết đồng thời:

- **Tiêu thụ năng lượng không đều:** Các thuật toán như LEACH (Heinzelman et al., 2002 — *[13]*) cho phép nút có năng lượng thấp trở thành CH → CH chết sớm, ảnh hưởng toàn mạng.
- **Không có cơ chế chịu lỗi:** DEBR (Ok et al., 2009 — *[12]*), MHRM (Chiang et al., 2007 — *[11]*) đều không xử lý được trường hợp CH hỏng đột ngột trong quá trình hoạt động.

---

## 2. Mô Hình Hệ Thống (System Models)

### 2.1. Mô hình mạng (Network Model)
*(Paper, Phần 3.1, trang 3)*

Giả thiết của bài báo:
- Tất cả nút cảm biến và gateway được **triển khai ngẫu nhiên** và **đứng yên** sau khi triển khai.
- Các nút **không có thông tin toàn cục** về mạng. Chúng chỉ biết thông tin cục bộ: mức năng lượng còn lại và khoảng cách tới các nút lân cận.
- Hoạt động mạng chia thành các **vòng (rounds)**. Trong mỗi vòng:
  - Sensor thu thập dữ liệu → gửi tới CH tương ứng.
  - CH tổng hợp dữ liệu → gửi về BS qua các CH lân cận (đa bước).
- Khoảng cách giữa các nút được tính dựa trên **cường độ tín hiệu nhận được (RSSI)** — không cần GPS *(Paper, Phần 3.1, trang 3-4, trích dẫn [12,21])*.
- Gateway dùng giao thức MAC CSMA/CA để giao tiếp với Base Station *(Paper, Phần 3.1, trích dẫn [22])*.

### 2.2. Mô hình năng lượng vô tuyến (Radio Energy Model)
*(Paper, Phần 3.2, trang 3)*

Bài báo sử dụng **mô hình vô tuyến bậc nhất (First Order Radio Model)** của Heinzelman et al. (2002 — *[13]*), kết hợp cả kênh truyền **Free-Space** và **Multi-Path Fading** tùy thuộc vào khoảng cách:

**Năng lượng để TRUYỀN một thông điệp $l$ bit qua khoảng cách $d$:**
$$E_{T}(l, d) = \begin{cases} l \cdot E_{elec} + l \cdot \varepsilon_{fs} \cdot d^2 & \text{nếu } d < d_0 \\ l \cdot E_{elec} + l \cdot \varepsilon_{mp} \cdot d^4 & \text{nếu } d \geq d_0 \end{cases} \quad \text{(Phương trình 3.1)}$$

**Năng lượng để NHẬN một thông điệp $l$ bit:**
$$E_{R}(l) = l \cdot E_{elec} \quad \text{(Phương trình 3.2)}$$

**Giải thích các tham số:**
- $E_{elec}$: Năng lượng tiêu thụ bởi mạch điện tử (mã hóa, điều chế, lọc tín hiệu)
- $\varepsilon_{fs}$: Hệ số khuếch đại kênh truyền Free-Space (khoảng cách ngắn, tỷ lệ $d^2$)
- $\varepsilon_{mp}$: Hệ số khuếch đại kênh truyền Multi-Path (khoảng cách xa, tỷ lệ $d^4$)
- $d_0$: Khoảng cách ngưỡng, tính bởi $d_0 = \sqrt{\varepsilon_{fs}/\varepsilon_{mp}}$

**Bảng thông số mô phỏng thực nghiệm** *(Paper, Bảng 1, trang 9)*:

| Tham số | Giá trị |
|---|---|
| Số nút sensor | 400–500 |
| Số gateway | 40–50 |
| Năng lượng ban đầu sensor | 2.0 J |
| Năng lượng ban đầu gateway | 10.0 J |
| Tầm phủ sensor ($R_S$) | 60 m |
| Tầm phủ gateway ($d_{max}$) | 100 m |
| $E_{elec}$ | 50 nJ/bit |
| $\varepsilon_{fs}$ | 10 pJ/bit/m² |
| $\varepsilon_{mp}$ | 0.0013 pJ/bit/m⁴ |
| $d_0$ | 30.0 m |
| $E_{DA}$ (tổng hợp dữ liệu) | 5 nJ/bit |
| Kích thước gói dữ liệu | 4000 bits |
| Kích thước gói điều khiển | 200 bits |
| Số vòng mô phỏng tối đa | 200 iterations |

### 2.3. Mô hình lỗi (Fault Model)
*(Paper, Phần 3.3, trang 3-4)*

Bài báo xem xét **lỗi vĩnh viễn (permanent failure)** của các Cluster Head do:
- Hỏng hóc phần cứng
- Cạn kiệt hoàn toàn năng lượng pin
- Đứt liên kết vô tuyến vĩnh viễn

Xác suất hỏng hóc tuân theo **phân phối Weibull** *(trích dẫn [23])* — một phân phối được sử dụng rộng rãi trong mô hình độ tin cậy linh kiện điện tử.

**Hàm mật độ xác suất (PDF):**
$$f(t) = \frac{\beta}{\gamma} \left(\frac{t}{\gamma}\right)^{\beta-1} e^{-\left(\frac{t}{\gamma}\right)^\beta} \quad \text{(Phương trình 3.3)}$$

**Hàm độ tin cậy (Reliability Function)** — xác suất thiết bị vẫn hoạt động tại thời điểm $t$:
$$R(t) = e^{-\left(\frac{t}{\gamma}\right)^\beta} \quad \text{(Phương trình 3.4)}$$

**Ý nghĩa tham số $\beta$ (tham số hình dạng):**
- $\beta = 1$: Tỷ lệ lỗi hằng số (hỏng ngẫu nhiên)
- $\beta > 1$: Tỷ lệ lỗi **tăng dần** theo thời gian (lão hóa linh kiện) ← **Trường hợp WSN**
- $\beta < 1$: Tỷ lệ lỗi giảm dần theo thời gian

> Trong thực nghiệm của bài báo: $\beta = 3$, $\gamma = 3200$ *(Paper, Phần 5.1, trang 9)*.

---

## 3. Ký Hiệu Và Định Nghĩa Cơ Bản
*(Paper, Phần 4, trang 4-5)*

| Ký hiệu | Định nghĩa |
|---|---|
| $S = \{s_1, s_2, \dots, s_n\}$ | Tập $n$ nút cảm biến |
| $\Omega = \{g_1, g_2, \dots, g_m\}$ | Tập $m$ gateway (Cluster Head) |
| $g_{m+1}$ | Base Station (BS), $n > m$ |
| $d_{max}$ | Tầm phủ truyền thông tối đa của gateway |
| $dis(s_i, s_j)$ | Khoảng cách Euclidean giữa $s_i$ và $s_j$ |
| $E_{Residual}(s_i)$ | Năng lượng còn lại của nút $s_i$ |
| $ComCH(s_i)$ | Tập gateway trong tầm phủ $R_S$ của cảm biến $s_i$ |
| $Neighbor(s_i)$ | Tập cảm biến trong tầm phủ $R_S$ của $s_i$ |
| $Com(g_i)$ | Tập gateway trong tầm phủ $d_{max}$ của gateway $g_i$ |
| $HCount(g_i)$ | Số bước nhảy từ $g_i$ về BS |
| $BackCH(g_i)$ | Tập gateway trong $Com(g_i)$ có $HCount$ **lớn hơn** $g_i$ |

**Định nghĩa chi tiết theo bài báo:**

$$ComCH(s_i) = \{g_j \mid dis(s_i, g_j) \leq R_S \wedge g_j \in \Omega\} \quad \text{(Phương trình 4.1)}$$

$$Neighbor(s_i) = \{s_j \mid dis(s_i, s_j) \leq R_S \wedge s_j \in S \setminus \{s_i\}\} \quad \text{(Phương trình 4.2)}$$

$$Com(g_i) = \{g_j \mid g_j \in \Omega \cup \{g_{m+1}\} \wedge dis(g_i, g_j) < d_{max}\} \quad \text{(Phương trình 4.3)}$$

$$HCount(g_i) = \begin{cases} 1 & \text{nếu next-hop là BS} \\ 1 + HCount(g_j) & \text{nếu next-hop là } g_j \end{cases} \quad \text{(Phương trình 4.4)}$$

$$BackCH(g_i) = \{g_k \mid g_k \in Com(g_i) \wedge HCount(g_i) < HCount(g_k)\} \quad \text{(Phương trình 4.5)}$$

> **Lưu ý quan trọng:** $BackCH(g_i)$ là tập các gateway có $HCount$ **LỚN HƠN** $HCount(g_i)$ — tức là các gateway đang ở phía sau $g_i$ (xa BS hơn $g_i$) và có thể cần dùng $g_i$ làm trạm chuyển tiếp. Đây là điểm thường bị hiểu sai.

**Phân loại nút cảm biến** *(Paper, Phần 4, trang 5)*:

- **Covered Node (nút được phủ):** Nút $s_i$ thuộc $COset$ nếu có ít nhất 1 gateway trong tầm $R_S$:
  $$s_i \in COset \Leftrightarrow \exists g_j \in ComCH(s_i) \quad \text{(Phương trình 4.6)}$$

- **Uncovered Node (nút không được phủ):** $s_i \in UnCOset \Leftrightarrow s_i \notin COset$ *(Phương trình 4.7)*

- **Backup Node / Backup Set:** Tập nút thuộc $COset$ trong tầm của $s_i \in UnCOset$:
  $$BackupSet(s_i) = \{s_j \mid s_j \in Neighbor(s_i) \wedge s_j \in COset\} \quad \text{(Phương trình 4.8)}$$

- **Alive Node:** Nút có năng lượng dư và có thể gửi dữ liệu tới CH (trực tiếp hoặc gián tiếp).
- **Inactive Node:** Nút có năng lượng dư nhưng **không thể giao tiếp với CH** do CH đã chết.

---

## 4. Thuật Toán DFCR — Nguyên Lý Hoạt Động Chi Tiết

```
[Bootstrapping] ──► [Setup Phase: Phân cụm] ──► [Steady-State Phase: Truyền dữ liệu]
                                                        ↕
                                              (Fault Recovery nếu CH chết)
```

### 4.1. Giai đoạn Bootstrapping (Khởi tạo)
*(Paper, Phần 4.1, trang 5-6)*

Đây là giai đoạn chạy **1 lần duy nhất** khi mạng mới được triển khai. Mục tiêu: Cho phép mỗi gateway biết số bước nhảy (hop count) tới BS.

**Quy trình:**
1. BS phát bản tin `HopPacket` với `counter = 1`.
2. Mỗi gateway nhận được gói tin:
   - Lưu giá trị `counter` làm `HCount` của mình.
   - Tăng `counter` lên 1.
   - Phát tiếp cho các gateway lân cận.
3. **Cơ chế chống lặp:** Nếu một gateway nhận `counter` **nhỏ hơn** giá trị đang lưu → cập nhật và phát tiếp. Nếu lớn hơn hoặc bằng → **bỏ qua** (tránh tạo vòng lặp vô hạn và truyền dữ liệu dư thừa).

**Kết quả:** Mỗi gateway $g_i$ biết $HCount(g_i)$ — số bước nhảy ngắn nhất về BS.

---

### 4.2. Thuật Toán Phân Cụm Phân Tán (Distributed Clustering Algorithm)
*(Paper, Phần 4.2, trang 6-7)*

#### Bước 1: Phân loại nút (COset / UnCOset)

Gateway quảng bá `HELLO message` chứa: `[gateway_ID, residual_energy, distance_to_BS]`.

- Cảm biến nhận ít nhất 1 `HELLO` → thuộc **COset**
- Cảm biến không nhận được → thuộc **UnCOset**

#### Bước 2: Nút $s_j \in COset$ chọn CH dựa trên Hàm Chi Phí

**Hàm chi phí CHCost** được xây dựng từ 3 tiêu chí *(Paper, Phần 4.2, trang 6-7)*:

**(1) Năng lượng còn lại của CH** *(Phương trình 4.10)*:
$$CHCost(g_i, s_j) \propto E_{Residual}(g_i)$$
→ CH có nhiều năng lượng hơn ưu tiên được chọn → kéo dài tuổi thọ mạng.

**(2) Khoảng cách từ sensor đến CH** *(Phương trình 4.11)*:
$$CHCost(g_i, s_j) \propto \frac{1}{dis(s_j, g_i)}$$
→ Sensor ưu tiên CH gần nhất → tiết kiệm năng lượng truyền từ sensor.

**(3) Khoảng cách từ CH đến BS** *(Phương trình 4.12)*:
$$CHCost(g_i, s_j) \propto \frac{1}{dis(g_i, g_{m+1})}$$
→ CH ở xa BS phải tiêu tốn nhiều năng lượng để chuyển tiếp → phân ít thành viên hơn để tránh quá tải.

**Kết hợp 3 tiêu chí** → Công thức CHCost hoàn chỉnh *(Phương trình 4.13)*:
$$\boxed{CHCost(g_i, s_j) = \frac{E_{Residual}(g_i)}{dis(s_j, g_i) \times dis(g_i, g_{m+1})}}$$

**Nút $s_j$ chọn CH có CHCost cao nhất** *(Phương trình 4.14)*:
$$g^* = \arg\max_{g_k \in ComCH(s_j)} CHCost(g_k, s_j)$$

Sau khi chọn CH, $s_j$ gửi `JOIN_REQ` tới CH được chọn bằng giao thức MAC CSMA/CA.

#### Bước 3: Xử lý nút $s_i \in UnCOset$ (không có CH trong tầm)

1. $s_i$ phát `HELP message`.
2. Các nút $s_j \in Neighbor(s_i) \cap COset$ phản hồi → tạo thành $BackupSet(s_i)$.
3. $s_i$ chọn nút chuyển tiếp từ $BackupSet(s_i)$ có **năng lượng dư lớn nhất** *(Phương trình 4.9)*:
$$s^* = \arg\max_{s_k \in BackupSet(s_i)} E_{Residual}(s_k)$$
4. $s_i$ gửi dữ liệu **qua $s^*$** tới CH của $s^*$ (truyền đa bước — multi-hop).

#### Sau khi phân cụm hoàn tất:
- CH thiết lập lịch **TDMA** cho các nút thành viên.
- TDMA đảm bảo: **không xảy ra xung đột**, mỗi sensor chỉ bật radio khi tới slot của mình → giảm tiêu thụ năng lượng đáng kể.

**Độ phức tạp** *(Paper, Bổ đề 4.1 và 4.2, trang 7)*:
- **Thời gian xử lý:** $O(n)$ — Bước reset BackupSet của UnCOset chiếm $O(n)$, tổng chạy $O(n)$
- **Số thông điệp trao đổi mỗi nút:** $O(1)$ — tối đa 2 thông điệp (HELP + JOIN_REQ)
- **Toàn mạng:** $O(n)$ thông điệp

---

### 4.3. Cơ Chế Chịu Lỗi Thời Gian Thực (Fault Tolerance)
*(Paper, Phần 4.2.1, trang 8)*

Trong **Steady-State Phase**, nếu CH bị hỏng đột ngột:

1. **Phát hiện lỗi:** Nút thành viên không nhận được ACK từ CH → phát hiện CH đã chết. Có thể xác nhận thêm từ các nút láng giềng trong cùng cụm *(trích dẫn [25])*.

2. **Nút thành viên phát `HELP message`** trong vùng lân cận.

3. **Các bên phản hồi:**
   - Gateway $g_k \in ComCH(s_i)$ còn sống phản hồi.
   - Sensor $s_j \in Neighbor(s_i)$ thuộc $COset$ phản hồi.

4. **Nút quyết định:**
   - Nhận được phản hồi từ **Gateway** → Chuyển sang $COset$, tính $CHCost$ chọn CH mới theo Phương trình 4.13.
   - Chỉ nhận phản hồi từ **Sensor** → Ở lại $UnCOset$, cập nhật $BackupSet$ và chọn nút chuyển tiếp theo Phương trình 4.9.

> **Điểm đột phá so với các thuật toán khác** *(Paper, trang 2-3)*:
> - **Không triển khai thừa gateway** dự phòng như Bari et al. (2012 — *[5]*)
> - **Không yêu cầu GPS** (khác với *[5,9,10]*)
> - **Không tái phân cụm toàn mạng (Re-clustering)** — chỉ xử lý cục bộ ở nhóm nút bị ảnh hưởng
> - **Hoạt động trong môi trường khắc nghiệt** với triển khai ngẫu nhiên

---

### 4.4. Thuật Toán Định Tuyến Phân Tán (Distributed Routing Algorithm)
*(Paper, Phần 4.3, trang 8-9)*

Sau khi phân cụm, mỗi gateway cần chọn **next-hop** để chuyển dữ liệu về BS theo hướng đa bước.

#### Nguyên tắc cốt lõi: Đảm bảo không lặp vòng (Loop-Free)
- Gateway $g_j$ **chỉ xét** các gateway $g_r$ thỏa mãn:
  - $g_r \in Com(g_j)$ (trong tầm truyền của $g_j$)
  - $HCount(g_j) > HCount(g_r)$ (gần BS hơn $g_j$)

#### Hàm chi phí định tuyến (Routing Cost Function)

Tham số $|BackCH(g_r)|$ đưa vào hàm để **cân bằng tải năng lượng**: Gateway bị nhiều gateway khác chọn làm trạm chuyển tiếp sẽ chịu tải cao hơn → cần giảm ưu tiên (chia cho $|BackCH(g_r)|$):

$$\boxed{Cost(g_j, g_r) = \frac{E_{Residual}(g_r)}{dis(g_j, g_r) \times dis(g_r, g_{m+1}) \times |BackCH(g_r)|}} \quad \text{(Phương trình 4.15)}$$

**Gateway $g_j$ chọn next-hop $g_k$ có $Cost$ cao nhất** *(Phương trình 4.16)*:
$$g_k = \arg\max_{\substack{g_r \in Com(g_j) \\ HCount(g_j) > HCount(g_r)}} Cost(g_j, g_r)$$

> *Lưu ý:* Gateway có $HCount = 1$ gửi dữ liệu **trực tiếp về BS**, không cần thực hiện thuật toán chọn next-hop.

#### Chứng minh đồ thị định tuyến phi chu trình (Loop-Free)
*(Paper, Bổ đề 4.4, trang 8)*

**Chứng minh phản chứng:** Giả sử tồn tại vòng lặp $g_a \to g_b \to g_c \to \cdots \to g_r \to g_a$.

Theo thuật toán, mỗi bước nhảy phải có $HCount$ nhỏ dần:
$$HCount(g_a) > HCount(g_b) > HCount(g_c) > \cdots > HCount(g_r)$$

Nhưng nếu tồn tại vòng thì $g_r \to g_a$ đòi hỏi $HCount(g_r) > HCount(g_a)$ — **mâu thuẫn** với chuỗi bất đẳng thức trên. Vậy không tồn tại vòng lặp. ∎

#### Chịu lỗi trong định tuyến
*(Paper, Nhận xét 4.1, trang 8)*

Nếu một CH không nhận được ACK từ next-hop → next-hop đã hỏng:
1. CH tự **tăng $HCount$ lên 1**.
2. Quảng bá thông tin $HCount$ mới cho các gateway lân cận cập nhật.
3. Tìm kiếm next-hop mới trong số các gateway có $HCount$ nhỏ hơn $HCount$ mới.
4. Nếu tìm được đường → mạng tiếp tục hoạt động bình thường.

**Độ phức tạp** *(Paper, Bổ đề 4.3, trang 8)*:
- **Không có lỗi:** $O(m)$ — so sánh tối đa $m-1$ gateway lân cận.
- **Có lỗi:** $O(m^2)$ — một gateway có thể tăng $HCount$ tối đa $m-1$ lần, mỗi lần mất $O(m)$.

---

## 5. So Sánh Với Các Thuật Toán Liên Quan
*(Paper, Phần 2, trang 2-3)*

| Thuật toán | Phân cụm | Định tuyến | Chịu lỗi CH | Cân bằng tải | Không cần GPS |
|---|:---:|:---:|:---:|:---:|:---:|
| LEACH *[13]* | ✓ | ✗ (single-hop) | ✗ | Trung bình | ✓ |
| LBCA *[6]* | ✓ | ✗ | ✗ | ✓ | ✗ |
| FTCA *[9]* | ✓ | ✗ | Có (hạn chế) | ✗ | ✗ |
| DEBR *[12]* | ✗ | ✓ | ✗ | ✓ | ✓ |
| MHRM *[11]* | ✗ | ✓ | ✗ | ✗ | ✓ |
| **DFCR** | **✓** | **✓** | **✓ (không re-cluster)** | **✓** | **✓** |

**Nhược điểm cụ thể của từng thuật toán:**
- **FTCA:** CH giao tiếp trực tiếp với BS (single-hop) → tiêu hao năng lượng lớn khi BS xa, CH chết sớm. Giả định mỗi sensor trong tầm ít nhất 2 CH → không thực tế với triển khai ngẫu nhiên.
- **DEBR:** Để cân bằng năng lượng, có thể chọn next-hop ở hướng ngược lại BS → gói tin đi lòng vòng, không đến được BS, lãng phí năng lượng.
- **MHRM:** Chọn CH xa nhất trong tầm truyền để giảm số bước nhảy → CH chết nhanh vì truyền khoảng cách xa tốn nhiều năng lượng.
- **LBCA:** Gán sensor cho CH xa hơn để cân bằng tải CH → sensor tiêu hao nhiều năng lượng truyền, chết nhanh → tăng số inactive sensor.

---

## 6. Kết Quả Thực Nghiệm (Tóm Tắt)
*(Paper, Phần 5, trang 9-13)*

### Hai kịch bản thực nghiệm:

| Kịch bản | Vùng | Vị trí BS | Sensor | Gateway | Đặc điểm |
|---|---|---|---|---|---|
| WSN#1 | 400×400 m² | (200, 200) — biên | 400 | 40 | Phân bố đều |
| WSN#2 | 500×500 m² | (500, 250) — biên | 500 | 50 | Có 2 vùng khuyết (chữ nhật 100×150 m² + tròn bán kính 80 m) |

### Kết quả: DFCR vượt trội trên tất cả 6 chỉ số đánh giá:

| Chỉ số đánh giá | So sánh | Nguyên nhân DFCR tốt hơn |
|---|---|---|
| Số Gateway chết | DFCR ít nhất | Cân bằng tải năng lượng qua hàm Cost(4.15) |
| Gói tin tới BS | DFCR nhiều nhất | Gateway sống lâu hơn → truyền được nhiều hơn |
| Tổng năng lượng tiêu thụ | Tương đương | DFCR truyền nhiều dữ liệu hơn với cùng lượng năng lượng |
| Năng lượng trung bình/gói | **DFCR thấp nhất** | Chọn đường truyền hiệu quả |
| Độ lệch chuẩn năng lượng CH | **DFCR thấp nhất** | Phân tải đều nhờ $|BackCH|$ trong công thức |
| Số sensor không hoạt động | **DFCR thấp nhất** | Xử lý UnCOset + Fault Recovery không để sensor bị cô lập |

---

## 7. Tài Liệu Tham Khảo Đầy Đủ
*(Trích từ References của bài báo gốc)*

- **[5]** Bari, A. et al. *Design of fault tolerant wireless sensor networks satisfying survivability and lifetime requirements.* Comput. Commun., 35(3): 320–333, 2012.
- **[6]** Low, C.P. et al. *Efficient load-balanced clustering algorithms for wireless sensor networks.* Comput. Commun., 31(4): 750–759, 2008.
- **[9]** Gupta, G., Younis, M. *Fault-tolerant clustering of wireless sensor networks.* Proc. IEEE WCNC, 3: 1579–1584, 2003.
- **[11]** Chiang, S.S. et al. *A minimum hop routing protocol for home security systems using wireless sensor networks.* IEEE Trans. Consum. Electron., 53(4): 1483–1489, 2007.
- **[12]** Ok, C.S. et al. *Distributed energy balanced routing for wireless sensor networks.* Comput. Ind. Eng., 57: 125–135, 2009.
- **[13]** Heinzelman, W., Chandrakasan, A., Balakrishnan, H. *Application specific protocol architecture for wireless microsensor networks.* IEEE Trans. Wireless Commun., 1(4): 660–670, 2002.
- **[21]** Xu, J. et al. *Distance measurement model based on RSSI in WSN.* Wireless Sensor Netw., 2: 606–611, 2010.
- **[22]** Baronti, P. et al. *Wireless sensor networks: a survey on the state of the art and the 802.15.4 and ZigBee standards.* Comput. Commun., 30: 1655–1695, 2007.
- **[23]** Lee, J.J. et al. *Aging analysis in large-scale wireless sensor networks.* Ad Hoc Netw., 6(7): 1117–1133, 2008.
- **[25]** Banerjee, I. et al. *Effective fault detection and routing scheme for wireless sensor networks.* Comput. Electr. Eng., 2013. DOI: 10.1016/j.compeleceng.2013.04.027.


```text
WSN-Clustering/
├── main.py
├── config/
│   ├── parameters.py          # E_elec, eps_fs, d0, R_S...
│   └── scenarios.py           # WSN#1 (400×400) và WSN#2 (500×500)
├── models/
│   ├── node.py                # Lớp cơ sở
│   ├── sensor_node.py         # COset/UnCOset, backup_set
│   ├── gateway.py             # hop_count, next_hop, BackCH
│   ├── base_station.py        # Singleton bất tử
│   └── cluster.py             # CH + members + TDMA
├── energy/
│   └── radio_model.py         # E_TX(3.1), E_RX(3.2), E_DA
├── algorithms/
│   ├── bootstrapping.py       # Phần 4.1: HopPacket → HCount
│   ├── clustering.py          # Phần 4.2: CHCost(4.13), BackupSet(4.9)
│   └── routing.py             # Phần 4.3: Cost(4.15), loop-free
├── fault_tolerance/
│   ├── fault_model.py         # Weibull(β=3, γ=3200)
│   └── recovery.py            # CH chết → HELP → tìm lại CH
├── simulation/
│   ├── network.py             # Triển khai ngẫu nhiên mạng
│   ├── round_runner.py        # 1 vòng = Setup + Steady-State + Fault
│   └── simulator.py           # Lặp N=200 vòng
├── metrics/
│   ├── collector.py           # Ghi số liệu mỗi vòng
│   └── evaluator.py           # 6 chỉ số đánh giá
├── visualization/
│   ├── network_plot.py        # Topology, cluster, tuyến truyền
│   └── metrics_plot.py        # So sánh DFCR vs LEACH/DEBR/MHRM
├── results/
│   ├── wsn1/
│   └── wsn2/
└── tests/
    ├── test_energy_model.py
    ├── test_clustering.py
    ├── test_routing.py
    └── test_fault_tolerance.py
```