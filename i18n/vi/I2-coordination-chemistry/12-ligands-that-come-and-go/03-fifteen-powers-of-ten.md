---
title: Mười lăm luỹ thừa của mười
source: content/I2-coordination-chemistry/12-ligands-that-come-and-go/03-fifteen-powers-of-ten.md
source_hash: 256a3de6
translator: agent:vi-2026-12
reviewed_by: ""
---

Muốn so các kim loại cho công bằng, hãy cho chúng cùng một phối tử và cùng một việc. Tự nhiên đã bày sẵn thí nghiệm này: ion nào trong số chúng cũng ở trong nước và đổi một phân tử nước lấy một phân tử nước khác. Ngoài ra không có gì xảy ra. Mọi hằng số bền đều đứng ngoài cuộc, vì phức chất trước và sau là một.

## Từ một hằng số đến một thời gian {#sec:exg-time}

Một bài báo cho hằng số tốc độ của nickel(II) là 32 000 s⁻¹. Một phân tử nước ở đó bao lâu?

::: derivation der:exg-time-from-constant (Thời gian ở lại trung bình, tính từ hằng số tốc độ) {lean="none: hai dòng với một tích phân, đã được chương trình của chương kiểm tra"}
Hãy đánh dấu một phân tử nước trên mỗi ion trong $N_0$ ion. Trong khoảng thời gian ngắn $\mathrm{d}t$, một phần $k\,\mathrm{d}t$ của các phân tử mang dấu rời đi. Số còn lại là

$$N(t) = N_0\,\mathrm{e}^{-kt}$$

*Chu kì bán huỷ.* Còn lại một nửa khi $kt = \ln 2$, nên

<!-- chb:allow I001 0,693 là số thập phân có dấu phẩy, công thức giống hệt bản tiếng Anh -->
$$t_{1/2} = \frac{\ln 2}{k} = \frac{0{,}693}{k}$$

*Thời gian ở lại trung bình.* Hãy cộng thời gian ở lại của mọi phân tử mang dấu. Ở mỗi thời điểm còn $N(t)$ phân tử, và mỗi phân tử ấy góp $\mathrm{d}t$ vào tổng. Tổng là diện tích dưới đường cong,

$$\int_0^\infty N_0\,\mathrm{e}^{-kt}\,\mathrm{d}t = \frac{N_0}{k}$$

và chia cho số phân tử thì được

$$\tau = \frac{1}{k}$$

Thời gian ở lại trung bình dài hơn chu kì bán huỷ 1,44 lần. Sau một chu kì bán huỷ thì một nửa đã đi, nhưng trong nửa kia có những phân tử ở lại nhiều chu kì bán huỷ nữa, và chúng kéo số trung bình lên. Sau một thời gian ở lại trung bình thì còn 37 phần trăm.
:::

Với nickel, $\tau = 1/32\,000$ s $= 31$ µs, và chu kì bán huỷ là 22 µs. Các hằng số trong phần này tính cho *một* phân tử nước chọn sẵn. Ion có sáu phân tử, nên việc một phân tử *nào đó* của nó đổi chỗ thì xảy ra thường gấp sáu lần.

## Chiếc đồng hồ có mười lăm vạch {#sec:exg-clock}

::: figure fig:exg-clock {fig=i2-12-clock-of-fifteen-powers width=1 interactive=fast-as-you-like}
Thời gian ở lại trung bình của một phân tử nước trên mười ba ion kim loại ở 25 °C. Mỗi bậc của thang gấp mười lần bậc trước. Ở dưới là những khoảng thời gian bạn quen biết.
:::

Đây là các con số. Hằng số của chín ion nằm trong một bảng [@mejiarodriguez2023]. Bốn ion còn lại lấy từ bài tổng quan của Helm và Merbach, trong đó họ ghi thời gian ở lại trung bình [@helmmerbach2019]. Cột cuối do chúng tôi tính bằng công thức Eyring.

| Ion | Số electron d | $k$, s⁻¹ | Thời gian ở lại trung bình $\tau$ | Hàng rào, kJ/mol |
| --- | --- | --- | --- | --- |
| $\ce{Cu^2+}$ | 9 | 5,7 × 10⁹ | 0,18 ns | 17 |
| $\ce{Cr^2+}$ | 4 | hơn 1,2 × 10⁸ | dưới 8 ns | dưới 27 |
| $\ce{Mn^2+}$ | 5 | 2,1 × 10⁷ | 48 ns | 31 |
| $\ce{Fe^2+}$ | 6 | 4,4 × 10⁶ | 0,23 µs | 35 |
| $\ce{Co^2+}$ | 7 | 3,2 × 10⁶ | 0,31 µs | 36 |
| $\ce{Ni^2+}$ | 8 | 3,2 × 10⁴ | 31 µs | 47 |
| $\ce{V^3+}$ | 2 | 500 | 2,0 ms | 58 |
| $\ce{Fe^3+}$ | 5 | 160 | 6,3 ms | 60 |
| $\ce{V^2+}$ | 3 | 91 | 11 ms | 62 |
| $\ce{Al^3+}$ | 0 | khoảng 1 | khoảng 1 s | 73 |
| $\ce{Cr^3+}$ | 3 | 2,4 × 10⁻⁶ | 4,8 ngày | 105 |
| $\ce{Rh^3+}$ | 6 | 2,1 × 10⁻⁹ | 15 năm | 123 |
| $\ce{Ir^3+}$ | 6 | 1,1 × 10⁻¹⁰ | 300 năm | 130 |

<!-- chb:allow N007 the stays, constants and barriers that the two papers do not print are computed here from those they do -->

::: example ex:exg-chromium-waits (Chromium(III) thì chờ)
*Câu hỏi.* $k = 2{,}4 \times 10^{-6}$ s⁻¹. Thời gian ở lại trung bình, chu kì bán huỷ và hàng rào là bao nhiêu?

*Thời gian ở lại trung bình.* $1/(2{,}4 \times 10^{-6}) = 4{,}2 \times 10^5$ s. Một ngày có 86 400 s, vậy là 4,8 ngày.

*Chu kì bán huỷ.* $0{,}693 \times 4{,}8 = 3{,}3$ ngày.

*Hàng rào.* 1 s⁻¹ ứng với 73,0 kJ/mol. Hằng số này nhỏ hơn 5,62 luỹ thừa của mười, mỗi luỹ thừa đáng giá 5,71 kJ/mol: $73{,}0 + 5{,}62 \times 5{,}71 = 105$ kJ/mol.

*Một phòng thí nghiệm khác.* Năm 1950, Hunt và Taube dùng oxygen đánh dấu và tìm được chu kì bán huỷ khoảng 40 giờ [@hunttaube1950; @begun1959]. Đó là 1,7 ngày, bằng một nửa của ta. Giữa hai con số là những dung dịch khác nhau và nhiều năm. Trên thang mười lăm luỹ thừa của mười, chênh nhau hai lần chỉ là một phần ba của một bậc.
:::

::: example ex:exg-copper-does-not (Đồng(II) thì không)
*Câu hỏi.* Cũng hỏi như thế, với $k = 5{,}7 \times 10^9$ s⁻¹.

*Thời gian ở lại trung bình.* $1{,}8 \times 10^{-10}$ s, tức là 0,18 ns, và chu kì bán huỷ là 0,12 ns.

*Hàng rào.* $73{,}0 - 9{,}76 \times 5{,}71 = 17{,}3$ kJ/mol. Tiếng ồn của nhiệt ở 25 °C là $RT = 2{,}5$ kJ/mol. Hàng rào cao bảy lần $RT$ thì lúc nào cũng có kẻ trèo qua.
:::

::: example ex:exg-ratio (Thế là bao nhiêu?)
*Câu hỏi.* Trong lúc chromium đổi một phân tử nước thì đồng đổi bao nhiêu lần?

*Con số.* $5{,}7 \times 10^9 / 2{,}4 \times 10^{-6} = 2{,}4 \times 10^{15}$.

*Nói bằng lời.* Cứ cho là đồng mất một giây cho một lần đổi. Khi ấy chromium mất $2{,}4 \times 10^{15}$ giây, tức là 75 triệu năm. Bảy mươi lăm triệu năm trước còn có khủng long.

*Dự đoán của bạn.* Nếu bạn viết "hơn một triệu" thì bạn đúng, nhưng quá dè dặt đến chín luỹ thừa của mười. Hầu như không ai đoán được điều này.
:::

::: figure fig:exg-barriers {fig=i2-12-barrier-of-nine-ions width=1}
Vẫn chín ion ấy, vẽ thành độ cao, tất cả lấy từ bảng trên. Mười lăm luỹ thừa của mười về thời gian là 88 kJ/mol về độ cao. Chừng ấy bằng một phần tư một liên kết mạnh giữa hai nguyên tử.
:::

Hàng rào cho thấy vì sao thang này rộng đến thế. Đèo của chromium chỉ cao gấp sáu lần đèo của đồng, không hơn. Nhưng độ cao nằm ở số mũ, và số mũ thì biến bậc thềm thành núi.

## Điện tích và kích thước {#sec:exg-charge-size}

Ý nghĩ đầu tiên: điện tích của ion giữ nước lại. Vậy điện tích lớn hơn và khoảng cách ngắn hơn phải làm cho sự thay đổi chậm đi.

::: figure fig:exg-charge-size {fig=i2-12-charge-and-size width=1}
Thời gian ở lại trung bình theo khoảng cách từ kim loại đến oxygen. Các khoảng cách đo trong tinh thể: các ion có hai điện tích trong một họ muối [@cod2310445; @cod2310448; @cod2204139; @cod2009678], các ion có ba điện tích trong hai muối khác [@cod2102039; @cod4343663]. Mỗi thanh đi từ khoảng cách ngắn nhất đến dài nhất trong tinh thể.
:::

Ý nghĩ ấy tốt. Manganese(II) và sắt(III) có *cùng* năm electron trong năm orbital. Ion thứ nhất có hai điện tích và các nguyên tử oxygen ở cách 215 đến 220 pm, ion thứ hai có ba điện tích và oxygen ở cách 197 đến 201 pm. Nước ở lại trên sắt(III) lâu hơn 130 000 lần. Al³⁺ nhỏ và có ba điện tích thì giữ nước được một giây.

Rồi ý nghĩ ấy hỏng, hai lần. Chromium(III) có cùng điện tích với sắt(III), nước của nó chỉ gần hơn một chút, ở 196 pm. Vậy mà nó chậm hơn gần tám luỹ thừa của mười. Và hãy nhìn vanadium. Ở V²⁺, nước ở lại *lâu hơn* ở V³⁺, 11 ms so với 2 ms, dù điện tích nhỏ hơn. Bài tổng quan nói rằng ở đây thứ tự thông thường bị đảo ngược, và làm nên điều đó là các electron nằm trong trường của các phối tử [@helmmerbach2019].

V²⁺ và Cr³⁺ có gì chung? Hãy nhìn cột thứ hai của bảng.

## Đo một nanô giây bằng cách nào {#sec:exg-measure}

Không ai lấy được một phức chất ra khỏi cốc trong một nanô giây. Với chromium thì được: nước đánh dấu, thỉnh thoảng một mẫu, một cái cân cho các đồng vị. Dưới một phút thì cách này hết tác dụng.

Khi đó phải nhờ đến nam châm. Trong máy đo phổ, oxygen-17 của một phân tử nước ngân lên một nốt, và nước bị giữ ngân một nốt hơi khác với nước tự do. Khi phân tử rời đi thì nốt ấy đứt ngang. Một nốt chỉ kéo dài trong chốc lát thì không có độ cao rõ ràng: vạch của nó có bề rộng

$$\Delta\nu = \frac{k}{\pi}$$

chừng nào sự thay đổi còn chậm so với khoảng cách giữa hai nốt (@sec:exh-slow-middle-fast).

::: figure fig:exg-nanosecond {fig=i2-12-how-a-nanosecond-is-measured width=1}
Cùng một vạch với ba hằng số trao đổi, tính bằng máy. Ở 10 s⁻¹, sự trao đổi làm nó rộng 3 Hz, ở 100 s⁻¹ là 32 Hz, ở 1000 s⁻¹ là 318 Hz. Lần nào diện tích cũng như nhau.
:::

Vậy một vạch rộng là một chiếc đồng hồ. Với các ion nhanh, vạch rộng quá không nhìn thấy được nữa, và người ta phải xem vạch của nước *tự do* đổi ra sao vì những lần nó ghé qua kim loại. Bằng cách ấy, Merbach và nhóm của ông đã lấp gần đầy chiếc đồng hồ [@helmmerbach2019]. Phương pháp này thuộc về A2.

::: check chk:exg-time-from-k
@fig:exg-check-time cho hằng số của bốn phối tử trên những ion do chúng tôi đặt ra.

1. Hãy điền thời gian ở lại trung bình và chu kì bán huỷ cho từng phối tử.
2. Trường hợp nào bạn theo dõi được bằng cách lấy mẫu và bấm giờ?
3. Hãy xếp bốn hàng rào theo thứ tự mà không tính chúng.
4. Trong bốn trường hợp có một cái nhanh gấp mười lần một cái khác. Ở 25 °C, hai hàng rào ấy cách nhau bao nhiêu kJ/mol?
:::

::: figure fig:exg-check-time {fig=i2-12-check-time-from-k width=1}
Dành cho @chk:exg-time-from-k.
:::

**Nhìn lại.** Một phối tử, một việc, và các ion trong một hàng của bảng tuần hoàn trải ra trên mười lăm luỹ thừa của mười. Thêm rhodium và iridium thì gần hai mươi. Điện tích và kích thước giải thích được một phần. Phần còn lại là chuyện của các electron.
