---
title: Hằng số còn tuỳ
source: content/A1-quantitative-analysis/07-complexes-and-hard-water/02-the-constant-that-depends.md
source_hash: 819381eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bảng hằng số, calcium và EDTA đứng với $K = 10^{10{,}69}$. Một người bạn của bạn lấy con số này, cho EDTA vào nước cứng ở pH 4, và phần lớn những gì anh cho vào vẫn tự do. Anh kiểm tra cái chai, cái bảng và calcium. Cả ba đều đúng.

## Những bàn tay đang bận {#sec:edt-protons}

Hằng số trong bảng thuộc về $\ce{Y^4-}$, cái càng có sáu bàn tay trống. Trong một cái bình, bao nhiêu EDTA là như thế?

EDTA là một acid có nhiều proton. Bốn proton nằm trên các oxygen của những cánh tay và hai nằm trên các nitơ. Sáu hằng số là p$K_\mathrm{a}$ = 0,0; 1,5; 2,0; 2,66; 6,16 và 10,24 [@harveyformation2026; @harveyedta2026]. Bốn proton đầu rời đi khi nước còn chua. Hai proton cuối được giữ trên các nitơ, và một trong hai bám đến tận pH 10. Proton ngồi đúng vào chỗ mà kim loại sẽ ngồi (@fig:edt-compete). Vậy cái càng có hai người gọi, kim loại và proton, mà chỉ có sáu bàn tay.

::: figure fig:edt-compete {fig=a1-07-proton-and-metal-compete width=1}
Cùng một lượng calcium và cùng một lượng EDTA ở pH 5 và ở pH 10. Ở pH 5, cả hai nitơ của gần như mọi cái càng tự do đều giữ một proton. Mỗi cái càng trong hình thay cho 5 phần trăm của EDTA, tất cả là 2 mmol/L, và nước không được vẽ.
:::

Với cái thang của Chương 4, tỉ phần của mỗi dạng tìm ra rất nhanh (@eq:spc-shares). Ta chỉ cần tỉ phần cuối cùng, tỉ phần $\alpha$ của $\ce{Y^4-}$ trong toàn bộ EDTA không giữ kim loại.

| pH | tỉ phần $\alpha$ của $\ce{Y^4-}$ | $\log_{10}\alpha$ |
| --- | --: | --: |
| 3 | $2{,}7 \times 10^{-11}$ | $-10{,}58$ |
| 4 | $3{,}8 \times 10^{-9}$ | $-8{,}42$ |
| 5 | $3{,}7 \times 10^{-7}$ | $-6{,}43$ |
| 6 | $2{,}3 \times 10^{-5}$ | $-4{,}63$ |
| 7 | $5{,}0 \times 10^{-4}$ | $-3{,}30$ |
| 8 | $5{,}6 \times 10^{-3}$ | $-2{,}25$ |
| 9 | 0,054 | $-1{,}26$ |
| 10 | 0,365 | $-0{,}44$ |
| 11 | 0,85 | $-0{,}07$ |
| 12 | 0,98 | $-0{,}01$ |

Ở pH 4, trong 260 triệu cái càng tự do chỉ có một cái còn trống cả sáu bàn tay (@fig:edt-share). Đó là chuyện đã xảy ra với bạn của bạn.

::: figure fig:edt-share {fig=a1-07-share-of-y4 width=1}
Tỉ phần của $\ce{Y^4-}$ theo pH. Bên trái, trục chia theo luỹ thừa của mười. Trên trục thường ở bên phải, bạn không thấy gì cả ở dưới pH 8.
:::

## Mỗi pH một hằng số {#sec:edt-conditional}

Bây giờ bạn có thể mang sáu proton đi qua từng phép tính. Không ai làm thế. Người ta làm một lần, cho pH của dung dịch đệm, và đặt kết quả vào hằng số.

::: definition def:edt-conditional-constant (Hằng số bền điều kiện) {lean="none: một định nghĩa; phép biến đổi nằm trong phần suy ra ở dưới"}
**Hằng số bền điều kiện** $K'$ của một kim loại với EDTA là hằng số cho *toàn bộ* EDTA không giữ kim loại, dù nó có bao nhiêu proton:
$$ K' = \frac{[\ce{MY}]}{[\ce{M}]\,[\mathrm{Y}']} , \qquad [\mathrm{Y}'] = [\ce{Y^4-}] + [\ce{HY^3-}] + [\ce{H2Y^2-}] + \dots $$ {#eq:edt-conditional}
Nó đúng cho một pH.
:::

::: derivation der:edt-conditional (Từ cái bảng đến cái bình) {lean="none: một phép suy ra trên giấy, hai dòng đại số"}
Hằng số của bảng là $K = [\ce{MY}]/([\ce{M}][\ce{Y^4-}])$. Tỉ phần $\alpha$ nói rằng $[\ce{Y^4-}] = \alpha\,[\mathrm{Y}']$. Thay điều thứ hai vào điều thứ nhất:
$$ K = \frac{[\ce{MY}]}{[\ce{M}]\,\alpha\,[\mathrm{Y}']} = \frac{K'}{\alpha} . $$
Vậy
$$ K' = \alpha K , \qquad \log_{10} K' = \log_{10} K + \log_{10}\alpha . $$ {#eq:edt-alpha-k}
:::

Hằng số $K$ không hề thay đổi. Một hằng số phụ thuộc vào nhiệt độ, và pH không đụng đến nó. Cái đã thay đổi là số càng sẵn sàng. $K'$ gom cả hai vào một con số, và vì thế nó mang chữ "điều kiện": nó đúng với một điều kiện.

::: example ex:edt-conditional (Calcium ở ba giá trị pH)
Với calcium, $\log_{10} K = 10{,}69$ [@harveyformation2026].

*Ở pH 10:* $\log_{10} K' = 10{,}69 - 0{,}44 = 10{,}25$. Hầu như không mất gì.

*Ở pH 7:* $10{,}69 - 3{,}30 = 7{,}39$. Mất đi một thừa số hai nghìn.

*Ở pH 4:* $10{,}69 - 8{,}42 = 2{,}27$. Lúc này $K'$ chỉ còn 186. Trong một cái bình có lượng calcium và EDTA bằng nhau, mỗi thứ 2 mmol/L, 78 phần trăm calcium vẫn tự do.

**Kiểm tra lại.** Với giá trị cuối cùng, hãy gọi $x$ là phần tự do của calcium. Khi hai lượng bằng nhau, EDTA tự do cũng là $x$, nên $(1 - x)/x^2 = 186 \times 0{,}002 = 0{,}37$. Giá trị $x = 0{,}78$ hợp: $0{,}22/0{,}61 = 0{,}36$.
:::

@fig:edt-lines cho thấy điều này với bốn kim loại. Mọi đường cong có cùng một hình dạng, vì tất cả đều chờ cùng một cái càng. Một kim loại có hằng số lớn hơn chỉ được nâng lên cao hơn.

::: figure fig:edt-lines {fig=a1-07-conditional-lines interactive=ph-slider-metals width=1}
Hằng số bền điều kiện theo pH, cho bốn kim loại. Ở phía trên đường nét đứt tại 8, một phép chuẩn độ làm được. Sắt(III) vượt qua đường ấy ở pH 1, magnesium thì mãi đến gần pH 9,5. Trong bản web bạn dịch pH, và các kim loại ở phía trên đường ấy sáng lên.
:::

## Các proton phải đi đâu đó {#sec:edt-buffer}

Từ đám đông các dạng ấy còn suy ra một điều khác, và nó đã làm hỏng nhiều lần thử đầu tiên. Ở pH 8, gần như toàn bộ EDTA tự do là $\ce{HY^3-}$. Khi nó lấy một ion calcium, proton của nó phải ra đi:

$$ \ce{Ca^2+ + HY^3- + H2O -> CaY^2- + H3O+} . $$ {#eq:edt-gives-protons}

Mỗi cái càng khép lại làm nước có thêm một ít tính acid. Hãy lấy 2 mmol/L calcium và cũng chừng ấy $\ce{HY^3-}$, trong một thứ nước tự nó không giữ proton nào. pH tụt xuống 4,4, rồi phản ứng đứng yên, khi một nửa calcium còn tự do. Nó đã tự tắt. Vì vậy không ai chuẩn độ bằng EDTA mà không có dung dịch đệm (@def:buf-buffer). Dung dịch đệm bắt lấy các proton, pH đứng yên, và $K'$ vẫn thế từ giọt đầu đến giọt cuối.

Với độ cứng, dung dịch đệm là ammonia cùng ammonium chloride, ở pH 10. Đây là lựa chọn của phòng thí nghiệm, và là một lựa chọn gay gắt, vì ammonia tấn công mắt và phổi. Trang thực hành có người hướng dẫn ở cuối chương nói thêm về nó.

## Dung dịch đệm cũng giữ chặt {#sec:edt-ammonia}

Bản thân ammonia cũng là một bạn cặp của kim loại. Nó có một bàn tay, nhưng trong dung dịch đệm này có rất nhiều ammonia. Vậy một phần kim loại cũng không còn tự do (@fig:edt-ammonia).

::: figure fig:edt-ammonia {fig=a1-07-ammonia-also-holds width=1}
Hai thừa số cho một hằng số. Các proton chiếm một phần số càng, và ammonia chiếm một phần kim loại. Với kẽm ở pH 10 có 0,1 mol/L ammonia, cả hai cùng nhau làm mất gần sáu luỹ thừa của mười.
:::

Vẫn cái mẹo ấy dùng được thêm một lần. Gọi $\alpha_\mathrm{M}$ là tỉ phần kim loại không bị ammonia giữ. Khi đó
$$ K'' = \alpha\,\alpha_\mathrm{M} K . $$ {#eq:edt-two-shares}

Với 0,1 mol/L ammonia, các tỉ phần là 0,94 cho calcium; 0,85 cho magnesium; $3{,}7 \times 10^{-6}$ cho kẽm và $4{,}6 \times 10^{-10}$ cho đồng [@harveyedta2026, Table 9.3.3].

| Kim loại | $\log_{10} K$ | $\log_{10} K'$ ở pH 10 | có ammonia, 0,1 mol/L |
| --- | --: | --: | --: |
| Mg | 8,79 | 8,35 | 8,28 |
| Ca | 10,69 | 10,25 | 10,23 |
| Zn | 16,50 | 16,06 | 10,63 |
| Cu | 18,80 | 18,36 | 9,03 |

Calcium và magnesium không bận tâm. Kẽm và đồng trả một giá cao, và chúng trả nổi. Cái giá ấy cũng mua được một thứ: không có ammonia thì ở pH này kẽm sẽ kết tủa dưới dạng hydroxide, và chẳng còn gì để chuẩn độ.

## Kim loại nào, từ pH nào? {#sec:edt-lowest-ph}

Bây giờ hãy lật ngược câu hỏi. Để có một điểm cuối rõ, $K'$ nên vào khoảng $10^8$ hoặc hơn. Con số này từ đâu mà có, bạn sẽ thấy ở mục sau. Vậy với mỗi kim loại, pH thấp nhất là bao nhiêu? Bạn đọc được nó trên @fig:edt-lines, ở chỗ một đường cong cắt đường nét đứt.

| Kim loại | $\log_{10} K$ | pH thấp nhất cho $K' = 10^8$ |
| --- | --: | --: |
| $\ce{Fe^3+}$ | 25,1 | 1,1 |
| $\ce{Zn^2+}$ | 16,50 | 4,0 |
| $\ce{Al^3+}$ | 16,3 | 4,1 |
| $\ce{Ca^2+}$ | 10,69 | 7,6 |
| $\ce{Mg^2+}$ | 8,79 | 9,5 |
| $\ce{Ba^2+}$ | 7,86 | không bao giờ |

Vậy magnesium là kẻ rụt rè. Nó cần một dung dịch có tính base, và vì thế người ta chuẩn độ độ cứng ở pH 10 chứ không phải ở pH 8. Còn barium không bao giờ lên tới đường ấy, vì ngay cả khi mọi càng đều trống, hằng số của nó vẫn dưới $10^8$.

::: check chk:edt-lowest-ph
@fig:edt-check-ph có đường cong của một kim loại X và đường kẻ ở 8.

1. pH thấp nhất cho X là bao nhiêu?
2. $\log_{10} K$ của X lớn bao nhiêu? Hãy đọc ở đầu bên phải của đường cong.
3. Ở pH 6, X và calcium ở trong cùng một bình. Kim loại nào trong hai sẽ giữ các càng?
4. Bạn nâng pH từ 10 lên 13. $K'$ của calcium tăng được bao nhiêu?
:::

::: figure fig:edt-check-ph {fig=a1-07-check-lowest-ph width=1}
Dùng cho phần kiểm tra. Hằng số bền điều kiện của một kim loại X, và calcium để so sánh.
:::

Ở pH 4, EDTA của người bạn không hỏng. Nó đang bận. Nhưng vì sao $10^8$ lại đủ, còn $10^4$ thì quá ít? Để trả lời, bạn phải nhìn cả đường cong.
