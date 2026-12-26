---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/10-random-molecules/exercises.md
source_hash: 96ea1a80
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn làm được mọi bài ở đây bằng bút chì, và vài bài cần phím logarit của máy tính bỏ túi. Chỗ nào có chương trình đã chạy thì kết quả in ra được cho sẵn. Nếu không nói gì khác, một bản sao có chu kì bán huỷ 10 phút, vậy $k = \qty{0.0693}{min^{-1}}$ và $1/k = \qty{14.4}{min}$.

## Những bước đầu tiên

::: exercise exr:rnd-eight-numbers {level=1 kind=computation}
Một bánh xe có 16 chỗ, và quy tắc là $x_\mathrm{next} = (5x + 7) \bmod 16$. Bạn bắt đầu ở 2.

(a) Hãy tính tám số tiếp theo.

(b) Hãy đổi chúng thành những số nằm giữa 0 và 1.

(c) Một người bạn bắt đầu ở 12 với cùng quy tắc ấy. Không cần tính, bạn nói được gì về dãy số của bạn ấy?
:::

::: exercise exr:rnd-read-the-bars {level=1 kind=data}
Hãy đọc các xác suất sau từ @fig:rnd-check-how-often, cho một tế bào có 30 bản cách đây một chu kì bán huỷ.

(a) Còn lại đúng 15 bản.

(b) Còn lại từ 14 đến 16 bản.

(c) Còn lại ít hơn 12 bản. Hình không vẽ các cột này. Câu hỏi nào khác có cùng câu trả lời, và bạn có đọc được nó từ những cột đã vẽ không?
:::

::: exercise exr:rnd-twelve-left {level=1 kind=computation}
Trong một tế bào còn 12 bản.

(a) Khoảng đợi trung bình đến sự kiện tiếp theo là bao lâu?

(b) Khi chỉ còn 3 bản thì là bao lâu?

(c) Lúc còn 12 bản, xúc xắc cho $u = 0{,}60$. Sau bao nhiêu phút thì bản tiếp theo mất đi?
:::

::: exercise exr:rnd-read-a-run {level=1 kind=data views=true}
Có người gửi cho bạn kết quả in ra này mà không kèm gì thêm.

```text
seed 12
 0 min: 30 left, curve 30.0
10 min: 17 left, curve 15.0
20 min:  9 left, curve  7.5
30 min:  2 left, curve  3.8
40 min:  1 left, curve  1.9
50 min:  1 left, curve  0.9
60 min:  0 left, curve  0.5
```

(a) Trong mỗi khoảng mười phút có bao nhiêu bản mất đi?

(b) Hãy vẽ 30 bản thành các chấm ở các thời điểm 0, 10 và 20 phút, và vẽ bên cạnh bậc thang cùng với đường cong.

(c) Bạn sẽ thấy gì nếu chạy cùng chương trình ấy với hạt giống 12? Còn với hạt giống 13?

(d) "Ở phút thứ 10, đường cong sai mất 2 bản." Bạn trả lời thế nào?
:::

## Thêm một ý nữa

::: exercise exr:rnd-five-minutes {level=2 kind=derivation}
Một chương trình đi từng bước 5 phút, và chu kì bán huỷ là 10 phút.

(a) Nó phải dùng xác suất nào cho một bước? Công thức nhanh $k\,\Delta t$ thì cho xác suất nào?

(b) Hãy chỉ ra rằng hai bước với xác suất đúng để lại trung bình đúng một nửa.

(c) Hai bước với xác suất nhanh để lại phần nào?
:::

::: exercise exr:rnd-three-digits {level=2 kind=estimation}
Bạn muốn có $\pi$ từ các điểm ngẫu nhiên với độ xê dịch 0,001.

(a) Bạn cần bao nhiêu điểm? Hãy dùng $u = 1{,}64/\sqrt n$.

(b) Bạn ném tay mỗi giây một điểm. Mất bao nhiêu ngày?

(c) Một máy tính ném 50 triệu điểm trong một giây. Sau một ngày nó có bao nhiêu chữ số thập phân?
:::

::: exercise exr:rnd-one-third {level=2 kind=context}
Bạn có 30 con xúc xắc sáu mặt, và sau mỗi lần gieo, con nào ra 1 hoặc 2 thì bị lấy ra.

(a) Một con xúc xắc mất đi trong một lần gieo với xác suất bao nhiêu? Sau một lần gieo, trung bình còn lại bao nhiêu con, và với độ phân tán nào?

(b) Chu kì bán huỷ của một con xúc xắc là bao nhiêu, tính bằng số lần gieo?

(c) Sau lần gieo thứ nhất còn lại 25 con. Chúng có gì không ổn chăng?
:::

::: exercise exr:rnd-boxes {level=2 kind=data}
@fig:rnd-problem-boxes cho thấy 30 phân tử được ném ngẫu nhiên vào 30 ô bằng nhau.

(a) Hãy đếm số ô trống, số ô có một phân tử, và số phân tử nhiều nhất trong một ô.

(b) Hãy tính xem bạn dự đoán bao nhiêu ô trống: $30 \times (29/30)^{30}$.

(c) Một người bạn vẽ một chất khí với mỗi ô một phân tử. Bạn sẽ nói gì với bạn ấy?
:::

::: figure fig:rnd-problem-boxes {fig=f5-10-problem-boxes width=0.9}
Dùng cho @exr:rnd-boxes. Tính với hạt giống 10.
:::

::: exercise exr:rnd-fewer-than-ten {level=2 kind=computation}
Kính hiển vi cho thấy 100 tế bào. Cách đây một chu kì bán huỷ, mỗi tế bào có 30 bản. Xác suất để một tế bào còn ít hơn 10 bản là 2,14 phần trăm.

(a) Trong một trăm tế bào, bạn dự đoán có bao nhiêu tế bào như thế?

(b) Xác suất để không có tế bào nào như thế là bao nhiêu?

(c) Bạn tìm thấy một tế bào còn 9 bản. Một đồng nghiệp nói rằng tế bào này chắc bị bệnh, vì các mẩu tin của nó rã ra nhanh quá. Bạn nói gì? Nếu có mười tế bào như thế thì sao?
:::

::: exercise exr:rnd-heads-in-a-story {level=2 kind=context}
Trong một bộ phim, một người chơi thấy đồng xu ra mặt ngửa năm lần liền. Anh ta đặt hết tiền vào mặt sấp, "vì giờ đến lượt nó rồi".

(a) Xác suất ra mặt sấp ở lần tung tiếp theo là bao nhiêu?

(b) Đoạn có từ năm mặt giống nhau trở lên có trong 62,6 phần trăm của mọi dãy 30 lần tung. Trong 10 bộ phim, mỗi phim 30 lần tung, nó đến ở bao nhiêu phim?

(c) Hãy nhìn lại ba hàng trong @fig:rnd-three-rows. Làm thế nào để bạn nhận ra một danh sách các lần tung là do người bịa ra?
:::

::: exercise exr:rnd-two-temperatures {level=2 kind=derivation}
Hai mức của một phân tử cách nhau 2,49 kJ/mol. Ở 300 K, năng lượng $RT$, tức là $k_\mathrm{B}T$ tính cho một mol, cũng là 2,49 kJ/mol.

(a) Ở 300 K, bao nhiêu phần ở mức trên?

(b) Ở 600 K và ở 150 K thì là bao nhiêu?

(c) Hãy dùng công thức ở @der:rnd-two-level-balance để chỉ ra rằng phần này không bao giờ lớn hơn một nửa, dù nóng đến đâu.
:::

## Xa hơn một bước

::: exercise exr:rnd-time-of-the-last {level=3 kind=derivation views=true}
Một tế bào bắt đầu với $n$ bản.

(a) Hãy chỉ ra rằng thời điểm trung bình của bản cuối cùng là $(1 + 1/2 + 1/3 + \dots + 1/n)/k$.

(b) Hãy tính nó cho $n = 4$. Vẽ bốn khoảng đợi thành các đoạn của một đường thẳng, đoạn này nối tiếp đoạn kia.

(c) Hãy chỉ ra rằng khi số bản nhiều gấp đôi, bản cuối cùng mất đi muộn hơn chừng $\ln 2/k$, tức là một chu kì bán huỷ. Hãy dùng điều sau: với $n$ lớn, tổng ấy gần bằng $\ln n + 0{,}577$.

(d) Một cái bình chứa một mol chất, $6{,}0 \times 10^{23}$ phân tử. Trung bình sau bao nhiêu chu kì bán huỷ thì phân tử cuối cùng mất đi?
:::

::: exercise exr:rnd-a-rule-that-sticks {level=3 kind=derivation}
Hãy lấy quy tắc $x_\mathrm{next} = (4x + 3) \bmod 16$.

(a) Con số làm quy tắc bị kẹt thì cho lại chính nó: $4x + 3$ và $x$ có cùng số dư. Hãy chỉ ra rằng 15 là một số như thế.

(b) Hãy làm hai bước một lúc: viết $4(4x + 3) + 3$ không còn dấu ngoặc. Vì sao bắt đầu ở đâu thì sau hai bước cũng đến 15?

(c) Khi số cộng vào là 3, những số nhân nào từ 1 đến 16 làm cho bánh xe đi qua đủ 16 chỗ? Hãy thử 1, 5 và 9, và nói chúng có gì chung.
:::

::: exercise exr:rnd-forty-marked {level=3 kind=data}
Bốn mươi phân tử có đánh dấu được theo dõi trong sáu giờ. Các số đếm là do chúng tôi bịa ra. Một chương trình đã làm ra chúng, với chu kì bán huỷ 3,00 giờ.

| Thời gian, h | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| ---- | -- | -- | -- | -- | -- | -- | -- |
| Số phân tử còn lại | 40 | 29 | 27 | 22 | 19 | 16 | 13 |

(a) Giả sử bạn không biết chu kì bán huỷ. Hãy đọc từ bảng xem một nửa số phân tử đã mất vào khoảng giữa hai thời điểm nào.

(b) Sau 3 giờ đáng lẽ còn lại bao nhiêu, và với độ phân tán nào? Số đếm có khớp không?

(c) Định luật cho 31,7; 25,2; 20,0; 15,9; 12,6 và 10,0 ở các giờ từ 1 đến 6. Từ giờ thứ 2 trở đi, mọi số đếm đều cao quá. Một người bạn nói: "Vậy là định luật sai, hoặc chương trình sai." Vì sao năm số đếm này không cho năm lí do riêng rẽ để nghi ngờ?

(d) Với bao nhiêu phân tử thì số đếm sau một chu kì bán huỷ đúng đến 1 phần trăm?
:::

::: exercise exr:rnd-three-levels {level=3 kind=computation}
Một phân tử đi trên ba mức 0, 1 và 2, hai mức cạnh nhau cách nhau $k_\mathrm{B}T$. Đồng xu nói lên hay xuống, và một bước đi lên được giữ nếu con số tiếp theo nhỏ hơn 0,368. Bước nào đi ra ngoài đầu thang thì bị từ chối. Phân tử bắt đầu ở mức 0. Các lần gieo sau đây là do chúng tôi bịa ra:

lên 0,21; lên 0,77; xuống; lên 0,05; lên 0,30; xuống; lên 0,52; xuống.

(a) Sau mỗi bước trong tám bước đi, nó ở mức nào?

(b) Tám lần đếm cho các tỉ lệ nào?

(c) Hãy tính các tỉ lệ chính xác từ định luật Boltzmann. Vì sao tám bước đi lại cách chúng xa đến thế?
:::

::: exercise exr:rnd-refused-move {level=3 kind=data}
Hai mươi chỗ đầu tiên của chuyến đi trong @fig:rnd-stay như sau, với 1 là mức trên:

0 1 0 1 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0

Phân tử bắt đầu ở mức dưới, và khoảng cách bằng một $k_\mathrm{B}T$.

(a) Nếu bước đi nào cũng được đếm thì bao nhiêu phần ở trên?

(b) Hãy gạch đi mỗi bước đi mà sau đó phân tử vẫn ở chỗ cũ. Trong những bước còn lại, bao nhiêu phần ở trên?

(c) Với khoảng cách lớn hơn, câu trả lời của (b) có thay đổi không? Hãy nói bằng một câu: bước đi bị từ chối dùng để làm gì?
:::
