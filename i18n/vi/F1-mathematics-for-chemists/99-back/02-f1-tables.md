---
title: Bảng tra
source: content/F1-mathematics-for-chemists/99-back/02-f1-tables.md
source_hash: a8ca50da
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi quy tắc của tập này, ở cùng một chỗ. Mỗi bảng ghi mục giải thích quy tắc. Quy tắc mà không có lí do thì rất mau quên, nên khi thấy quy tắc nào lạ, hãy quay lại mục ấy. Trong bốn bảng đầu, các chữ $a$, $b$, $n$ và $x$ là những số không có đơn vị, hoặc là những đại lượng có đơn vị khớp nhau.

## Các quy tắc của logarit

Với $a > 0$ và $b > 0$. Tất cả cũng đúng y như vậy cho $\log_{10}$.

| Quy tắc | Nói bằng lời | Ở đâu |
| -------------------------- | ------------------------------------- | -------- |
| $\ln(ab) = \ln a + \ln b$ | tích thành tổng | @eq:lgs-product |
| $\ln(a/b) = \ln a - \ln b$ | thương thành hiệu | @eq:lgs-quotient |
| $\ln a^n = n\ln a$ | số mũ xuống đứng trước làm thừa số | @eq:lgs-power |
| $\ln 1 = 0$, $\ln\mathrm{e} = 1$ | hai giá trị để thử một quy tắc | @sec:the-number-e |
| $\ln x = 2{,}302585\,\log_{10} x$ | từ logarit này sang logarit kia | @eq:lgs-change |
| $\mathrm{e}^{\ln x} = x$ và $\ln\mathrm{e}^{x} = x$ | cái này gỡ cái kia ra | @sec:the-number-e |

Không có quy tắc nào cho $\ln(a + b)$. Nếu bạn thấy mình đang viết một quy tắc như thế, hãy dừng lại: $\ln(1 + 1)$ là 0,693, còn $\ln 1 + \ln 1$ bằng không.

## Độ dốc, và hoá học bên trong

| Đại lượng | Độ dốc của nó | Bạn dùng nó cho |
| ---------------- | -------------------- | ------------------------------------------ |
| $x^n$ | $n\,x^{n-1}$ | bề mặt của một hạt, áp suất của một khí @eq:slo-power |
| $1/x$ | $-1/x^2$ | khí trong ống tiêm @eq:slo-gas |
| $\mathrm{e}^{x}$ | $\mathrm{e}^{x}$ | sự lớn lên mà tốc độ bằng chính lượng đang có @eq:slo-exp |
| $\mathrm{e}^{-kt}$ | $-k\,\mathrm{e}^{-kt}$ | sự phân rã, phản ứng bậc nhất @eq:slo-decay-rate |
| $\ln x$ | $1/x$ | độ biến thiên tương đối @eq:slo-ln |
| $\ln c$ | $(1/c)\,\mathrm{d}c/\mathrm{d}t$ | phần phản ứng trong mỗi giây @eq:slo-relative |
| $\ln k$, theo $T$ | $E_\mathrm{a}/(R\,T^2)$ | trong nước ấm thì nhanh hơn bao nhiêu @eq:slo-arrhenius |

Và ba cách ghép chúng lại:

| Ghép thành | Độ dốc | Ở đâu |
| ------------------ | ------------------------------------------ | -------- |
| tổng $f + g$ | các độ dốc cộng lại | @eq:slo-sum |
| tích $f\,g$ | độ dốc của $f$ nhân $g$, cộng $f$ nhân độ dốc của $g$ | @eq:slo-product |
| $y$ theo $u$ theo $x$ | $(\mathrm{d}y/\mathrm{d}u) \times (\mathrm{d}u/\mathrm{d}x)$ | @eq:slo-chain |

## Độ dốc khi giữ yên một thứ

Một đại lượng có hai biến thì có hai độ dốc, và chữ nhỏ ở dưới cho biết biến nào đứng yên (@def:var-partial).

| Quy tắc | Nói bằng lời | Ở đâu |
| ------------------------------------------ | ------------------------------------- | -------- |
| $\mathrm{d}f = (\partial f/\partial x)_y\,\mathrm{d}x + (\partial f/\partial y)_x\,\mathrm{d}y$ | các thay đổi nhỏ cộng lại | @eq:var-total |
| $(\partial p/\partial T)_V = \alpha_V/\kappa_T$ | một chai đậy kín, tính từ hai bảng số của chai để ngỏ | @eq:var-bottle |
| độ dốc của $a$ theo $y$ bằng độ dốc của $b$ theo $x$ | khi ấy $a\,\mathrm{d}x + b\,\mathrm{d}y$ thuộc về một hàm trạng thái | @eq:var-exact-test |
| $C_p - C_V = nR$ | công của khí lí tưởng khi ấm lên một kelvin | @eq:var-cp-cv |
| cả hai độ dốc bằng không | điểm thấp nhất, điểm cao nhất, hoặc một cái đèo | @eq:var-flat-point |
| $ac > b^2$, với $a > 0$ | điểm phẳng là đáy của một cái bát | @thm:var-bowl-or-pass |

## Diện tích, và hoá học bên trong

| Diện tích | Giá trị của nó | Bạn dùng nó cho |
| -------------------- | -------------------- | -------------------------------------- |
| $\int_a^b f\,\mathrm{d}x$ | $F(b) - F(a)$, nếu $F$ có độ dốc là $f$ | tất cả các hàng sau @eq:are-ends |
| $\int_a^b x^n\,\mathrm{d}x$, trừ $n = -1$ | $(b^{n+1} - a^{n+1})/(n + 1)$ | nhiệt tính từ nhiệt dung @eq:are-power |
| $\int_a^b (1/x)\,\mathrm{d}x$ | $\ln(b/a)$ | công của một khí, phản ứng bậc nhất @eq:are-log |
| $\int_a^b \mathrm{e}^{kx}\,\mathrm{d}x$ | $(\mathrm{e}^{kb} - \mathrm{e}^{ka})/k$ | điện tích của một dòng điện yếu dần @eq:are-exp |
| $\int_0^\infty \mathrm{e}^{-kt}\,\mathrm{d}t$ | $1/k$ | thời gian sống trung bình @eq:are-endless |
| diện tích của hình chuông có độ cao $h$ và độ rộng $\sigma$ | $2{,}507\,h\,\sigma$ | một đỉnh trong sắc kí đồ @eq:are-gauss |
| cũng hình ấy, với độ rộng $w$ ở nửa độ cao | $1{,}064\,h\,w$ | một đỉnh và một cây thước @eq:are-half-width |

Với một bảng số đọc, hãy dùng quy tắc hình thang @eq:are-trapezoid. Chia đôi bước rồi tính lại. Hiệu của hai kết quả cho bạn biết sai số @eq:are-better.

## Những số hạng đầu của sáu hàm số

Ở gần $x = 0$. Hãy lấy tiếp tuyến, hoặc tiếp tuyến cùng với số hạng bình phương. Nếu $x$ nhỏ so với 1 thì số hạng kế tiếp cho bạn biết mình sai bao nhiêu (@sec:one-more-term).

| Hàm số | Tiếp tuyến | Thêm số hạng bình phương | Số hạng kế tiếp | Bạn dùng nó cho |
| ----------- | ----------- | ------------- | ----------- | ------------------- |
| $\mathrm{e}^x$ | $1 + x$ | $1 + x + x^2/2$ | $+x^3/6$ | sự phân rã ngay sau lúc bắt đầu |
| $\ln(1 + x)$ | $x$ | $x - x^2/2$ | $+x^3/3$ | một thay đổi nhỏ tính bằng phần trăm |
| $\sqrt{1 + x}$ | $1 + x/2$ | $1 + x/2 - x^2/8$ | $+x^3/16$ | pH của một acid yếu |
| $1/(1 + x)$ | $1 - x$ | $1 - x + x^2$ | $-x^3$ | sự pha loãng |
| $\sin x$ | $x$ | $x$ | $-x^3/6$ | các góc nhỏ, tính bằng radian |
| $\cos x$ | $1$ | $1 - x^2/2$ | $+x^4/24$ | một liên kết xoay đi một chút |

## Các phương trình tốc độ và đường cong của chúng

Một chất có nồng độ $c$, lúc đầu là $c_0$ (@sec:other-single-equations):

| Điều xảy ra | Quy tắc cho độ dốc | Đường cong | Đi được nửa đường sau |
| -------------- | ------------------ | ------------------------ | ---------------- |
| bậc nhất | $-k\,c$ | $c_0\,\mathrm{e}^{-kt}$ | $\ln 2/k$, lần nào cũng vậy |
| bậc hai | $-k_\mathrm{II}\,c^2$ | $c_0/(1 + k_\mathrm{II}c_0t)$ | $1/(k_\mathrm{II}c_0)$, lần sau lâu gấp đôi |
| A thành B rồi trở lại, viết cho $[\mathrm{B}]$ | $k_\mathrm{f}[\mathrm{A}] - k_\mathrm{r}[\mathrm{B}]$ | dừng ở $k_\mathrm{f}\,c_0/(k_\mathrm{f} + k_\mathrm{r})$ @eq:req-approach | $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$ |
| một bể có dòng chảy qua, nước ở trong bể trung bình một thời gian $\tau$ | $c_\mathrm{in}/\tau - (1/\tau + k)\,c$ | dừng ở $c_\mathrm{in}/(1 + k\tau)$ @eq:req-approach | $\ln 2/(1/\tau + k)$ |

Hai bước nối nhau, $\ce{A -> B -> C}$, lúc đầu chỉ có A (@sec:two-steps-in-a-row):

| Bạn hỏi gì | Câu trả lời | Ở đâu |
| ------------------------ | ---------------------------------------- | -------- |
| B vào thời điểm $t$ | $[\mathrm{A}]_0\,k_1\,(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t})/(k_2 - k_1)$ | @eq:req-chain |
| cũng thế, khi $k_1 = k_2 = k$ | $[\mathrm{A}]_0\,kt\,\mathrm{e}^{-kt}$ | @eq:req-equal |
| lúc có nhiều B nhất | $\ln(k_2/k_1)/(k_2 - k_1)$ | @eq:req-tmax |

Với mọi phương trình tốc độ khác, hãy để máy tính đi bằng những bước nhỏ, theo các quy tắc ở bảng kế tiếp.

## Tìm con số bằng các bước

| Bạn tìm gì | Quy tắc | Bạn mất gì, được gì | Ở đâu |
| ------------------ | ------------------------------------ | -------------------------------- | -------- |
| một nghiệm của $F$ | thử điểm giữa, giữ nửa có chứa nghiệm | mười lần chia đôi cho thêm ba chữ số, và cách này không bao giờ hỏng | @sec:num-halving |
| cũng thế, nhanh hơn | $x_{n+1} = x_n - F(x_n)/F'(x_n)$ | ở gần nghiệm, số chữ số đúng tăng gấp đôi sau mỗi bước; bắt đầu ở chỗ xấu thì có thể đi lạc đến bất cứ đâu | @eq:num-newton |
| đường cong, khi biết độ dốc | $y$ mới = $y$ cũ + $\Delta t$ nhân độ dốc | bước còn một nửa, sai số còn một nửa | @eq:num-euler |
| cũng thế, tốt hơn | trung bình của độ dốc ở hai đầu bước | bước còn một nửa, sai số còn một phần tư | @sec:num-heun |
| cũng thế, khi có một phần nhanh bên trong | độ dốc ở *cuối* bước | mỗi bước phải giải một phương trình | @eq:num-backward |

Với một sự phân rã, bước tiến cần $k\,\Delta t < 2$ @eq:num-stable. Nếu không, các bước văng đi mỗi lúc một xa.

## Con số này có tin được không?

@fig:f1-number-test là một tấm thẻ cho lúc bạn làm xong một bài tập. Nó hỏi năm câu, và không câu nào mất quá một phút. Hãy chép lại và để cạnh máy tính bỏ túi.

::: figure fig:f1-number-test {fig=f1-00-number-test width=1}
Năm phép thử cho một con số bạn vừa tính xong. Con số nào trượt một phép thử thì con số ấy sai. Con số qua được cả năm vẫn có thể sai, nhưng phải cố lắm mới sai được như thế.
:::

Giả sử một người bạn hoà tan 0,50 mol muối trong 250 mL nước, rồi nói với bạn rằng nồng độ là 125 mol/L. Hoặc giả sử có ai đó tính xem A còn lại bao nhiêu. Tấm thẻ nói thế này:

| Phép thử | Một lỗi mà nó bắt được | Học ở |
| -------- | -------------------------------------------------- | -------- |
| Đơn vị | $0{,}50 \times 250$ cho mol nhân mL chứ không cho mol/L | Chương 1 |
| Độ lớn | 125 mol/L: một lít nước tinh khiết chỉ có 55 mol phân tử | Chương 2 |
| Hai đầu | $c = c_0\,\mathrm{e}^{kt}$ tăng mãi không thôi, mà A thì không thể | Chương 5 và 7 |
| Đi ngược lại | bạn lấy $k = 1/t_{1/2}$; sau một chu kì bán huỷ còn 37 phần trăm, trong khi phải còn 50 | Chương 7 và 12 |
| Hai lần | độ dốc tính từ hai điểm và độ dốc tính từ mọi điểm khác xa nhau | Chương 4 và 13 |

Rồi hãy hỏi thêm một điều: *con số này chắc đến đâu?* Một kết quả không tốt hơn số đọc kém nhất làm ra nó. Đừng viết nhiều chữ số hơn số chữ số mà bạn bênh vực được, và Chương 4 cùng Chương 11 nói cách đếm chúng.
