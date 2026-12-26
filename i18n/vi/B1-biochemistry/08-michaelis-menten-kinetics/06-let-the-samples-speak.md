---
title: Hãy để các mẫu lên tiếng
source: content/B1-biochemistry/08-michaelis-menten-kinetics/06-let-the-samples-speak.md
source_hash: 30c8419b
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là phần việc lớn của tập sách. Bạn cần một buổi tối, và một bảng tính hoặc giấy kẻ ô cùng máy tính bỏ túi. Một chương trình đã đọc các con số từ bài báo, nên không có ai gõ tay chúng. Chưa có ai làm thử trang này, nên chúng tôi không nói được nó mất bao lâu.

## Ta đang ở đâu {#sec:mmk-lab-start}

@lab:cat-invertase để bạn lại ở một chỗ kì lạ. Nếu chỉ lấy các tốc độ lúc đầu, $K_\mathrm{M}$ ra là 7 hoặc 18 mmol/L, tuỳ bạn đọc lúc đầu bằng cách nào. Nếu bạn *đưa vào* 16,7 mmol/L của hai tác giả, mọi mẫu đều đồng ý với nhau về một hằng số. Nhưng chưa ai hỏi chính các mẫu. Chúng nói gì về $K_\mathrm{M}$ nếu bạn không mách trước điều gì?

Trước khi bắt đầu, hãy viết ra một phỏng đoán cho $K_\mathrm{M}$, và bạn có thể sai đến đâu.

::: lab lab:mmk-invertase-1913 (Hai con số từ bảng số của năm 1913) {kind=data data=michaelis-menten-1913}

**Các mẫu.** Mỗi ô ghi thời gian tính bằng phút, rồi đến phần $x$ của sucrose đã bị cắt [@johnson2011, Table 1]. Chúng tôi bỏ ra hai mẫu lấy sau hơn một nghìn phút.

| $[\mathrm{S}]_0$, mmol/L | Thời gian, phút: phần đã bị cắt |
| ----------- | ------------------------------------------------------------ |
| 20,8 | 17: 0,331; 27: 0,452; 38: 0,611; 62: 0,736; 95: 0,860 |
| 41,6 | 10,25: 0,1147; 30,75: 0,3722; 61,75: 0,615; 90,75: 0,747; 112,7: 0,850; 132,7: 0,925; 154,7: 0,940 |
| 83 | 49,5: 0,352; 90: 0,575; 125: 0,690; 151: 0,766; 208: 0,900 |
| 166,7 | 8: 0,0350; 16: 0,0636; 28: 0,1080; 52: 0,1980; 82: 0,3000; 103: 0,3780 |
| 333 | 7: 0,0164; 14: 0,0316; 26: 0,0528; 49: 0,0923; 75: 0,1404; 117: 0,2137 |

Cái phanh của hai sản phẩm là $a$ = 1/58,8 + 1/91 = 0,0280 L/mmol, do hai tác giả đo trong những ống khác.

**Với bảng tính.**

1. *Bảng số.* Mỗi mẫu một dòng, có $[\mathrm{S}]_0$, $t$ và $x$. Đặt ba con số vào ba ô riêng: $K_\mathrm{M}$ = 10, $r_\mathrm{max}$ = 0,7 và $a$ = 0. Các cột sau dùng những ô này.
2. *Bốn cột.* Trước hết là $P = x\,[\mathrm{S}]_0$. Rồi đến thời gian $T$ mà định luật cần cho $P$ ấy, theo @eq:mmk-integrated. Rồi đến tốc độ $r$ ở thời điểm ấy, theo @eq:mmk-with-products với $[\mathrm{S}] = [\mathrm{S}]_0 - P$. Rồi đến độ lệch $m = (T - t)\,r/[\mathrm{S}]_0$. Bình phương của nó vào cột thứ năm. (Vì sao cách này cho độ lệch tính theo phần của toàn bộ đường? Một mẫu đi trước định luật năm phút thì đi trước một lượng sản phẩm của năm phút.)
3. *Quên các sản phẩm đi.* Cộng các bình phương. Thay đổi $K_\mathrm{M}$ và $r_\mathrm{max}$ cho đến khi tổng nhỏ nhất mà bạn làm được. Nếu bảng tính của bạn có công cụ tự tìm lời giải, chỉ dùng nó sau khi đã thử bằng tay. Ghi lại cả hai con số, rồi vẽ các độ lệch theo thời gian, mỗi lần đo một màu.
4. *Sản phẩm trong túi.* Đặt $a$ = 0,0280 và làm lại bước 3. Tổng nhỏ đi bao nhiêu? Các độ lệch còn trật tự nào không?
5. *Hai con số đi được bao xa?* Giữ $K_\mathrm{M}$ lớn quá 5 mmol/L và tìm $r_\mathrm{max}$ tốt nhất. Tổng tăng bao nhiêu?
6. *Bớt một lần đo.* Bỏ ra một lần đo rồi khớp lại. Làm như thế năm lần.
7. *Thả cái phanh ra.* Thay đổi cả $a$ nữa. Các mẫu chọn giá trị nào?

**Với giấy.**

1. Lấy @eq:mmk-integrated và giả định $K_\mathrm{M}$ là 5 mmol/L. Tính cho mỗi mẫu một $r_\mathrm{max}$, như trong @ex:mmk-one-row. Chia 29 mẫu cho bạn bè cùng làm, hoặc lấy ở mỗi lần đo mẫu đầu, một mẫu giữa và mẫu cuối.
2. Lấy trung bình của mọi giá trị và độ lệch chuẩn của chúng. Chia số sau cho số trước. Đó là *độ phân tán*.
3. Làm như thế cho 10, 15, 20 và 30 mmol/L. Vẽ độ phân tán theo $K_\mathrm{M}$ rồi kẻ một đường cong qua năm chấm. Chỗ thấp nhất của nó là $K_\mathrm{M}$ của bạn. Trung bình ở chỗ ấy là $r_\mathrm{max}$ của bạn.
4. Làm lại một lần nữa với $a = 0$. So độ phân tán thấp nhất với độ phân tán ở bước 3.
5. Bỏ ra lần đo với 20,8 rồi lần đo với 333 mmol/L. Chỗ thấp nhất dời đi bao xa?

**Câu của bạn.** Hãy viết tiếp câu này thành một hai câu, cho một người chưa bao giờ thấy công thức nào: "Trong một giọt nước có ít hơn \_\_\_\_ mmol/L sucrose rất nhiều, enzyme \_\_\_\_, còn khi nhiều hơn hẳn thì \_\_\_\_."

:::

## Hãy so sánh {#sec:mmk-lab-compare}

Hãy làm việc của bạn trước. Các con số của chúng tôi đến từ một chương trình tính phần đã bị cắt cho từng thời điểm mà không đi đường tắt, và từ hai cách ở trên.

| Cách làm | $K_\mathrm{M}$, mmol/L | $r_\mathrm{max}$, mmol/(L min) |
| ------------------------------ | ------------ | ------------ |
| quên các sản phẩm, chương trình | 19,6 ± 2,4 | 0,684 ± 0,036 |
| quên các sản phẩm, bảng tính | 20,7 | 0,685 |
| sản phẩm trong túi, chương trình | 16,4 ± 1,2 | 0,764 ± 0,028 |
| sản phẩm trong túi, bảng tính | 17,4 | 0,776 |
| sản phẩm trong túi, giấy với 29 mẫu | 15,5 | 0,74 |
| Michaelis và Menten, 1913 | 16,7 | 0,76 |

Table: Cùng những mẫu ấy trong những bàn tay khác nhau. Bảng tính không có "±", vì công cụ tìm lời giải của nó không cho.

- *Ba cách, ba con số.* Bảng tính, chương trình và giấy cho 17,4; 16,4 và 15,5. Cả ba dùng cùng một định luật và cùng những mẫu ấy. Chúng chỉ đếm độ lệch theo cách khác nhau: giấy tính theo phần trăm của $r_\mathrm{max}$, hai cách kia tính theo phần của toàn bộ đường. Chỗ khác nhau nhỏ hơn dấu ±, nên không ai nói được trong ba con số, số nào tốt hơn.
- *Tổng các bình phương.* Trong bảng tính, nó giảm từ 0,033 xuống 0,010 khi các sản phẩm được kể vào. Trên giấy, độ phân tán thấp nhất giảm từ 10,7 xuống 7,2 phần trăm. @fig:mmk-bend-early và @fig:mmk-fit cho thấy các độ lệch lúc trước và lúc sau.
- *Thung lũng.* Khi $K_\mathrm{M}$ lớn thêm 5, tổng chỉ tăng một phần nhỏ nếu $r_\mathrm{max}$ được phép đi theo. Bạn thấy cái thung lũng dài của @fig:mmk-valley ngay trong các ô của mình.
- *Bớt một lần đo.* Chương trình cho 14,7 đến 17,6 (@ex:mmk-leave-one-out), bảng tính cho 14,9 đến 18,6, còn giấy cho 14,6 đến 16,0.
- *Cái phanh.* Chương trình tìm ra $a$ = 0,028 ± 0,006 L/mmol, và bảng tính cũng tìm ra 0,028.
- *Câu văn.* Câu của chúng tôi là: "Trong một giọt nước có ít hơn 16 mmol/L sucrose rất nhiều, enzyme phần lớn để trống, và gấp đôi đường cho gần gấp đôi tốc độ; còn khi nhiều hơn hẳn thì enzyme đầy, và thêm đường gần như chẳng được gì."

Michaelis và Menten có bút chì, thước kẻ và bảng logarit. Máy tính dời hai con số của họ chưa đến một sai số chuẩn.

## Điểm của bạn {#sec:mmk-lab-points}

Hãy tự cho điểm, tất cả là hai mươi. Bên cạnh mỗi phần là mục nên đọc lại nếu phần ấy chưa tốt.

| Phần | Điểm | Đọc lại |
| ---------------------------------------- | ------ | ------------ |
| các độ lệch trong một bảng, có bình phương hoặc có độ phân tán | 4 | @sec:mmk-every-sample |
| định luật cho cả lần đo, dùng đúng đơn vị | 4 | @ex:mmk-one-row |
| hai con số có đơn vị | 4 | @sec:mmk-five-vote |
| một mức nghi ngờ, từ các phép khớp bớt một lần đo | 3 | @sec:mmk-how-sure |
| phép khớp có kể sản phẩm đặt cạnh phép khớp không kể | 2 | @sec:mmk-products |
| câu của bạn | 3 | @sec:mmk-count-seats |

## Thay đổi một điều {#sec:mmk-lab-change}

- Đưa hai mẫu lấy muộn trở lại: 20,8 mmol/L, 1372 min, 0,990 và 333 mmol/L, 1052 min, 0,9834. Khi đó chương trình của chúng tôi vẫn cho 16,4 như trước. Vì sao hai mẫu này thay đổi được ít thế?
- Bỏ đi *hai* lần đo loãng nhất. Chương trình của chúng tôi cho 13,7 ± 1,1, và dấu ± còn nhỏ hơn trước. Bạn có tin không?
- Chỉ dùng hai mẫu đầu của mỗi lần đo. Mức nghi ngờ của bạn lớn lên bao nhiêu?
