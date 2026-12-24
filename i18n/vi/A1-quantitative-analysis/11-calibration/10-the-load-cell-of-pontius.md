---
title: Cảm biến lực của Pontius
source: content/A1-quantitative-analysis/11-calibration/10-the-load-cell-of-pontius.md
source_hash: f7ff62f2
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bốn mươi con số và một hình cung {#sec:cal-cell-question}

Ở @sec:cal-arch bạn đã thấy hình cung của cảm biến lực của Pontius, làm sẵn rồi. Bây giờ bạn tự mình bỏ đường thẳng ra. *Một người với một cây bút chì và một cái máy tính bỏ túi có tìm được một lỗi nhỏ hơn bề dày của nét bút trên giấy không?*

Các tải tăng từng bước 150 000 đơn vị, nên bạn đếm được chúng: tải $k = 1$ là 150 000, tải $k = 20$ là 3 000 000. Mỗi tải được đặt lên hai lần [@nistloadcell2012]. Bảng cho trung bình của hai số chỉ.

::: lab lab:cal-pontius (Bỏ đường thẳng ra) {kind=data data=pontius}

Bạn cần giấy kẻ ô, một cây bút chì, một cái thước và một máy tính bỏ túi. Bài này mất chừng một giờ. Không phải nhấc vật gì nặng.

| $k$ | số chỉ trung bình $y$ | phần còn lại, $\times 10^{-3}$ | $q$ |
| --: | --: | --: | --: |
| 1 | 0,11036 | | 57 |
| 2 | 0,21987 | | 39 |
| 3 | 0,32944 | $-1{,}66$ | 23 |
| 4 | 0,43892 | $-0{,}49$ | 9 |
| 5 | 0,54801 | $0{,}28$ | $-3$ |
| 6 | 0,65716 | $1{,}12$ | $-13$ |
| 7 | 0,76579 | $1{,}43$ | $-21$ |
| 8 | 0,87480 | $2{,}13$ | $-27$ |
| 9 | 0,98296 | $1{,}97$ | $-31$ |
| 10 | 1,09148 | | $-33$ |
| 11 | 1,20003 | $2{,}41$ | $-33$ |
| 12 | 1,30820 | $2{,}27$ | $-31$ |
| 13 | 1,41606 | $1{,}81$ | $-27$ |
| 14 | 1,52404 | $1{,}48$ | $-21$ |
| 15 | 1,63176 | $0{,}88$ | $-13$ |
| 16 | 1,73956 | $0{,}37$ | $-3$ |
| 17 | 1,84671 | $-0{,}80$ | 9 |
| 18 | 1,95418 | $-1{,}64$ | 23 |
| 19 | 2,06152 | $-2{,}62$ | 39 |
| 20 | 2,16836 | | 57 |

1. **Không thấy gì.** Vẽ các điểm $k$ = 1, 5, 10, 15 và 20 như trong @fig:cal-data-pontius và kẻ một đường thẳng bằng thước. Điểm nào nằm lệch khỏi đường thẳng?
2. **Đường tốt nhất.** Các tổng của hai mươi hàng là $\sum k = 210$, $\sum k^2 = 2870$, $\sum y = 22{,}86921$ và $\sum k y = 312{,}1563$. Hãy tìm độ dốc và hằng số:
$$ b = \frac{\sum k y - \frac{1}{20}\sum k \sum y}{\sum k^2 - \frac{1}{20}\left(\sum k\right)^2} , \qquad a = \frac{\sum y - b \sum k}{20} . $$ {#eq:cal-hand-line}
Giữ lại mọi chữ số. Bạn đang đi tìm chữ số thứ ba sau dấu phẩy, và nó là hiệu của hai con số gần như bằng nhau.
3. **Bỏ nó ra.** Tính bốn phần dư còn thiếu, $y - a - bk$, và vẽ cả hai mươi.
4. **Có phải là nhiễu không?** Tải thứ nhất cho hai số chỉ 0,11019 và 0,11052, tải thứ mười cho 1,09146 và 1,09150, và tải thứ hai mươi cho 2,16844 và 2,16829. Hãy so các hiệu của chúng với hình cung của bạn.
5. **Bỏ bình phương ra.** Cột $q$ là hình dạng của một hình cung thuần tuý, $q = (k - 10{,}5)^2 - 33{,}25$. Tổng của nó bằng 0, và trong nó không có chút gì của một đường thẳng. Trong các phần dư $r$ có bao nhiêu $q$? Hãy tính $g = \sum q r / \sum q^2$. Tổng ở dưới là 17 556, và tổng ở trên là $-1{,}249$ nếu $r$ tính theo đơn vị của $y$.
6. **Bây giờ còn lại gì?** Tính $r - g q$ cho $k$ = 1, 5, 10, 15 và 20.

:::

::: figure fig:cal-data-pontius {fig=a1-11-data-lab-pontius width=1}
Hai tờ giấy của bạn. Bên trái là năm điểm cho cái thước. Bên phải là các trục còn trống cho phần còn lại, với một thang chia mịn gấp 200 lần. Ba điểm đầu tiên của hình cung đã nằm đúng chỗ. Số liệu từ [@nistloadcell2012].
:::

## So sánh {#sec:cal-cell-compare}

**Đường thẳng.** $b = 0{,}1083152$ và $a = 0{,}006151$. Một bước của $k$ là 0,15 triệu đơn vị, nên độ dốc là $0{,}1083152/0{,}15 = 0{,}72210$ cho một triệu, như ở @ex:cal-pontius.

**Bốn phần dư** là $-4{,}11$; $-2{,}91$; $2{,}18$ và $-4{,}09$, tất cả tính bằng phần nghìn. Trên tờ giấy thứ nhất, với 10 cm cho cả chiều cao, phần dư lớn nhất là 0,2 mm. Nét bút chì của bạn rộng hơn thế. Trên tờ giấy thứ hai nó là một hình cung mà không ai bỏ sót được.

**Nhiễu.** Các cặp chênh nhau 0,33; 0,04 và 0,15 phần nghìn. Hình cung cao gấp hơn mười lần thế.

**Bình phương.** $g = -1{,}249/17\,556 = -7{,}114 \times 10^{-5}$ cho một bước của $k$. Tính theo triệu đơn vị thì nó là $-7{,}114 \times 10^{-5}/0{,}15^2 = -0{,}003162$, con số đứng trước $L^2$ ở @ex:cal-pontius.

Phần còn lại ở năm chỗ ấy là $-0{,}05$; $0{,}07$; $-0{,}17$; $-0{,}04$ và $-0{,}04$ phần nghìn. Nó nhỏ như nhiễu và không có hình dạng gì. Bạn đã xong, và một số hạng có $k^3$ thì chỉ chạy theo nhiễu mà thôi.

Viện công bố những giá trị được chứng nhận cho bộ số liệu này, để người ta thử các chương trình máy tính của mình. Một chương trình cho chúng tôi 0,00067357 cho hằng số, 0,732059 cho một triệu đơn vị và $-0{,}00316082$ cho bình phương, và chúng khớp với những giá trị được chứng nhận [@nistloadcell2012].

## Thay đổi một điều {#sec:cal-cell-change}

- Chỉ lấy bảy tải đầu tiên và nhìn cột phần dư. Chúng nằm trên một hình cung, hay gần như trên một đường thẳng của riêng chúng? Điều này nói gì về một lần hiệu chuẩn chỉ đi đến $k = 7$? Để đối chiếu: chúng tăng gần như đều đặn từ $-4{,}11$ đến $1{,}43$, nên một đường thẳng mới qua bảy điểm này lấy đi phần lớn của chúng.
- Pontius đặt các tải lên theo thứ tự tăng dần, hai lần. Cứ cho là trong mỗi lượt cảm biến nóng dần lên và cho số chỉ ngày càng cao hơn một chút. Bạn có tìm ra được điều đó trong bốn mươi điểm không? Bạn sẽ thay đổi gì trong kế hoạch?
