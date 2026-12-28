---
title: Hai con đường đến hơi nước
source: content/P6-statistical-thermodynamics/09-leftover-entropy/07-two-roads-to-steam.md
source_hash: 834e6d6e
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở @sec:lef-which-line, có một dòng bị nghi ngờ: nhiệt biến nước thành hơi. Và cả khoảng hụt chỉ đứng trên một nhiệt độ duy nhất, 25 °C. Bây giờ bạn hãy lập lại cả hai cuốn sổ ở sáu nhiệt độ, và lấy lượng nhiệt này từ một áp kế. Không dây đốt nào đo nó giúp bạn.

::: lab lab:lef-two-roads-to-steam (Cũng khoảng hụt ấy, sáu lần) {kind=data data=P2/iapws-ice-water}

Tất cả công việc là làm với các con số. Bạn cần một máy tính bỏ túi, hoặc một bảng tính trên máy tính. Các áp suất dưới đây là của hơi nước trên mặt nước lỏng. Chúng tính từ một công thức, và công thức ấy được chỉnh cho khớp với các phép đo của nhiều phòng thí nghiệm [@iapws1992].

| $T$ tính bằng K | $p$ tính bằng Pa | $T$ tính bằng K | $p$ tính bằng Pa | $T$ tính bằng K | $p$ tính bằng Pa |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 273,15 | 611,2 | 293,15 | 2339 | 313,15 | 7385 |
| 278,15 | 872,5 | 298,15 | 3170 | 318,15 | 9595 |
| 283,15 | 1228 | 303,15 | 4247 | 323,15 | 12 350 |
| 288,15 | 1706 | 308,15 | 5629 | 328,15 | 15 760 |
| | | | | 333,15 | 19 950 |

Hãy làm ở 278,15; 288,15; 298,15; 308,15; 318,15 và 328,15 K. Ở đây hơi nước giữ nguyên áp suất mà nó có trên mặt nước. Vậy cuốn sổ thứ nhất không cần dòng nén nào.

1. *Dự đoán.* Nước càng ấm thì nhiệt hoá hơi càng nhỏ. Khoảng hụt sẽ nhỏ đi, lớn lên hay giữ nguyên?
2. *Nhiệt từ áp kế.* Với mỗi nhiệt độ, hãy lấy áp suất ở dưới nó 5 K và ở trên nó 5 K. Tìm $\Delta_\mathrm{vap}H$ bằng @eq:ice-cc.
3. *Cuốn sổ thứ nhất.* Cộng bốn dòng: 37,95 cho nước đá, 21,99 cho việc nóng chảy, $75{,}3\,\ln(T/\qty{273.15}{K})$ cho nước ấm lên, và $\Delta_\mathrm{vap}H/T$ cho hơi nước, tất cả tính bằng J/(K mol).
4. *Cuốn sổ thứ hai.* Bắt đầu bằng 188,71 ở 25 °C và 1 bar. Cộng thêm $4R\ln(T/\qty{298.15}{K})$, vì các phân tử bay và quay nhanh hơn hoặc chậm hơn. Rồi trừ đi $R\ln(p/\qty{100}{kPa})$ cho chỗ rộng mà chúng có.
5. *Khoảng hụt.* Lấy cuốn sổ thứ hai trừ cuốn sổ thứ nhất. Tìm trung bình của sáu khoảng hụt.
6. *Phán xét.* Từ dòng này sang dòng khác của bảng, những con số nào đổi nhiều nhất? Một trong số đó có thể sai không, nếu khoảng hụt gần như giữ nguyên?

:::

Hãy làm xong phần của bạn rồi mới đọc tiếp.

| $T$ tính bằng K | $\Delta_\mathrm{vap}H$ tính bằng kJ/mol | dòng hoá hơi | nước ấm lên | cuốn sổ thứ nhất | cuốn sổ thứ hai | khoảng hụt |
| -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| 278,15 | 44,87 | 161,31 | 1,37 | 222,61 | 225,82 | 3,21 |
| 288,15 | 44,47 | 154,32 | 4,03 | 218,29 | 221,42 | 3,13 |
| 298,15 | 44,07 | 147,83 | 6,59 | 214,36 | 217,41 | 3,05 |
| 308,15 | 43,67 | 141,71 | 9,08 | 210,73 | 213,73 | 3,00 |
| 318,15 | 43,26 | 135,99 | 11,48 | 207,41 | 210,36 | 2,95 |
| 328,15 | 42,93 | 130,82 | 13,81 | 204,57 | 207,26 | 2,69 |

Table: Hai cuốn sổ ở sáu nhiệt độ, mọi entropy tính bằng J/(K mol). Một chương trình đã tính, và chưa có người nào làm thử bài này.

**Khoảng hụt giữ ở gần 3.** Trung bình của nó là 3,0. Từ dòng đầu đến dòng cuối của bảng, dòng hoá hơi giảm 30, nước ấm lên tăng 12, và áp suất tăng gấp 18 lần. Khoảng hụt chỉ đổi 0,5. Một sai sót ở nhiệt dung của nước sẽ lớn dần theo từng dòng. Một sai sót như nhau ở mọi dòng thì phải nằm trong những gì như nhau ở mọi dòng: nước đá, việc nóng chảy, và số không ở lúc bắt đầu.

**Áp kế nói gì.** Ở 25 °C, bạn được 44,07 kJ/mol. Dây đốt cho 44,01. Hai con đường này không có dụng cụ nào chung, và chúng khớp nhau đến 0,1 %. Khoảng hụt thì cần 2,2 %.

**Chỗ không khớp.** Khoảng hụt nhỏ đi một chút, và lần nào cũng theo cùng một chiều. Đó không phải là phân tán ngẫu nhiên. @eq:ice-cc coi hơi nước là khí lí tưởng, mà trong hơi nước ấm hơn và đặc hơn thì các phân tử kéo nhau. Vì thế công thức cho một lượng nhiệt hơi quá lớn, và sai số tăng theo áp suất. Ở 55 °C, nó chừng 0,2 kJ/mol. Chương 10 có lí do.

**Hãy trung thực với nó.** Nếu chỉ có sáu dòng này, bạn không loại trừ được một sai sót 2 % ở cả sáu lượng nhiệt. Sai sót ấy sẽ dời mọi khoảng hụt đi gần như nhau. Chính dây đốt loại trừ nó. Một bộ số liệu hiếm khi khép lại được một vụ. Hai bộ làm theo hai cách khác nhau thì có thể.
