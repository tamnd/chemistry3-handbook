---
title: Một áp suất từ hai bảng
source: content/F1-mathematics-for-chemists/06-many-variables/07-a-pressure-from-two-tables.md
source_hash: 2d800406
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này, một máy tính bỏ túi và bốn mươi phút. Không phải đổ đầy chai nào, cũng không phải đun nóng thứ gì. Ở @sec:var-bottle-test ta đã nói rằng mười bước nhỏ đưa bạn từ 25 đến 35 °C và cho 68 bar. Bây giờ bạn tự đi tiếp đến 65 °C, và bạn sẽ tìm ra phương pháp lạc đường ở đâu và vì sao.

## Đoán trước đã {#sec:var-lab-guess}

Cái chai đầy có áp suất 1 bar ở 25 °C và 70 bar ở 35 °C. Ở 65 °C thì bao nhiêu? Hãy viết ra một con số. Sau đó hãy viết xem bạn nghĩ kết quả tính sắp tới sẽ cao quá hay thấp quá.

::: lab lab:var-water (Dự đoán áp suất trong một thể tích nước kín) {kind=data data=nist-water}

**Các con số.** Bảng thứ nhất có khối lượng riêng của nước ở 1 bar, được làm nóng trong cốc hở. Bảng thứ hai có khối lượng riêng ở 25 °C khi bị nén. Không hàng nào giữ thể tích không đổi.

| $t$ (°C) | khối lượng riêng (kg/m³) | $t$ (°C) | khối lượng riêng (kg/m³) | $t$ (°C) | khối lượng riêng (kg/m³) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 25 | 997,047 | 40 | 992,216 | 55 | 985,693 |
| 30 | 995,649 | 45 | 990,212 | 60 | 983,195 |
| 35 | 994,033 | 50 | 988,035 | 65 | 980,550 |

| $p$ (bar) | khối lượng riêng (kg/m³) | $p$ (bar) | khối lượng riêng (kg/m³) |
| ---: | ---: | ---: | ---: |
| 1 | 997,0470 | 91 | 1001,069 |
| 11 | 997,4977 | 101 | 1001,511 |

Đây không phải là các số đo. Trang của NIST tính chúng từ một phương trình đã được khớp với các phép đo của nhiều phòng thí nghiệm [@nistfluid2026].

**Việc của bạn.**

1. **Hệ số nén.** Lấy hai hàng đầu của bảng thứ hai. Cứ mỗi bar, khối lượng riêng tăng thêm mấy phần của chính nó? Hãy chia cho trung bình của hai khối lượng riêng. Đó là $\kappa_T$.
2. **Các phần.** Đi dọc xuống bảng thứ nhất. Với mỗi bước 5 K, hãy chia độ giảm của khối lượng riêng cho trung bình của hai khối lượng riêng. Bạn được tám phần. Mỗi phần là $\alpha_V\,\Delta T$ của bước ấy.
3. **Các áp suất.** Chia mỗi phần cho $\kappa_T$. Đó là độ tăng của áp suất trong bước ấy. Hãy cộng dồn chúng từ 1 bar, và ghi áp suất ở 30, 35 và cứ thế cho đến 65 °C.
4. **Một lần thử ngay bên trong.** Ở 35 °C bạn phải có 68 bar. Nếu không, hãy tìm chỗ nhầm trước khi đi tiếp.
5. **Hệ số nén thứ hai.** Hãy tính $\kappa_T$ cả từ hai hàng cuối của bảng thứ hai. Nó ứng với 96 bar, điểm giữa của bước ấy, còn hệ số đầu ứng với 6 bar. Cứ mỗi bar nó giảm bao nhiêu?
6. **Một lần nữa.** Các áp suất của bạn chạy từ 1 bar đến khoảng 370, nên trung bình gần 190 bar. Hãy kéo dài đường thẳng của bước 5 đến 190 bar. Chia tổng của tám phần cho $\kappa_T$ mới này, rồi cộng 1 bar.
7. **Bản đồ.** Hãy vẽ một bản đồ với nhiệt độ theo chiều ngang và áp suất theo chiều đứng. Đánh dấu chỗ của mọi con số bạn đã dùng. Sau đó vẽ đường đi của cái chai. Điểm cuối của nó cách con số gần nhất của bạn bao xa?

:::

Hãy dừng ở đây cho đến khi trang giấy của bạn đầy.

## So sánh {#sec:var-lab-compare}

**Từng bước một.** Hai hàng đầu cho $\kappa_T = \qty{4.52e-5}{bar^{-1}}$. Bảng dưới đây đặt các phần và các tổng của bạn bên cạnh những áp suất mà NIST cho một thể tích kín. Chúng dành cho nước được giữ ở 997,048 kg/m³.

| $t$ (°C) | phần của bước ($10^{-3}$) | tổng của bạn (bar) | thể tích kín (bar) |
| ---: | ---: | ---: | ---: |
| 30 | 1,40 | 32 | 32 |
| 35 | 1,62 | 68 | 70 |
| 40 | 1,83 | 108 | 112 |
| 45 | 2,02 | 153 | 160 |
| 50 | 2,20 | 202 | 212 |
| 55 | 2,37 | 254 | 269 |
| 60 | 2,54 | 311 | 330 |
| 65 | 2,69 | 370 | 394 |

Như thế không tồi, khi cả hai bảng chẳng biết gì về một cái chai kín. Ở 65 °C bạn thiếu 24 bar trong 394, tức là 6 phần trăm. Đường thẳng của @fig:var-isochore thiếu đến 165. Nhưng sai số này có quy luật. Nó luôn lệch về một phía, và nó lớn dần. Một sai số như vậy không phải là nhiễu. Nó cho bạn biết rằng có thứ gì đó trong phép tính không đúng như bạn đã giả định.

**Kẻ bị nghi ngờ.** Bạn đã dùng một $\kappa_T$ cho cả đường đi, là của nước ở 6 bar. Bảng thứ hai nói rằng nó không giữ nguyên. Ở 96 bar nó là $\qty{4.41e-5}{bar^{-1}}$. Nước đã bị nén thì khó nén thêm hơn, giống như một tấm nệm. @fig:var-kappa-from-table có cả mười bước của bảng đầy đủ. Chúng nằm trên một đường thẳng, giảm \qty{0.012e-5}{bar^{-1}} cứ mỗi 10 bar.

::: figure fig:var-kappa-from-table {fig=f1-06-kappa-from-table width=0.8}
Hệ số nén của nước ở 25 °C. Quá 101 bar, ở đây ta không có số nào, và đường nét đứt chỉ là phỏng đoán rằng nó tiếp tục giảm đều.
:::

Ở 190 bar, đường thẳng cho $\qty{4.30e-5}{bar^{-1}}$. Tám phần cộng lại được 0,01668, nên áp suất ở 65 °C là
$$ \qty{1}{bar} + \frac{\qty{0.01668}{}}{\qty{4.30e-5}{bar^{-1}}} = \qty{389}{bar}. $$
Bây giờ chỉ thiếu 5 bar chứ không phải 24. Nếu sửa như vậy trong từng bước, bạn được đường cong phía trên trong @fig:var-prediction.

::: figure fig:var-prediction {fig=f1-06-prediction width=0.8}
Hai dự đoán nằm thấp hơn bảng bao nhiêu. Với một hệ số nén duy nhất, khoảng thiếu lớn dần đến 24 bar. Với hệ số nén giảm theo áp suất, nó chỉ vào khoảng 6 bar hoặc ít hơn.
:::

**Cái còn thiếu.** Hãy nhìn bản đồ của bạn, và so nó với @fig:var-lab-map. Mọi con số của bạn đều nằm trên hai cạnh. Bảng thứ nhất biết nước ấm, nhưng chỉ ở 1 bar. Bảng thứ hai biết nước bị nén, nhưng chỉ ở 25 °C. Cái chai rời cả hai cạnh ngay lập tức và đi băng qua phần giữa, nơi nước vừa ấm *vừa* bị nén. Ở đó $\kappa_T$ có giá trị ứng với nhiệt độ ở đó, còn $\alpha_V$ có giá trị ứng với áp suất ở đó. Bạn không có giá trị nào trong hai giá trị ấy, nên vài bar cuối cùng không thể lấy từ hai bảng này.

::: figure fig:var-lab-map {fig=f1-06-lab-map width=0.8}
Chỗ của các con số trong bảng và đường đi của cái chai. Tím: giữ áp suất. Xanh lá: giữ nhiệt độ. Nâu đỏ: giữ thể tích.
:::

Cả chương nằm gọn trên một bản đồ này. Hai cạnh là hai độ dốc, mỗi độ dốc có một thứ được giữ. Biến thiên toàn phần nối chúng lại và cho độ dốc thứ ba, mà chưa ai đo. Nó chính xác với một bước nhỏ từ góc. Với một đường dài, bạn phải mang các độ dốc theo mình và sửa chúng trên đường đi.

## Nếu bạn muốn thêm {#sec:var-lab-more}

Giả sử cái chai được đổ đầy đến giọt cuối cùng ở 1 °C rồi đóng kín. Khối lượng riêng của nước ở 1 atm là 999,9018 kg/m³ ở 1 °C và 999,9749 ở 4 °C, còn giá trị 999,9018 trở lại khi nhiệt độ hơn 7 °C một chút [@nistfluid2026]. Điều gì xảy ra bên trong khi nước ấm lên từ 1 đến 4 °C? Và khi nào áp suất bắt đầu tăng? (Trước hết hãy hỏi xem nước cần nhiều chỗ hơn hay ít chỗ hơn.)
