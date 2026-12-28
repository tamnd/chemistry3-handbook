---
title: Năm mươi bảy dòng của một giấy chứng nhận
source: content/M1-polymer-chemistry/03-counting-chains/06-a-real-curve.md
source_hash: 9e278a2e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một đường cong thật {#sec:avg-real-curve}

Đây là trang mà 57 dòng trở thành của bạn. Bảng này được đo tại Cục Tiêu chuẩn Quốc gia Hoa Kỳ vào khoảng năm 1970, bằng một cột gel, cho một chai polyethylene mang tên SRM 1475 [@nbs1475] [@ross1972]. Đó là một bảng số đo. Không có gì trong đó là mô phỏng.

Một câu hỏi dẫn đường cho bạn: *bạn có lấy được hai con số của tờ nhãn ra từ đường cong không, và trong hai con số bạn tin con số nào hơn?*

Bạn cần giấy, một cái thước và một máy tính bỏ túi. Một bảng tính giúp cho bước 3. Bạn không cần polymer nào cả. Hoà tan polyethylene cho một phép đo như thế thì cần một dung môi hữu cơ nóng, và đó là việc của những người được đào tạo, trong một phòng thí nghiệm.

::: lab lab:avg-a-real-curve (Hai trung bình từ một đường cong) {kind=data data=srm-1475}

Trong mỗi cặp cột, cột trái là $\log M$, với $M$ tính bằng g/mol. Cột phải là phần trăm *khối lượng* nằm trong các mạch dưới $M$ ấy.

| log M | % ở dưới | log M | % ở dưới | log M | % ở dưới |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2,800 | 0,0 | 3,957 | 12,7 | 4,967 | 86,7 |
| 2,865 | 0,005 | 4,014 | 15,2 | 5,016 | 88,9 |
| 2,929 | 0,020 | 4,070 | 18,1 | 5,065 | 90,7 |
| 2,992 | 0,052 | 4,126 | 21,5 | 5,113 | 92,2 |
| 3,056 | 0,105 | 4,182 | 25,2 | 5,161 | 93,7 |
| 3,119 | 0,185 | 4,237 | 29,3 | 5,209 | 94,8 |
| 3,181 | 0,343 | 4,292 | 33,7 | 5,256 | 95,8 |
| 3,243 | 0,475 | 4,346 | 38,5 | 5,303 | 96,6 |
| 3,305 | 0,706 | 4,400 | 43,4 | 5,349 | 97,3 |
| 3,366 | 0,999 | 4,454 | 48,5 | 5,395 | 97,9 |
| 3,427 | 1,38 | 4,507 | 53,5 | 5,440 | 98,4 |
| 3,488 | 1,88 | 4,560 | 58,3 | 5,485 | 98,7 |
| 3,548 | 2,51 | 4,612 | 62,9 | 5,530 | 99,1 |
| 3,607 | 3,30 | 4,664 | 67,3 | 5,574 | 99,3 |
| 3,667 | 4,28 | 4,715 | 71,4 | 5,618 | 99,5 |
| 3,725 | 5,46 | 4,766 | 75,1 | 5,662 | 99,7 |
| 3,784 | 6,87 | 4,817 | 78,5 | 5,705 | 99,8 |
| 3,842 | 8,56 | 4,868 | 81,6 | 5,789 | 99,9 |
| 3,900 | 10,50 | 4,918 | 84,4 | 5,87 | 100,0 |

1. *Vẽ đoạn leo.* Vẽ đường cong lên các trục của @fig:avg-lab-axes. Nó dốc nhất ở đâu? Khối lượng mol nào ứng với chỗ ấy? Có trung bình nào của tờ nhãn ở đó không?
2. *Tám dải.* Cắt đường cong ở $\log M =$ 2,800; 3,427; 3,725; 4,014; 4,292; 4,560; 4,868; 5,161 và 5,87. Với mỗi dải hãy ghi phần khối lượng $w$, khối lượng mol $M$ ở giữa của $\log M$, rồi $w/M$ và $wM$. Cộng hai cột cuối. $M_\mathrm{n}$ và $M_\mathrm{w}$ là bao nhiêu?
3. *Mọi dải.* Làm vẫn như thế với toàn bộ 56 dải. (Bảng này có trong thư mục dữ liệu của sách, dưới dạng tệp cho bảng tính.) Bây giờ bạn còn cách tờ nhãn bao xa?
4. *Mép dải.* Lấy mép trên của mỗi dải thay cho chỗ giữa, rồi cộng lại.
5. *Chân đồi ngắn.* Bỏ mọi mạch dưới $\log M = 3{,}243$, rồi chia cho khối lượng còn lại. Mỗi trung bình dời đi bao nhiêu?
6. *Phán xét.* Trong hai con số của mình, bạn sẽ bênh vực con số nào trước một người mua? Viết hai câu.

:::

::: figure fig:avg-lab-axes {fig=m1-03-datalab-axes width=1}
Các trục cho bước 1. Ba điểm đầu và ba điểm cuối đã được vẽ sẵn cho bạn. Dữ liệu từ [@nbs1475].
:::

## So sánh {#sec:avg-real-curve-compare}

**Đoạn leo.** Bậc dốc nhất đi từ 4,400 đến 4,454, gần 26 700 g/mol, và bậc kế tiếp cũng dốc gần bằng. Không trung bình nào ở đó. Trung bình số nằm bên trái, trung bình khối nằm bên phải.

**Tám dải.** Bảng của bạn nên trông giống bảng của @fig:avg-eight-strips. Các tổng cho $M_\mathrm{n} = 15\,900$ g/mol và $M_\mathrm{w} = 55\,300$ g/mol. Con số thứ nhất thấp hơn tờ nhãn 13 phần trăm và con số thứ hai cao hơn 4 phần trăm. Nếu các tổng của bạn khác ở chữ số thứ ba thì đó là do làm tròn, và không sao cả.

**Mọi dải.** Bây giờ bạn có 16 800 và 50 000 g/mol. Chúng thấp hơn tờ nhãn 8 và 6 phần trăm. Vậy là trung bình khối *tệ đi*? Không. Với tám dải nó quá cao vì dải cuối quá rộng, và nó đến gần tờ nhãn nhờ may. Hai sai số có thể bắt tay nhau. Với 56 dải, sai số của các dải rộng đã hết, và cái còn lại là chuyện khác.

**Mép dải.** Với mép trên bạn được 17 900 và 53 000 g/mol. Chúng thấp hơn tờ nhãn 2 phần trăm và 0,2 phần trăm. Các tác giả in ra 17 900 và 52 900 cho tổng lấy trên bảng của chính họ. Vậy việc chọn chỗ giữa hay chọn mép đáng giá bằng cả khoảng cách. Chọn đằng nào cũng không có tội. Nhưng bạn phải nói mình đã chọn đằng nào.

**Chân đồi ngắn.** Bạn đã vứt đi chưa đến nửa phần trăm khối lượng. Trung bình số nhảy từ 16 800 lên 17 800. Trung bình khối đi từ 50 000 lên 50 200, và chẳng ai nhận ra.

**Phán xét.** Ở đây phần lớn mọi người bênh vực trung bình khối. Gel tìm được gần đúng con số của ánh sáng, và chân đồi không làm hại được nó. Nhưng điều này chỉ đúng cho đường cong *này*. Một chút bụi gồm các mạch khổng lồ sẽ làm hại trung bình khối mà không làm hại trung bình kia. Chúng tôi sẽ viết: "$M_\mathrm{w}$ khoảng 50 000 đến 53 000 g/mol, và $M_\mathrm{n}$ khoảng 17 000 đến 18 000 g/mol. Cả hai lấy từ đường cong gel. Con số thứ hai tuỳ vào chỗ mà đường cong bị cắt ở đầu ngắn."

**Điều còn để ngỏ.** Các khối lượng mol trên trục đến từ phép hiệu chuẩn, và chỉ với cái bảng thì không ai kiểm tra được điều này. Nếu phép hiệu chuẩn sai 5 phần trăm, thì các tổng của bạn sai 5 phần trăm, và mọi sự cẩn thận của bạn với các dải không hề nhận ra.

## Thay đổi một điều {#sec:avg-real-curve-change}

Giả sử cái chai đã đứng dưới nắng vài năm. Giả sử mỗi mạch trên $\log M = 5{,}161$ đứt một lần, đứt ngay chính giữa, và không có gì khác xảy ra. Hãy lấy bảng tám dải của bạn. Những số nào thay đổi? Hãy đoán trước: trung bình nào sẽ nhận ra?

Hãy tính trước khi đọc tiếp. Chỉ dải cuối thay đổi. Khối lượng của nó vẫn là 6,3 phần trăm, còn khối lượng mol của nó giảm một nửa, từ 328 000 xuống 164 000 g/mol. Vậy $wM$ của nó giảm từ 20 600 xuống 10 300, và $M_\mathrm{w}$ giảm từ 55 300 xuống 45 000 g/mol, gần một phần năm. Trung bình số đi từ 15 950 đến 15 900, và không ai đo được điều đó. Những mạch này ít đến nỗi dù có gấp đôi chúng cũng chẳng là gì trong phép đếm. Một phương pháp đếm mạch sẽ nói rằng cái chai vẫn tốt như mới.
