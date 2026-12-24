---
title: Các bảng để dùng khi làm việc
source: content/F3-measurement-and-statistics-for-chemists/99-back/02-f3-tables.md
source_hash: ddb16a12
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đánh dấu trang này. Ở đây có năm bảng mà bạn sẽ tra đi tra lại, và ở cuối là đường đi từ câu hỏi của bạn đến đúng dụng cụ. Mọi bảng ở đây do một chương trình nhỏ tính ra. Với mỗi bảng trong ba bảng dài, chúng tôi đã so ít nhất năm giá trị với một bảng in, và bài viết bên cạnh cho biết đó là bảng nào.

## Các hình của điều chưa biết

Bạn chỉ biết rằng một giá trị nằm giữa hai giới hạn. Vậy bạn viết xuống độ không đảm bảo đo chuẩn nào? Điều đó tuỳ vào hình mà bạn tin. @fig:f3-shapes có ba hình hay gặp, và $a$ luôn là nửa khoảng cách giữa hai giới hạn.

::: figure fig:f3-shapes {fig=f3-99-shapes width=1.0}
Ba hình, và một độ không đảm bảo đo chuẩn của mỗi hình. Số phần trăm cho biết bao nhiêu phần của hình nằm cách điểm giữa không quá một $u$. Vậy khoảng ± $u$ chứa giá trị trong 58 đến 68 trên 100 trường hợp. Chọn hình nào thì kết quả cũng ít thay đổi hơn bạn tưởng.
:::

| Điều bạn biết | Hình | $u$ | Đọc ở |
| :------------------------------ | :-------------- | :----------------- | :------------ |
| hai giới hạn và không gì khác | hình phẳng | $a/\sqrt{3} = 0{,}58\,a$ | @sec:bud-flat |
| một số hiện có bước $d$ | hình phẳng, $a = d/2$ | $d/\sqrt{12} = 0{,}29\,d$ | @sec:val-one-number-for-the-step |
| hiệu của hai số hiện như thế | hình tam giác, $a = d$ | $d/\sqrt{6} = 0{,}41\,d$ | @sec:bud-triangle |
| hai giới hạn, và ở giữa dễ xảy ra hơn | hình tam giác | $a/\sqrt{6} = 0{,}41\,a$ | @sec:bud-triangle |
| đúng giới hạn này hoặc đúng giới hạn kia | hai gai | $a$ | @sec:bud-two-spikes |
| $N$ số đọc của chính bạn | một đám đông | $s/\sqrt{N}$ | @sec:the-mean-of-many |
| "± $U$, $k = 2$" trên một giấy chứng nhận | gần như hình chuông | $U/2$ | @sec:rep-back-to-u |

## Hệ số của Student cho 95 phần trăm

Khoảng $\bar{x} \pm t_{95}\,s/\sqrt{N}$ chứa trung bình thật trong 95 trên 100 trường hợp (@law:rep-few-readings). Hãy tìm hàng theo số khoảng cách tự do $\nu$. Với một trung bình, đó là $N - 1$. Với hai nhóm số đọc, đó là $N_1 + N_2 - 2$, và với độ dốc của một đường thẳng, đó là $N - 2$.

| $\nu$ | $t_{95}$ | $\nu$ | $t_{95}$ | $\nu$ | $t_{95}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 12,7 | 11 | 2,20 | 21 | 2,08 |
| 2 | 4,30 | 12 | 2,18 | 22 | 2,07 |
| 3 | 3,18 | 13 | 2,16 | 23 | 2,07 |
| 4 | 2,78 | 14 | 2,14 | 24 | 2,06 |
| 5 | 2,57 | 15 | 2,13 | 25 | 2,06 |
| 6 | 2,45 | 16 | 2,12 | 26 | 2,06 |
| 7 | 2,36 | 17 | 2,11 | 27 | 2,05 |
| 8 | 2,31 | 18 | 2,10 | 28 | 2,05 |
| 9 | 2,26 | 19 | 2,09 | 29 | 2,05 |
| 10 | 2,23 | 20 | 2,09 | 30 | 2,04 |

Với $\nu$ = 40, hệ số là 2,02; với 60 là 2,00; với 120 là 1,98; và với một $u$ đã biết là 1,96. Các con số này hợp với Bảng A-4 trong sổ tay của National Bureau of Standards [@natrella1963].

Ba hàng đầu là một lời cảnh báo. Với hai số đọc, bạn phải trả một hệ số 12,7. Thêm một số đọc nữa thì nó xuống còn 4,3, và không giờ nào khác trong phòng thí nghiệm đáng giá bằng giờ ấy.

## Số đọc xa nhất được phép nằm xa đến đâu?

Bảng này dành cho phép thử Grubbs (@sec:odd-grubbs-test). Hãy lấy khoảng cách từ số đọc xa nhất đến trung bình, rồi chia cho $s$. Nếu con số $G$ ấy lớn hơn giới hạn thì một bộ số đọc tốt chỉ cho thấy nó trong chưa đến 5 trên 100 trường hợp. Cột thứ ba là cái trần $(N-1)/\sqrt{N}$, và không số đọc nào nằm xa hơn thế được (@sec:odd-ceiling).

| $N$ | giới hạn | trần | $N$ | giới hạn | trần | $N$ | giới hạn | trần |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1,15 | 1,15 | 13 | 2,46 | 3,33 | 23 | 2,78 | 4,59 |
| 4 | 1,48 | 1,50 | 14 | 2,51 | 3,47 | 24 | 2,80 | 4,69 |
| 5 | 1,72 | 1,79 | 15 | 2,55 | 3,61 | 25 | 2,82 | 4,80 |
| 6 | 1,89 | 2,04 | 16 | 2,59 | 3,75 | 26 | 2,84 | 4,90 |
| 7 | 2,02 | 2,27 | 17 | 2,62 | 3,88 | 27 | 2,86 | 5,00 |
| 8 | 2,13 | 2,47 | 18 | 2,65 | 4,01 | 28 | 2,88 | 5,10 |
| 9 | 2,22 | 2,67 | 19 | 2,68 | 4,13 | 29 | 2,89 | 5,20 |
| 10 | 2,29 | 2,85 | 20 | 2,71 | 4,25 | 30 | 2,91 | 5,29 |
| 11 | 2,35 | 3,02 | 21 | 2,73 | 4,36 |  |  |  |
| 12 | 2,41 | 3,18 | 22 | 2,76 | 4,48 |  |  |  |

Với ba số đọc, giới hạn và cái trần giống nhau đến hai chữ số thập phân. Vì vậy ở đó phép thử gần như không nói được gì. Các giới hạn này dành cho cả hai phía, cao và thấp. Bảng cho một phía có các số nhỏ hơn, và bạn chỉ được dùng nó nếu đã chọn phía trước khi thấy số liệu. Các con số của chúng tôi hợp với Bảng I trong một báo cáo của Grubbs, ở cột để lại 2,5 phần trăm mỗi phía [@grubbs1974].

## Dưới hình chuông

Bảng này dành cho một giá trị theo hình chuông (@mod:sca-bell) và nằm cách điểm giữa $z$ độ lệch chuẩn:

| $z$ | bên trong ± $z$, phần trăm | bên ngoài, phần trăm | bên ngoài: một trong |
| ---: | ---: | ---: | ---: |
| 0,5 | 38,3 | 61,7 | 1,6 |
| 1 | 68,3 | 31,7 | 3,2 |
| 1,5 | 86,6 | 13,4 | 7,5 |
| 1,96 | 95,0 | 5,0 | 20 |
| 2 | 95,45 | 4,55 | 22 |
| 2,5 | 98,76 | 1,24 | 81 |
| 3 | 99,73 | 0,27 | 370 |
| 3,5 | 99,953 | 0,047 | 2149 |
| 4 | 99,9937 | 0,0063 | 15 787 |

Đến $z = 3$, các tỉ lệ này hợp với Bảng A-1 trong cùng cuốn sổ tay ấy [@natrella1963]. Bảng in dừng ở 3,49, nên hai hàng cuối chỉ là số tính ra. Các hàng cuối là lời hứa của mô hình, không phải của cái cân bạn dùng. Đám đông có thật có nhiều số đọc nằm xa hơn hình chuông, vì thỉnh thoảng lại có việc gì đó bị hỏng.

## Các kí hiệu của tập sách

| Kí hiệu | Nghĩa | Lần đầu ở |
| :----------- | :--------------------------------------------- | :------- |
| $x$, $x_i$ | một số đọc; số đọc thứ $i$ | Chương 1 |
| $d$ | bước của một cái cân hay thang đo | Chương 1 |
| $u$, $u(x)$ | độ không đảm bảo đo chuẩn | Chương 1 |
| $N$ | số lượng số đọc hoặc số điểm | Chương 3 |
| $\bar{x}$ | trung bình của các số đọc | Chương 3 |
| $s$ | độ lệch chuẩn của các số đọc | Chương 3 |
| $b$ | độ chệch | Chương 4 |
| $a$ | nửa khoảng cách giữa hai giới hạn | Chương 5 |
| $u(x)/x$ | độ không đảm bảo đo chuẩn tương đối | Chương 6 |
| $k$ | hệ số phủ | Chương 7 |
| $U = k\,u$ | độ không đảm bảo đo mở rộng | Chương 7 |
| $\nu$ | bậc tự do, tức là số khoảng cách tự do | Chương 7 |
| $t_{95}(\nu)$ | hệ số của Student cho 95 phần trăm | Chương 7 |
| $t$ | một chênh lệch chia cho độ không đảm bảo của nó | Chương 8 |
| $P$ | khả năng có một chênh lệch lớn như thế này hoặc lớn hơn, khi không có khác biệt thật | Chương 8 |
| $A$, $B$ | hằng số và độ dốc của đường thẳng $y = A + Bx$ | Chương 9 |
| $d_i$ | phần dư của điểm $i$ | Chương 9 |
| $r^2$ | hệ số xác định | Chương 9 |
| MAD | độ lệch tuyệt đối trung vị | Chương 10 |
| $G$ | khoảng cách của số đọc xa nhất, tính theo $s$ | Chương 10 |
| $s_\mathrm{r}$, $s_\mathrm{L}$, $s_\mathrm{R}$ | độ phân tán trong một phòng thí nghiệm, giữa các phòng, và cả hai gộp lại | Chương 11 |
| $z$ | điểm số của một phòng thí nghiệm | Chương 11 |
| $\chi^2$ | tổng bình phương của các khoảng cách, tính theo $u$ | Chương 11 |
| $R_\mathrm{B}$ | tỉ số Birge | Chương 11 |
| $\delta$ | delta đồng vị | Chương 12 |
| $A_\mathrm{r}$ | nguyên tử khối, của một mẫu hoặc lấy từ bảng | Chương 12 |
| $a_\mathrm{Si}$ | cạnh ô mạng của silicon | Chương 13 |

## Từ câu hỏi đến dụng cụ

Đừng bắt đầu bằng tên của một phép thử. Hãy bắt đầu bằng điều bạn muốn biết, rồi đi theo đường nối trong @fig:f3-which-test.

::: figure fig:f3-which-test {fig=f3-99-which-test width=1.0}
Tám câu hỏi, dụng cụ cho từng câu, và chương giải thích dụng cụ ấy. Câu hỏi thứ nhất đứng trước mọi câu khác.
:::

Nếu câu hỏi của bạn không có trong tám câu ấy, hãy viết nó ra thành một câu có dấu hỏi. Nhiều khi nó hoá ra là hai câu trong số đó, câu này nối câu kia.
