---
title: Một chỗ trống và một con xúc xắc
source: content/M2-solid-state-chemistry/11-ions-that-walk/08-a-gap-and-a-die.md
source_hash: d0e7caf7
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số trong phần "So sánh" đến từ một chương trình đi theo danh sách in sẵn. Nếu bạn làm bài này, hãy cho chúng tôi biết bạn được gì và mất bao lâu. Chúng tôi nghĩ là 40 phút.

Bây giờ chính bạn dời chỗ trống. Một con xúc xắc nói hàng xóm nào sẽ nhảy vào.

::: lab lab:hop-a-gap-and-a-die (Một chỗ trống và một con xúc xắc) {kind=activity kit=kitchen,models materials="dice 1 piece, paper 1 piece"}

**Câu hỏi.** Một chỗ trống nhảy 16 lần, không có kế hoạch. Mười chỗ trống cùng làm như thế. Trung bình của các *bình phương* khoảng cách từ điểm xuất phát, tính theo bước, lớn bao nhiêu? Tôi nghĩ sẽ là ______.

Bạn cần một bản in của @fig:hop-lab-board và một cây bút chì. Bạn có thể làm theo danh sách in sẵn ở dưới, và khi ấy không cần xúc xắc. Nếu muốn gieo, hãy lấy một con xúc xắc dày từ 12 mm trở lên.

::: safety {}

- **Vật nhỏ làm người ta bị hóc.** Một con xúc xắc lọt vào cổ họng nhỏ. Vì vậy chỉ gieo xúc xắc khi trong phòng không có trẻ dưới sáu tuổi và không có con vật nào, và không bỏ gì vào miệng. Nếu không giữ được điều này, hãy dùng danh sách in sẵn.
- **Để ý tìm:** cầm con xúc xắc trong tay trước và sau khi làm, vì một con xúc xắc trên sàn làm người ta ngã.
- **Xúc xắc:** loại thường, còn nguyên, bên trong không có nam châm và không có pin.
- **Mắt và nhiệt:** không cần kính bảo hộ. Không có gì bị đun nóng, và không dùng hoá chất nào.
- **Dọn dẹp:** cất xúc xắc lại vào hộp đóng kín của nó, còn tờ giấy thì bỏ vào giấy vụn.
- **Gọi giúp đỡ:** khi có người không thở được, hãy gọi số cấp cứu ngay lập tức. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ____________.

:::

*Đi trên lưới*

1. Bắt đầu ở cái vòng. Mỗi lần gieo dời chỗ trống một bước, theo sáu mũi tên trong hình. Vẽ chuyến 1 với 16 lần gieo của nó.
2. Làm chuyến 2 từ cùng cái vòng ấy. Nếu ra đến mép, hãy vẽ thêm vài chấm.

*Đếm, và không vẽ nữa*

3. Thứ tự các lần gieo không quan trọng cho điểm cuối. Vậy với mỗi chuyến, hãy đếm mỗi số ra bao nhiêu lần. Gọi $n_1$ là số lần ra mặt một, và cứ thế tiếp tục. Rồi tính
$$ a = n_1 + n_6 - n_3 - n_4 , \qquad b = n_2 + n_3 - n_5 - n_6 . $$
Điểm cuối nằm ở $a$ bước về bên phải và $b$ bước theo hướng của số 2. Hãy kiểm tra điều này với hai hình bạn đã vẽ.
4. Tính $a^2 + ab + b^2$ cho cả mười chuyến. Đó là bình phương khoảng cách từ điểm xuất phát, tính theo bước.
5. Lấy trung bình của mười con số.

*Bây giờ có điện trường*

6. Dùng lại đúng các lần gieo ấy, nhưng mỗi số 4 được tính là số 1. Vậy chỗ bên phải thắng chỗ bên trái.
7. Tính $a + b/2$ cho mỗi chuyến. Đó là khoảng mà chỗ trống đã dời sang phải so với điểm xuất phát. Lấy trung bình của mười con số.
:::

::: figure fig:hop-lab-board {fig=m2-11-lab-gap-with-a-die width=1}
Bên trái: sáu hướng. Bên phải: tấm lưới với tám lần gieo đầu tiên của chuyến 1.
:::

| Chuyến | Các lần gieo | Chuyến | Các lần gieo |
| --- | --- | --- | --- |
| 1 | 4544 5522 5465 2143 | 6 | 4464 4156 2633 1331 |
| 2 | 2156 6154 4665 6251 | 7 | 4122 6111 4426 5245 |
| 3 | 5111 2251 4345 2526 | 8 | 2624 6414 4213 5312 |
| 4 | 3416 1463 4516 3325 | 9 | 2456 5112 2431 5334 |
| 5 | 3115 1413 4116 1221 | 10 | 1112 5621 5335 4254 |

Các chữ số đến từ một chương trình gieo xúc xắc. Đây là danh sách đầu tiên mà nó tạo ra.

## So sánh {#sec:hop-die-compare}

| Chuyến | $a$ | $b$ | Bình phương khoảng cách | Sang phải | Sang phải, khi có điện trường |
| --- | --- | --- | --- | --- | --- |
| 1 | −4 | −2 | 28 | −5 | 5 |
| 2 | 6 | −7 | 43 | 2,5 | 6,5 |
| 3 | 2 | 0 | 4 | 2 | 6 |
| 4 | −1 | 0 | 1 | −1 | 5 |
| 5 | 5 | 2 | 39 | 6 | 10 |
| 6 | −2 | 1 | 3 | −1,5 | 6,5 |
| 7 | 2 | 0 | 4 | 2 | 10 |
| 8 | −1 | 3 | 7 | 0,5 | 8,5 |
| 9 | −2 | 2 | 4 | −1 | 5 |
| 10 | 1 | 0 | 1 | 1 | 5 |

*Không có điện trường.* Trung bình của các bình phương là 13,4. Định luật nói là 16, mỗi cú nhảy góp một đơn vị. Với chỉ mười chuyến, như thế là khớp tốt. Trong mười người làm bài này thì chín người sẽ được một trung bình từ 8,8 đến 24,9. Khoảng cách điển hình là $\sqrt{16} = 4$ bước, dù chỗ trống đã nhảy 16 bước.

*Hãy nhìn từng chuyến.* Hai chuyến kết thúc cách điểm xuất phát một bước, và một chuyến cách hơn sáu bước. Không chuyến nào nói cho bạn biết chuyến sau sẽ ra sao.

*Khi có điện trường.* Trung bình, chỗ trống sang phải 6,75 bước. Theo quy tắc thì phải là $16 \times 2/6 = 5{,}33$ bước, vì trong sáu lần gieo có hai lần không còn lần nào bù lại. Trong mười người thì chín người được trung bình từ 4,0 đến 6,7, vậy danh sách này hơi khác thường một chút.

*Còn điện tích?* Chỗ trống sang phải, vì các ion từ bên phải nhảy vào nó. Vậy các ion dương đi sang *trái*. Một điện trường làm được điều này thì chỉ về bên trái.

## Bài thực hành này bỏ qua điều gì {#sec:hop-die-out}

*Điện trường ở đây mạnh quá nhiều.* Nó đổi mọi số 4 thành số 1. Trong một tinh thể thật, một triệu cú nhảy chưa có đến một cú bị đổi (@sec:hop-tilt). Bạn sẽ cần một danh sách rất dài.

*Tấm lưới thì phẳng.* Đó là một lớp có thật của muối, cắt ngang qua đỉnh của khối lập phương, với mọi ion sodium của lớp ấy. Nhưng trong tinh thể còn sáu hàng xóm nữa, ba ở trên và ba ở dưới. Quy tắc về các bình phương vẫn như cũ.

*Chỉ có một chỗ trống.* Khi có nhiều, chúng gặp nhau. Các ion mang điện tích cũng cảm thấy nhau, còn con xúc xắc thì chẳng cảm thấy gì.
