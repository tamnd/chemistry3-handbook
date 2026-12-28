---
title: Nó có gập lại không?
source: content/Q2-computational-chemistry/04-finding-the-minimum/08-does-it-bend.md
source_hash: "e5d747cb"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành với số liệu có sẵn.** Bạn cần giấy kẻ ô vuông và một máy tính cầm tay. Nó mất khoảng một giờ.

## Câu hỏi

Bốn phân tử nước xuất phát ở bốn hình dạng xấu. Tất cả có kết thúc ở cùng một hình dạng không? Và làm sao bạn tìm ra điều đó mà không cần ai mách?

::: lab lab:min-does-it-bend (Bốn chỗ xuất phát của một phân tử) {kind=data data=walks}

Chúng tôi cho một chương trình đi từ bốn chỗ xuất phát, bằng Hartree-Fock và bộ hàm cc-pVDZ. Bảng cho góc sau mỗi lần tính, tính bằng độ.

| Lần tính | Chuyến 1 | Chuyến 2 | Chuyến 3 | Chuyến 4 |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 90,0 | 180,0 | 179,0 | 130,0 |
| 2 | 92,7 | 180,0 | 177,9 | 120,6 |
| 3 | 114,3 | 180,0 | 176,0 | 111,1 |
| 4 | 113,0 | 180,0 | 171,9 | 100,7 |
| 5 | 99,4 |  | 163,9 | 105,0 |
| 6 | 104,9 |  | 148,5 | 104,7 |
| 7 | 104,7 |  | 123,1 | 104,6 |
| 8 | 104,6 |  | 63,8 | 104,6 |
| 9 | 104,6 |  | 93,5 |  |
| 10 |  |  | 107,2 |  |
| 11 |  |  | 105,1 |  |
| 12 |  |  | 104,6 |  |
| 13 |  |  | 104,6 |  |

Các năng lượng ở điểm kết thúc, tính bằng $E_\mathrm{h}$, và các số sóng ở điểm kết thúc, tính bằng cm⁻¹:

| | Chuyến 1 | Chuyến 2 | Chuyến 3 | Chuyến 4 |
| --- | --- | --- | --- | --- |
| Năng lượng | −76,02705 | −75,97131 | −76,02705 | −76,02705 |
| Sóng thấp nhất | 1776 | −1769 | 1776 | 1775 |
| Các sóng khác | 4113; 4212 | −1769; 4285; 4702 | 4114; 4212 | 4115; 4214 |

Với điểm kết thúc của Chuyến 2, chương trình còn in ra mỗi nguyên tử đi bao xa trong hai sóng có dấu trừ. Phân tử nằm dọc theo $x$, và không có gì chuyển động theo hướng này.

| Sóng | Oxygen, $y$ | $\ce{H}$ thứ nhất, $y$ | $\ce{H}$ thứ hai, $y$ | Oxygen, $z$ | $\ce{H}$ thứ nhất, $z$ | $\ce{H}$ thứ hai, $z$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Thứ nhất | −0,08 | 0,63 | 0,63 | −0,03 | 0,21 | 0,21 |
| Thứ hai | 0,03 | −0,21 | −0,21 | −0,08 | 0,63 | 0,63 |

**Việc của bạn.**

1. **Đoán.** Che bảng thứ hai lại. Những chuyến nào kết thúc ở một cực tiểu? Hãy viết ra.
2. *Vẽ* góc theo số thứ tự của lần tính, cả bốn chuyến trong một hình.
3. *Tìm* chuyến không bao giờ rời góc của mình. Chỗ xuất phát của nó có gì đặc biệt?
4. *Đếm* các sóng của mỗi điểm kết thúc. Con số ấy có hợp với hình dạng không?
5. **Gọi tên chuyển động.** Lấy bảng cuối và vẽ các mũi tên. Các nguyên tử làm gì?
6. **Theo dõi Chuyến 3.** Viết ra 180° trừ đi góc cho mỗi lần tính. Từ lần này sang lần sau, nó tăng lên bao nhiêu lần?
7. **Quyết định.** Một cô bạn chỉ cho bạn xem các năng lượng của bốn chuyến đi của cô. Bạn nói được gì với cô, và không nói được gì?

:::

## So sánh

Hãy làm phần của mình trước. Đây là các con số của chúng tôi.

- **Bức hình.** Ba đường cong gặp nhau ở 104,6°, và một đường ở nguyên tại 180° như kẻ bằng thước. Chuyến 1 đung đưa: 90, 93, 114, 113, 99, 105. Một chuyến đi biết học lúc đầu đi quá đà, và đó không phải là lỗi.
- **Chỗ xuất phát đặc biệt.** Nó thẳng tuyệt đối. Mọi chỗ xuất phát khác đều hơi gập, dù chỉ một độ.
- **Đếm.** Ba điểm kết thúc gập có $3 \times 3 - 6 = 3$ sóng. Điểm kết thúc thẳng có $3 \times 3 - 5 = 4$, và hai sóng nằm dưới không. Vậy nó không phải là cực tiểu, cũng không phải là đèo. Nó là đỉnh theo hai hướng.
- **Chuyển động.** Oxygen đi về một phía và cả hai nguyên tử hydrogen đi về phía kia. Đó là một cú gập. Trong sóng thứ nhất, nó đi chủ yếu theo $y$, còn trong sóng thứ hai chủ yếu theo $z$, và hai cú gập vuông góc với nhau. Hydrogen đi xa hơn oxygen nhiều, vì nó nhẹ hơn 16 lần.
- **Chuyến 3.** Độ gập là 1,0, 2,1, 4,0, 8,1, 16,1, 31,5, 56,9 và 116,2 độ. Lần nào nó cũng tăng gấp đôi. Trên một sống núi, độ dốc tỉ lệ với khoảng cách đến sống núi, và mỗi bước cũng thế. Bước cuối trong các bước này đi quá xa, và sau đó chuyến đi quay lại.
- **Chỉ có bốn năng lượng.** Bạn nói được với cô rằng Chuyến 2 không kết thúc ở chỗ của các chuyến kia, và rằng nó cao hơn 146 kJ/mol. Bạn không nói được rằng ba chuyến kia là cực tiểu. Ba chuyến đi khớp nhau vẫn có thể đã cùng leo lên một sống núi.

**Thử thêm một điều nữa.** Hãy nhìn năng lượng của Chuyến 3 lúc bắt đầu. Nó giảm 4,1 kJ/mol từ lần tính thứ nhất sang lần thứ hai, vì các liên kết ngắn lại. Từ lần thứ hai sang lần thứ ba, nó chỉ giảm 0,8. Cả đường xuống dài 150 kJ/mol. Một cái mốc lỏng sẽ gây ra chuyện gì cho chuyến đi này ở lần tính thứ ba?
