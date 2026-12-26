---
title: Một logarit trong pin nhiên liệu
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/07-a-logarithm-in-a-fuel-cell.md
source_hash: 1e23e532
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, và một máy tính bỏ túi hay một bảng tính. Các con số đến từ một chồng mười pin nhiên liệu mà một viện nghiên cứu ở Đức đã đo và chia sẻ cho mọi người [@fensterle2026]. Chúng tôi dùng một chương trình để lập bảng này từ một tệp 220 megabyte.

## Câu hỏi

Một đường thẳng trên giấy có các luỹ thừa của mười cho bạn hai con số. Bạn được dùng bao nhiêu điểm? Bạn sẽ thấy câu trả lời làm đổi kết quả, và một phép khớp đẹp vẫn có thể kể cho bạn một câu chuyện sai.

::: lab lab:btv-logarithm-in-a-fuel-cell (Một logarit trong pin nhiên liệu) {kind=data data=P7/fuel-cell-curve materials=none}

Điện áp là trung bình của mười pin, và mỗi giá trị là trung bình của 30 giây cuối ở một nấc. Dòng điện lúc đầu đi xuống từ giá trị lớn nhất đến 0, rồi lại đi lên. Nước làm mát ở khoảng 70 °C.

| $j$, A/cm² | $U$ khi đi xuống, mV | $U$ khi đi lên, mV | trung bình, mV |
| --- | --- | --- | --- |
| 0,033 | 878 | 865 | 872 |
| 0,088 | 846 | 832 | 839 |
| 0,177 | 814 | 804 | 809 |
| 0,268 | 789 | 782 | 786 |
| 0,359 | 772 | 766 | 769 |
| 0,449 | 760 | 753 | 756 |
| 0,539 | 749 | 742 | 745 |
| 0,720 | 729 | 722 | 726 |
| 0,780 | 723 | 716 | 720 |
| 0,899 | 711 | 704 | 708 |
| 1,081 | 694 | 687 | 690 |
| 1,262 | 676 | 670 | 673 |
| 1,442 | 658 | 653 | 655 |
| 1,623 | 638 | 636 | 637 |
| 1,801 | 618 | 617 | 617 |

Khi không có dòng điện, các pin đứng ở 955 mV, và giá trị này vẫn còn đang giảm.

**Việc của bạn.**

1. Tính $\lg j$ cho mỗi hàng. Vẽ trung bình của $U$ theo nó.
2. Lấy bốn hàng đầu và khớp một đường thẳng. Ghi lại độ dốc $b$ của nó, tính bằng mV cho một hệ số mười. Rồi lấy năm hàng, sáu hàng, và cứ thế đến đủ mười lăm hàng. Vẽ $b$ theo số hàng.
3. Với mỗi bước từ hàng này sang hàng kế, tính độ dốc $s = -\Delta U/\Delta\lg j$ và dòng điện trung bình. Vẽ $s$ theo dòng điện trung bình.
4. Chọn phần mà các điểm của bước 3 nằm quanh một đường thẳng. Đọc $b$ ở dòng điện 0, và tìm $R$ từ mức tăng bằng @eq:btv-local-slope.
5. Làm lại các bước 3 và 4 cho riêng chiều đi xuống và cho riêng chiều đi lên. Hai kết quả lệch nhau bao nhiêu?
6. So $b$ của bạn với $RT\ln10/F$ ở 70 °C.

:::

Hãy tự làm trước. Phần còn lại của trang là kết quả của chúng tôi.

## So sánh

| số hàng trong phép khớp | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $b$ của đường thẳng, mV | 93 | 99 | 103 | 106 | 110 | 112 | 116 | 125 | 144 |
| chỗ lệch lớn nhất, mV | 4 | 5 | 6 | 7 | 9 | 10 | 12 | 19 | 37 |

::: figure fig:btv-data-two-ends {fig=p7-07-data-two-ends width=1}
Độ dốc của mỗi bước theo dòng điện trung bình. Đến 0,9 A/cm², các điểm nằm quanh đường thẳng, và đường này gặp trục ở 80 mV. Xa hơn thì chúng tăng nhanh hơn đường thẳng. Tính từ [@fensterle2026].
:::

**Không có đoạn nằm ngang.** Độ dốc của đường thẳng tăng theo từng hàng bạn thêm vào, từ 93 đến 144 mV. Nếu đường cong có một phần thẳng thì con số phải đứng yên một lúc. Nó không bao giờ đứng yên.

**Một con số sai mà trông đẹp.** Với mười hàng, đường thẳng cho 116 mV. Giá trị trong sách cho một electron với $\alpha = 0{,}5$ ở 25 °C là 118 mV. Đừng mừng vội. Ở 70 °C, giá trị ấy sẽ là 136 mV, và chỗ lệch 12 mV lớn gấp ba mươi lần độ phân tán của các số đọc.

**Hai con số thay cho một.** Với độ dốc của chín bước đầu, ta được $b = 84$ mV và $R = 0{,}054$ ôm cm², với mười bước thì được 80 mV và 0,058 ôm cm². Khớp cả ba con số của @eq:btv-fuel-cell-curve với mười hàng đầu thì được 82 mV và 0,058. Phép khớp này không lệch hàng nào quá 3 mV.

**Xa hơn một ampe.** Ở đó, độ dốc tăng nhanh hơn mọi đường thẳng. Có thêm một phần mất nữa: oxygen đến kim loại quá chậm. Đây là câu hỏi cho các chương sau, và @eq:btv-fuel-cell-curve không biết đến nó.

**Đi xuống và đi lên.** Phép khớp cho 86 mV ở chiều đi xuống và 77 ở chiều đi lên. Độ phân tán của một số đọc nhỏ hơn nửa milivôn, nên hai chiều lệch nhau không phải do ngẫu nhiên. Chính cái pin không còn như cũ: màng và platinum của nó nhớ giờ vừa qua. Vì vậy con số của chúng tôi là 82 ± 5 mV, và dấu ± không đến từ đồng hồ.

**Các mức tải nhỏ có chuyện riêng.** Ở bốn mức tải thấp nhất, những người đứng máy cho nhiều không khí hơn trên mỗi ampe so với trước đó. Bảng của bộ số liệu nói như thế. Không khí khô lấy nước ra khỏi màng, và điện trở của màng tăng lên. Chúng tôi đã coi điện trở là một cho mọi hàng. Đó là giả định yếu nhất của chúng tôi.

## Thay đổi một điều

- Bỏ hàng đầu tiên ra. $b$ và $R$ ở bước 4 đổi thế nào? Một kết quả treo vào một hàng là một kết quả yếu.
- Dùng điện áp lúc nghỉ như một mẩu hiểu biết thứ tư. Đi ngược theo đường của bạn đến 955 mV. Bạn gặp dòng điện nào ở đó? Vì sao đồng hồ không cho thấy nó?
- Bộ số liệu còn có pin thấp nhất và pin cao nhất trong mười pin. Bạn sẽ lấy pin nào ra khỏi chồng trước?
