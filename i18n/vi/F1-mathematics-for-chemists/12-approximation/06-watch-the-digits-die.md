---
title: Xem các chữ số mất dần
source: content/F1-mathematics-for-chemists/12-approximation/06-watch-the-digits-die.md
source_hash: 33b79b5f
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này, một cây bút chì, nửa giờ, và một máy tính bỏ túi bất kì có phím $\mathrm{e}^x$. Điện thoại hay bảng tính cũng được. **Chưa có người nào làm thử.** Các con số ở phần "So sánh" lấy từ một chương trình bắt chước máy có 10 và có 12 chữ số, và từ một máy tính.

Máy tính bỏ túi của bạn giữ bao nhiêu chữ số? Màn hình hiện một số chữ số, và hầu hết các máy còn giữ thêm vài chữ số mà chúng không hiện ra. Bạn sẽ tìm ra con số ấy mà không cần sách hướng dẫn. Bạn cần một công thức mà mỗi bước làm mất một chữ số, rồi đếm xem nó cầm cự được bao lâu.

## Đoán trước đã {#sec:apx-lab-guess}

Công thức là $(\mathrm{e}^x - 1)/x$. Theo @eq:apx-exp-series, khi $x$ nhỏ thì nó gần bằng $1 + x/2$. Vậy khi $x$ nhỏ dần, nó phải tiến về 1. Bạn sẽ lấy $x = \tfrac13$, rồi một phần mười số ấy, rồi lại một phần mười nữa, và cứ thế. Sau 5 bước, sau 10 bước và sau 17 bước, máy của bạn sẽ hiện gì? Hãy viết ra ba dự đoán.

::: lab lab:apx-digits (Nó giữ bao nhiêu chữ số?) {kind=activity materials=none}

1. **Kẻ bảng.** Chép lại bảng ở @fig:apx-digit-sheet, với 18 hàng cho $n = 0$ đến 17.
2. **Cột thứ nhất.** Ở hàng $n$, lấy $x = 1 \div 3 \div 10^n$ và cất nó vào bộ nhớ. Tính $(\mathrm{e}^x - 1) \div x$. Đừng bấm một số $x$ đã làm tròn. Ghi lại mọi chữ số bạn thấy.
3. **Cột thứ hai.** Cũng với $x$ ấy, tính $1 + x/2 + x^2/6$.
4. **Đánh dấu.** Ở mỗi hàng, so hai con số từ trái sang, và kẻ một vạch sau chữ số cuối cùng còn khớp.
5. **Tìm hàng tốt nhất.** Ở hàng nào có nhiều chữ số khớp nhất?
6. **Tìm chỗ hết.** Ở hàng nào cột thứ nhất hiện 0 lần đầu tiên? Gọi số của hàng ấy là $N$. Máy của bạn làm việc với khoảng $N + 1$ chữ số.
7. **Làm lại với các bước tròn.** Lấy $x = 0{,}1$; 0,01; 0,001 và cứ thế. So cột thứ nhất với cột lần trước.

Nếu hai người có hai máy khác nhau, hãy làm cùng các hàng rồi so chỗ hết của hai máy.

:::

::: figure fig:apx-digit-sheet {fig=f1-12-digit-sheet width=0.95}
Bảng với hai hàng đầu. Các con số trong đó lấy từ một máy có mười chữ số. Vạch nằm sau chữ số cuối cùng còn khớp.
:::

## So sánh {#sec:apx-lab-compare}

Cột thứ nhất có làm đúng điều bạn đoán không? @fig:apx-nines cho thấy ba máy.

::: figure fig:apx-nines {fig=f1-12-dying-nines width=1}
Cột thứ nhất với một máy có 10 chữ số, một máy có 12 chữ số, và một máy tính. Từ hàng 3 đến hàng 17, cột thứ hai là 1,000, mỗi hàng thêm một số không. Màu nâu đỏ: những chữ số sai.
:::

**Các số chín.** Máy có mười chữ số hiện 0,9999 ở hàng 5, rồi 0,999; 0,99; 0,9, rồi 0. Mỗi hàng mất một số chín. Lí do nằm ở $\mathrm{e}^x$. Ở hàng 7, giá trị chính xác bắt đầu bằng 1,0000000333333, và mười chữ số chỉ giữ được 1,000000033. Phép trừ để lại 0,000000033, hai chữ số. Chia cho 0,0000000333333, bạn được 0,99.

**Chỗ hết.** Ở hàng 9, các số ba bắt đầu sau chữ số cuối cùng. Với máy, $\mathrm{e}^x = 1$, và đáp số là 0. Vậy hàng có số 0 đầu tiên cho biết có bao nhiêu chữ số. Máy có 12 chữ số đi được đến hàng 11. Một máy tính thông thường đi được đến hàng 16. Nó đếm theo hệ hai chứ không theo hệ mười, nên các hàng cuối của nó không hiện những số chín mà hiện những số như 1,33.

**Hàng tốt nhất.** Khi $n$ nhỏ, hai cột khác nhau vì cột thứ hai bỏ đi $x^3/24$. Khi $n$ lớn, chúng khác nhau vì các chữ số mất dần ở cột thứ nhất. Ở giữa có một hàng tốt nhất, như trong thung lũng của @fig:apx-valley.

**Không thấy số 0 nào?** Một số ứng dụng tính toán trên điện thoại không làm tròn trước khi xong. Chúng giữ nhiều chữ số đến mức đáp số cần. Khi ấy cột thứ nhất của bạn tiến về 1 như cột thứ hai. Hãy thử cả bảng tính.

**Các bước tròn.** Lấy $x = 0{,}1$; 0,01 và cứ thế. Từ hàng thứ năm trở đi, máy có mười chữ số cho 1,0000; 1,000; 1,00, và trông vẫn đúng. Rồi nó rơi xuống 0 chỉ trong một bước. Không có gì báo trước cho bạn. Số $10^{-7}$ vừa khít vào những chữ số cuối, không thừa chút nào, nên may mắn là không có gì bị làm tròn. Phép thử với những con số tròn có thể che mất một lỗi. Hãy lấy những con số không tròn.

## Thay đổi một điều

- Dùng $\ln(1 + x)/x$ thay cho cột thứ nhất. Nó hết ở đâu? Bây giờ cột thứ hai là gì?
- Tính $\sqrt{1 + x} - 1$ rồi chia cho $x$. Sau đó dùng mẹo ở @der:apx-conjugate: nó trở thành $1/(\sqrt{1 + x} + 1)$. Trong hai cách, cách nào sống sót?
- Tìm hàng mà ở đó máy của bạn cho độ dốc từ hai điểm tốt nhất. Ở đó bạn có bao nhiêu chữ số tốt, và máy giữ bao nhiêu chữ số?
