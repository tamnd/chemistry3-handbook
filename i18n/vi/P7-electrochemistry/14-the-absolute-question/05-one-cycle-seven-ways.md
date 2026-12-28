---
title: Một chu trình, bảy cách
source: content/P7-electrochemistry/14-the-absolute-question/05-one-cycle-seven-ways.md
source_hash: 57f462cc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Chương này không có bài thực hành ở nhà. Một electron trong khoảng trống không, một ion đơn lẻ và lớp da của nước đều không nhìn thấy được trong bếp. Việc bạn làm được ở nhà là việc mà tác giả của các bài báo này đã làm sau cùng: xếp các số hạng vào một bảng và hỏi số hạng nào gây rắc rối.

## Câu hỏi {#sec:abs-the-lab-question}

Sáu cách tính và một bộ số đo đã đi vòng quanh cùng một chu trình. Bước nào làm cho chúng khác nhau? Và cách tốt nhất thắng có phải vì lí do đúng không?

::: lab lab:abs-one-cycle (Một chu trình, bảy cách) {kind=data data=proton-cycle materials=none}

Mọi con số đều tính bằng electronvolt cho một hạt [@jinnouchi2025a]. Cột thứ nhất là năng lượng Gibbs để tách một phân tử $\ce{H2}$ thành hai nguyên tử. Cột thứ hai dành cho bước từ nguyên tử đến proton. Cột thứ ba dành cho đường đi của proton vào nước, có tính cả lớp da.

| Cách | tách $\ce{H2}$ | giật electron ra | vào nước |
| ------------ | -------- | -------- | -------- |
| ML | 4,04 | 13,75 | −11,09 |
| RPBE + D3 | 4,04 | 13,75 | −11,12 |
| PBE0 | 3,99 | 13,64 | −11,15 |
| PBE0 + D3 | 3,99 | 13,64 | −11,21 |
| HSE06 | 3,99 | 13,63 | −11,15 |
| B3LYP | 4,25 | 13,67 | −11,02 |
| đo được | 4,21 | 13,62 | −11,28 |

Các tên này chỉ những cách tính năng lượng của electron. ML là một chương trình đã học từ một trong các cách ấy. Ở đây bạn không cần biết thêm về chúng; Tập P25 sẽ nói. Sai số của cột cuối nằm giữa 0,05 và 0,09 eV với các hàng tính ra, và là 0,02 eV với hàng đo được.

1. Hãy tính $E_\mathrm{abs}$ cho mỗi hàng. Bạn cần bao nhiêu phần của cột thứ nhất?
2. Với mỗi cột, hãy tìm số lớn nhất và số nhỏ nhất. Bước nào gây ra chênh lệch lớn nhất giữa các hàng, *theo phần mà nó góp vào tổng*?
3. Hãy lấy hai bước đầu từ hàng đo được cho mọi hàng. Tính lại $E_\mathrm{abs}$.
4. Ở bước 1, hàng nào gần giá trị đo được nhất? Sau bước 3 nó còn gần như thế không?
5. Giả sử một hàng của bạn có lôgarit cơ số mười trong số hạng nhỏ $RT\ln 2$. Chỗ lỡ tay ấy lớn bao nhiêu? Một số hạng phải lớn đến đâu thì cùng lỗi ấy mới gây ra 0,1 eV?
:::

Hãy tự làm trước. Phần còn lại của trang có kết quả của chúng tôi.

## So sánh {#sec:abs-compare}

**Các tổng.** Bạn cần một nửa cột thứ nhất, vì chu trình tách nửa phân tử. Từ đó có 4,68; 4,65; 4,49; 4,43; 4,48; 4,78 và 4,45 V, theo thứ tự của bảng. Các tác giả in 4,68; 4,65; 4,48; 4,42; 4,47; 4,77 và 4,44 V. Các con số của họ có thêm chữ số ở phía sau, nên chênh 0,01 không phải là lỗi.

**Các cột.** Một nửa cột thứ nhất trải ra 0,13 eV, cột thứ hai 0,12 eV, và cột thứ ba 0,26 eV. Đường vào nước là bước khó. Nhưng hai bước đầu cũng không vô hại.

::: figure fig:abs-data-one-cycle {fig=p7-14-data-one-cycle width=1}
Bảy giá trị của bài thực hành. Dấu đặc: mỗi hàng với các con số của chính nó. Dấu rỗng: hai bước đầu lấy từ hàng đo được. Dải màu là giá trị đo được cùng độ không đảm bảo của nó. Tính từ [@jinnouchi2025a].
:::

**Với hai bước đầu đo được.** Bây giờ các hàng cho 4,64; 4,61; 4,58; 4,52; 4,58; 4,71 và 4,45 V. Mọi hàng tính ra đều quá cao, từ 0,07 đến 0,26 V. Nói cách khác, chương trình nào cũng để nước kéo proton hơi yếu quá.

**Kẻ thắng cuộc.** Với các con số của chính nó, hàng PBE0 + D3 chỉ cách giá trị đo được 0,02 V. Với hai bước đầu đo được, nó cách 0,07 V. Vậy một phần kết quả tốt của nó đến từ hai sai số triệt tiêu nhau: nó tách hydrogen với giá quá rẻ, và nước của nó kéo proton quá yếu. Hàng này vẫn là hàng tốt nhất trong sáu hàng, và 0,07 V nằm trong độ không đảm bảo 0,09 V của nó. Nhưng nói "nó khớp đến 0,02 V" là khen quá lời.

**Lôgarit.** $RT\ln 2$ là 0,018 eV, và với cơ số mười thì nó là 0,008 eV. Chỗ lỡ tay là 0,010 eV, và bạn khó mà thấy được. Cơ số mười làm một số hạng nhỏ đi 2,303 lần, tức là lấy mất 57 phần trăm. Muốn chỗ lỡ tay bằng 0,1 eV thì số hạng đúng phải vào khoảng 0,18 eV.

## Thay đổi một điều {#sec:abs-change-one-thing}

- Hãy đặt −1104,5 kJ/mol vào hàng đo được [@stroh2026]. Điểm ấy rơi vào đâu trong @fig:abs-data-one-cycle? Bạn đã bỏ thứ gì ra khỏi chu trình?
- Một chương trình sai 0,18 eV ở năng lượng của $\ce{H2}$, và sai 0,09 eV, cùng dấu, ở năng lượng của proton trong nước. Vì sao tổng không nhận ra điều đó?
- Hãy lấy trung bình của sáu giá trị tính ra. Bạn có tin nó hơn hàng đơn tốt nhất không? Muốn thế thì các sai số của chúng phải ra sao?
