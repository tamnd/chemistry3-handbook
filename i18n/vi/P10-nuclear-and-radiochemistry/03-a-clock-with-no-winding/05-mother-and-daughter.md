---
title: Mẹ và con
source: content/P10-nuclear-and-radiochemistry/03-a-clock-with-no-winding/05-mother-and-daughter.md
source_hash: 4328581c
translator: agent:vi-2026-12
reviewed_by: ""
---

Radon (rađon) phân rã, và thứ nó để lại là polonium-218 (poloni), cũng phân rã. Một mẫu bắt đầu với một nuclit chẳng bao lâu có hai, rồi ba. Trong mẫu ấy, có những nguyên tử đang được tạo ra trong lúc những nguyên tử khác mất đi. Khi nào có nhiều nuclit thứ hai nhất?

## Hai trò xúc xắc trong một {#sec:clk-two-games}

Người ta gọi nuclit thứ nhất là *mẹ* và nuclit mà nó biến thành là *con*. Trước hết hãy chơi bằng xúc xắc. Sáu mươi mẹ nằm trên bàn. Mẹ nào ra mặt 1 thì thành con. Con nào ra mặt 1, 2 hoặc 3 thì ra khỏi cuộc chơi và thành một nguyên tử bền.

::: example ex:clk-two-steps (Sáu mươi mẹ)
Trong mỗi vòng, một phần sáu số mẹ biến đổi, và một nửa số con ra đi. Một con mới sinh phải đợi đến vòng sau. Tính trung bình:

- *Vòng 1:* 10 mẹ biến đổi. Có 50 mẹ và 10 con.
- *Vòng 2:* một phần sáu của 50 là 8,33, và một nửa của 10 con ra đi. Có 41,67 mẹ và $10 - 5 + 8{,}33 = 13{,}33$ con.
- *Vòng 3:* 6,94 đến và 6,67 đi. Có 13,61 con.
- *Vòng 4:* 5,79 đến và 6,81 đi. Có 12,59 con.

Vòng thứ ba có nhiều con nhất. Trước đó, số đến nhiều hơn số đi, sau đó số đi nhiều hơn số đến. *Ở đỉnh, hai dòng bằng nhau, hoặc gần bằng nhau đến mức những vòng trọn vẹn cho phép.*
:::

::: figure fig:clk-two-steps-numbers {fig=p10-03-two-steps-in-numbers width=1}
Trò chơi trong mười vòng, tính trung bình của nhiều ván. Mỗi dải là một vòng, và nó dài 60 nguyên tử. Phần giữa, tức các con, dài nhất ở vòng 3.
:::

## Hai phương trình {#sec:clk-two-equations}

Bây giờ thì không có vòng nữa. Các mẹ theo định luật bạn đã biết. Các con có một phần thu và một phần mất, mỗi phần với hằng số riêng:

$$ \frac{\mathrm{d}N_1}{\mathrm{d}t} = -\lambda_1 N_1, \qquad \frac{\mathrm{d}N_2}{\mathrm{d}t} = \lambda_1 N_1 - \lambda_2 N_2. $$ {#eq:clk-two-rules}

Hãy đọc phương trình thứ hai như một cái bồn tắm (@fig:clk-bath). Bồn trên chảy xuống bồn dưới, và bồn dưới có lỗ thoát riêng của mình.

::: figure fig:clk-bath {fig=p10-03-bath-with-two-drains width=1}
Hai bồn, bồn này ở trên bồn kia. Bồn trên không bao giờ được rót thêm. Bồn dưới nhận những gì bồn trên mất, và mất đi qua lỗ thoát riêng. Mực nước của nó cao nhất vào lúc hai dòng bằng nhau.
:::

F1 đã giải một cặp như vậy bằng một mẹo (@der:req-chain). Đây là một cách khác, đi theo từng nguyên tử.

::: derivation der:clk-daughter (Số con ở một lúc bất kì) {lean="none: một tổng trên các lần sinh, với tích phân của F1"}
Bắt đầu với $N_1(0)$ mẹ và chưa có con nào.

1. *Sinh ra.* Trong một khoảng thời gian ngắn $\mathrm{d}s$ quanh lúc $s$, số con sinh ra là $\lambda_1 N_1(0)\,\mathrm{e}^{-\lambda_1 s}\,\mathrm{d}s$.
2. *Sống sót.* Một con sinh ra lúc $s$ vẫn còn đó ở lúc muộn hơn $t$ với xác suất $\mathrm{e}^{-\lambda_2(t-s)}$. Đồng hồ của con bắt đầu lúc chính con sinh ra, và mẹ đã đợi bao lâu thì cũng không khác gì.
3. *Cộng mọi lần sinh.* Cộng trên mọi lúc từ 0 đến $t$:
$$ N_2 = \lambda_1 N_1(0)\,\mathrm{e}^{-\lambda_2 t}\int_0^t \mathrm{e}^{(\lambda_2-\lambda_1)s}\,\mathrm{d}s. $$ {#eq:clk-births}
4. *Tích phân* là $\left(\mathrm{e}^{(\lambda_2-\lambda_1)t} - 1\right)/(\lambda_2-\lambda_1)$, theo @eq:are-exp. Nhân ra, và @eq:clk-daughter hiện ra trước mắt.

*Đã dùng những gì:* hai xác suất không đổi, mỗi mẹ thành một con, và không có gì từ bên ngoài thêm vào hay lấy đi.
:::

$$ N_2 = N_1(0)\,\frac{\lambda_1}{\lambda_2-\lambda_1}\left(\mathrm{e}^{-\lambda_1 t} - \mathrm{e}^{-\lambda_2 t}\right). $$ {#eq:clk-daughter}

Hãy thử nó ở hai đầu. Lúc $t = 0$ cả hai hàm mũ đều bằng 1, và không có con nào. Sau nhiều chu kì bán rã cả hai đều bằng 0, và lại không có con nào. Ở giữa là một ngọn đồi. Nếu hai hằng số bằng nhau, công thức cho không chia cho không, và F1 có cách thoát ra (@sec:req-equal).

## Đỉnh đồi {#sec:clk-top}

Ở đỉnh, $N_2$ không tăng cũng không giảm. Theo quy tắc thứ hai của @eq:clk-two-rules, điều này nghĩa là $\lambda_1 N_1 = \lambda_2 N_2$. Bằng lời: *ở đỉnh, độ phóng xạ của con bằng đúng độ phóng xạ của mẹ.* Thời điểm ấy suy ra từ hai hằng số (@exr:clk-equal-at-the-top):

$$ t_\mathrm{max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2-\lambda_1}. $$ {#eq:clk-top}

::: example ex:clk-six-and-three (Sáu giờ và ba giờ)
Một nghìn mẹ có chu kì bán rã 6 giờ, và con có chu kì bán rã 3 giờ. Khi nào có nhiều con nhất, và là bao nhiêu?

*Hằng số:* $\lambda_1 = 0{,}1155$ và $\lambda_2 = 0{,}2310$ mỗi giờ, cái này gấp đôi cái kia.

*Thời điểm:* $t_\mathrm{max} = 0{,}6931/0{,}1155 = 6{,}0$ h.

*Số lượng:* phân số ở phía trước bằng 1. Sau 6 h, một hàm mũ là 1/2, sau một chu kì bán rã, và hàm kia là 1/4, sau hai chu kì. Vậy $N_2 = 1000\times(1/2 - 1/4) = 250$.

*Kiểm tra.* Có 500 mẹ, 250 con và do đó 250 nguyên tử bền, tổng cộng 1000. Các mẹ có $500\times 0{,}1155 = 58$ phân rã mỗi giờ, còn các con có $250\times 0{,}2310 = 58$. Chúng bằng nhau, như phải thế ở đỉnh.
:::

::: figure fig:clk-daughter-curve {fig=p10-03-daughter-rises-and-falls width=1 interactive=daughter-rises-and-falls}
Mẹ, con và nguyên tử bền với chu kì bán rã 6 h và 3 h. Cả ba cộng lại luôn giữ ở mức 1000. Trên trang web, bạn có thể đổi cả hai chu kì bán rã và nhìn đỉnh di chuyển. Một mô hình với các con số tự chọn.
:::

## Cuối cùng thì ai giữ nhịp? {#sec:clk-pace}

Đợi đủ lâu, và một trong hai hàm mũ của @eq:clk-daughter đã tắt hẳn. Hàm chậm hơn ở lại, và nó giữ nhịp.

- *Mẹ chậm hơn.* Khi ấy con giảm theo chu kì bán rã của mẹ, dù chu kì của chính con ngắn hơn. Con sống theo kiểu làm ngày nào ăn ngày ấy: vừa được tạo ra là đi ngay. Tỉ số của hai độ phóng xạ dừng ở $\lambda_2/(\lambda_2-\lambda_1)$. Với 24 h và 3 h, đó là 1,14.
- *Con chậm hơn.* Khi ấy mẹ chẳng bao lâu là hết, và con giảm theo đồng hồ của chính mình. Mẫu đã trở thành một mẫu của con.

Vậy một chu kì bán rã đọc ở cuối đường cong là của nuclit *chậm nhất* trong dãy, và nó không nói đó là nuclit nào. F1 đã thấy cùng cái bẫy ấy ở các phản ứng (@sec:req-swap). Cần nhìn thêm lần nữa, ở đầu đường cong hoặc ở loại tia.

::: figure fig:clk-check-top {fig=p10-03-check-top-of-the-daughter width=1}
Một mẹ và một con, dùng cho @chk:clk-top. Đường cong của con có đỉnh ở P. Các con số là tự nghĩ ra.
:::

::: check chk:clk-top
1. Ở điểm P trên @fig:clk-check-top, những điều nào đúng? *(a)* Số mẹ bằng số con. *(b)* Cả hai có cùng độ phóng xạ. *(c)* Không còn con nào được tạo ra nữa.
2. Ở bên trái P, độ phóng xạ nào lớn hơn, của mẹ hay của con?
3. Ở đây mẹ có chu kì bán rã 8 h và con có 2 h. Cuối cùng cả hai đường cong giảm theo chu kì bán rã nào?
4. Một máy đếm kêu lách tách cho phân rã của cả hai. Tốc độ đếm của nó giảm ngay từ đầu, hay lúc đầu tăng lên? Hãy nghĩ đến vài phút đầu tiên.
:::
