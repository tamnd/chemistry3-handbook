---
title: Lúc đầu dài bao lâu?
source: content/P4-chemical-kinetics/11-helpers/08-how-long-is-the-start.md
source_hash: 03a2b0c9
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Mọi con số ở đây đều từ những lần chạy thật, do người khác làm và cho không [@frere2023]. Bạn cần một cái máy tính bỏ túi hoặc một bảng tính.

## Câu hỏi

Cuốn sách nào cũng nói: hãy đo *tốc độ lúc đầu*. Định luật của enzyme đúng ở lúc đầu, khi S gần như chưa giảm. Nhưng thế nào là "gần như chưa"? Năm phần trăm? Hai mươi? Và nếu bạn chờ quá lâu, *hằng số nào* trong hai hằng số bị sai, và sai về phía nào? Hãy đoán trước khi đọc tiếp.

::: lab lab:hel-long-enough (Lúc đầu dài bao lâu?) {kind=data data=frere-enzyme}

Một enzyme của vi khuẩn mở một cái vòng trong một chất màu vàng, và chất ấy chuyển sang đỏ. Một máy quang phổ theo dõi màu trong một phút, trong 18 lần chạy với năm lượng chất màu. Lượng enzyme trong mọi lần đều như nhau, 0,6 *nanô*mol/L.

Bảng cho giá trị trung bình của những lần chạy có cùng điểm bắt đầu. Các con số là lượng sản phẩm, tính bằng µmol/L, tạo ra trong 6, 12, 24, 48 và 60 giây đầu.

| $[\mathrm{S}]_0$, µmol/L | 6 s | 12 s | 24 s | 48 s | 60 s |
| --- | --- | --- | --- | --- | --- |
| 11,2 | 0,83 | 1,63 | 3,09 | 5,52 | 6,51 |
| 22,3 | 1,40 | 2,75 | 5,28 | 9,70 | 11,58 |
| 35,2 | 1,76 | 3,49 | 6,78 | 12,72 | 15,35 |
| 52,5 | 1,99 | 4,04 | 7,89 | 15,21 | 18,62 |
| 64,3 | 2,33 | 4,56 | 9,02 | 17,39 | 21,38 |

**Việc của bạn.**

1. **Ở đây định luật có hợp lí không?** Hãy so lượng enzyme với $[\mathrm{S}]_0$ nhỏ nhất. Dùng @eq:hel-error.
2. **Mỗi lần chạy đã đi được bao xa?** Với dung dịch loãng nhất và dung dịch đậm nhất, hãy tính phần S đã mất sau 6, 24 và 60 s.
3. **Cứ làm như thể.** Chia mỗi cột cho thời gian của nó và gọi kết quả là "tốc độ lúc đầu", tính bằng µmol/L trong một phút. Với ba cột, hãy vẽ $[\mathrm{S}]_0/r$ theo $[\mathrm{S}]_0$, rồi đọc $r_\mathrm{max}$ và $K_\mathrm{M}$.
4. **So sánh.** Hằng số nào trong hai hằng số dời đi theo thời gian, và hằng số nào hầu như không? Hãy nói vì sao trong một câu.
5. **Làm cho đúng.** Hãy dùng định luật có tính đến việc S giảm dần (@eq:fad-busy-time). Chia cho thời gian, nó nói
$$ \frac{[\mathrm{P}]}{t} = r_\mathrm{max} - K_\mathrm{M}\,\frac{1}{t}\ln\frac{[\mathrm{S}]_0}{[\mathrm{S}]_0 - [\mathrm{P}]}. $$ {#eq:hel-integrated}
Với cùng ba cột ấy, hãy vẽ vế trái theo thừa số cuối cùng. Bây giờ các hằng số là bao nhiêu?
6. **Số vòng.** Hãy tính $k_\mathrm{cat}$, số phân tử mà một enzyme tách được trong một giây khi nó đầy.
7. **Một quy tắc cho lần sau.** Hãy viết một câu: lúc đầu được phép dài bao lâu?

:::

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi, dùng một cái thước kẻ thay cho phép khớp.

- **Hợp lí không?** Enzyme là 0,0006 µmol/L, còn chất màu ít nhất là 11. Sai lệch của định luật vào khoảng 0,002 phần trăm. Hãy quên nó đi.
- **Bao xa?** Dung dịch loãng nhất đã mất 7, 28 và 58 phần trăm. Dung dịch đậm nhất đã mất 4, 14 và 33. Vậy cùng một thời gian *không* phải là cùng một lúc đầu cho tất cả.
- **Hai lối đi qua cùng một bảng:**

| Thời gian | $r_\mathrm{max}$, như thể là lúc đầu | $K_\mathrm{M}$, như thể là lúc đầu | $r_\mathrm{max}$, @eq:hel-integrated | $K_\mathrm{M}$, @eq:hel-integrated |
| --- | --- | --- | --- | --- |
| 6 s | 35,0 | 35 | 34,2 | 33 |
| 12 s | 35,1 | 36 | 34,1 | 32 |
| 24 s | 35,9 | 40 | 33,7 | 32 |
| 48 s | 37,8 | 49 | 32,9 | 30 |
| 60 s | 39,1 | 55 | 32,4 | 29 |

(Hằng số thứ nhất tính bằng µmol/L trong một phút, hằng số thứ hai bằng µmol/L. Phép khớp cho độ không đảm bảo đo từ 2 đến 3 với $r_\mathrm{max}$ và từ 2 đến 6 với $K_\mathrm{M}$.)

- **Cái nào dời đi?** $K_\mathrm{M}$ đi từ 35 đến 55, còn $r_\mathrm{max}$ dời một phần mười. Các dung dịch loãng cạn trước, nên tốc độ trung bình của *chúng* giảm nhiều nhất. Đường cong thành ra quá thấp ở bên trái, và trông như thể enzyme cần nhiều S hơn để đầy một nửa. Còn cái đỉnh là do các dung dịch đậm làm nên, và chúng hầu như không thấy gì (@fig:hel-data-lab-how-long).
- Khi làm đúng, 6 giây và 60 giây nói cùng một điều trong phạm vi độ không đảm bảo đo.
- **Số vòng.** $33/60$ = 0,55 µmol/L trong một giây, chia cho 0,0006 µmol/L, được khoảng 900 vòng trong một giây. Các tác giả có 920 ± 40, và $K_\mathrm{M}$ = 31 ± 3.

::: figure fig:hel-data-lab-how-long {fig=p4-11-data-lab-how-long width=1}
Bên trái: tốc độ trung bình theo S, cho 6 giây đầu và cho 60 giây đầu. Bên phải: $K_\mathrm{M}$ theo thời gian, theo cách sai và theo cách đúng. Các điểm lấy từ 18 lần chạy của [@frere2023], tính cho cuốn sách này.
:::

**Điều này loại trừ gì.** "Lúc đầu muốn dài bao nhiêu cũng được, miễn là đường cong vẫn khớp." Nó khớp đấy chứ! Các điểm của 60 giây nằm trên một đường cong đẹp, với một $K_\mathrm{M}$ sai. Khớp tốt không làm chứng được cho lúc đầu.

**Nó không cho thấy điều gì.** Chất màu này rời enzyme mà không có phanh nào. Nếu sản phẩm ở lại trong túi thì ngay cả @eq:hel-integrated cũng sai, và chỉ có thời gian ngắn hoặc cho sẵn sản phẩm lúc đầu mới giúp được (@sec:hel-product-stays).

Còn quy tắc? Khi dung dịch loãng nhất đã mất 28 phần trăm, $K_\mathrm{M}$ lớn quá khoảng một phần sáu. Khi nó mất 15 phần trăm, bạn không còn thấy sai lệch ấy sau độ phân tán nữa. Vậy hãy nhìn dung dịch *loãng nhất* của bạn. Chính nó quyết định lúc đầu dài bao lâu.

## Thay đổi một điều

Trong `data/P4/frere-enzyme` có các số đọc của cả 18 lần chạy, cứ 3 giây một số.

- Hãy lấy một lần chạy có nhiều chất màu và theo nó suốt cả phút. Một lần chạy đi qua nhiều giá trị của S. Bạn có lấy được cả hai hằng số từ một lần chạy ấy không?
- Hãy bỏ dung dịch loãng nhất ra. Các hằng số từ 60 giây thay đổi thế nào?
