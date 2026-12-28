---
title: Từ một ranh giới
source: content/P7-electrochemistry/05-the-nernst-equation/01-from-one-border.md
source_hash: b418bba8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lá bạc đứng trong nước có ion bạc, 0,01 mol trong một lít. Ion trong nước đáp xuống kim loại và nhận một electron. Nguyên tử của kim loại rời đi thành ion và để electron của mình ở lại. Cả hai việc xảy ra liên tục, nhiều như nhau, và đồng hồ đứng yên.

Bây giờ có người lấy đi chín phần mười số ion trong nước. Những ion còn lại sẽ làm gì?

## Mười ion mất chín {#sec:nst-nine-of-ten}

Ở khoảnh khắc đầu tiên, các nguyên tử trong kim loại không thấy gì mới. Chúng rời đi thường xuyên như trước. Nhưng số ion đáp xuống ít hơn, vì trong nước có ít ion hơn. Vậy bạc ra đi nhiều hơn bạc trở về, và mỗi nguyên tử ra đi để lại một electron. Kim loại trở nên âm hơn.

Điều này làm chậm những ion muốn đi. Nó cũng giúp những ion muốn đáp xuống. Sau một thời gian ngắn, hai dòng lại bằng nhau. Bây giờ cả hai dòng người đều thưa hơn, và kim loại có điện thế thấp hơn.

::: figure fig:nst-tenth-of-the-ions {fig=p7-05-tenth-of-the-ions width=1}
Một lá bạc ở ba khoảnh khắc. Bên trái: đang nghỉ. Ở giữa: chín phần mười số ion trong nước đã mất, và số ion đáp xuống ít hơn số ion rời đi. Bên phải: nghỉ trở lại. Kim loại có thêm vài electron, và điện thế của nó thấp hơn 59 mV. Số mũi tên là chúng tôi tự nghĩ ra.
:::

::: example ex:nst-price-of-rest (Lần nghỉ mới tốn bao nhiêu)
Điện thế giảm 59,2 mV. Ranh giới chứa khoảng 20 µF trên mỗi xentimét vuông (@def:lay-double-layer).

*Điện tích.* $20 \times 0{,}0592 = 1{,}2\ \text{µC}$ trên mỗi xentimét vuông.

*Bạc.* $1{,}2\times10^{-6}/96{\,}485 = 1{,}2\times10^{-11}$ mol. Đó là 1,3 ng.

*So sánh.* Một mililít dung dịch loãng vẫn còn $1\times10^{-6}$ mol ion bạc. Cứ 80 000 ion thì có một ion từ lá bạc mà ra. Đồng hồ thì phản ứng, còn dung dịch gần như không nhận ra điều gì.
:::

Một cái đồng hồ đi 59 mV chỉ vì một nanôgam thì là một nhân chứng tốt. Nhưng vì sao lại là 59, và vì sao bạc, sắt và hydrogen đều cho cùng một số? Để trả lời, ta chỉ cần nhìn dòng qua lại ở lúc cuối, khi hai chiều bằng nhau. Định luật cho lúc ấy bạn đã có trong tay.

## Một bậc, một định luật {#sec:nst-one-step}

::: derivation der:nst-from-one-border (Định luật Nernst từ một ranh giới)
*Câu hỏi.* Một kim loại M đứng trong dung dịch ion $\ce{M^{z+}}$ của nó, với hoạt độ $a$. Điện thế của nó phụ thuộc vào $a$ thế nào?

*Hạt nào đi qua.* Ion đi qua ranh giới này, electron thì không. Vậy khi nghỉ, ion có cùng thế điện hoá ở hai phía, theo @law:sit-equal-at-rest:
$$ \mu^\circ_\text{nước} + RT\ln a + zF\varphi_\text{nước} = \mu_\text{kim loại} + zF\varphi_\text{kim loại}. $$ {#eq:nst-two-sums}
Kim loại nguyên chất không có nồng độ nào để thay đổi. Vậy $\mu_\text{kim loại}$ là một hằng số.

*Giải ra cái bậc.*
$$ \varphi_\text{kim loại} - \varphi_\text{nước} = \frac{\mu^\circ_\text{nước} - \mu_\text{kim loại}}{zF} + \frac{RT}{zF}\ln a. $$
Phần đầu là con số chưa biết của @sec:sit-not-apart. Phần thứ hai là phần mới, và trong đó ta biết mọi thứ.

*Hỏi đồng hồ.* Thế điện cực $E$ được đo so với một điện cực hydrogen mà không ai đụng đến (@def:sit-hydrogen-scale). Mọi bậc của điện cực ấy đều không đổi, và cái bậc ở chỗ dây đồng chạm vào kim loại của ta cũng thế. Gộp tất cả các hằng số thành một, và gọi nó là $E^\circ$:
$$ E = E^\circ + \frac{RT}{zF}\ln a. $$ {#eq:nst-metal}

*Đọc kết quả.* $E^\circ$ là thế ở $a = 1$, vì ở đó logarit bằng 0. Ta không tính được nó, vì trong nó có những phần mà không ai tách ra được. Ta đo được nó, và @sec:nst-line-to-zero sẽ làm việc ấy.
:::

::: lean der:nst-from-one-border
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng thế điện hoá bằng nhau ở hai phía và công thức của cái bậc nói cùng một điều, với mỗi số điện tích khác không. Nó cũng kiểm tra rằng chỉ thương của hai hoạt độ là quan trọng: từ $a_1$ đến $a_2$, điện thế thay đổi một lượng $(RT/zF)\ln(a_2/a_1)$. Việc hai phía bằng nhau khi nghỉ thì đưa vào làm giả thiết, và các bậc không đổi nằm trong $E^\circ$ cũng vậy.
:::

Trong dòng qua lại ở trên, mười ion phải mất chín thì thế mới đi được 59 mV. Ở đây bạn thấy vì sao cái đáng kể là một *hệ số* chứ không phải một lượng. Phần hoá học của một ion là $RT\ln a$. Số ion còn một phần mười thì lần nào cũng mất chừng ấy, $RT\ln10 = \qty{5.7}{kJ/mol}$. Phần điện phải bù lại, và việc đó cần một số vôn cố định.

::: figure fig:nst-path-to-the-law {fig=p7-05-path-to-the-law width=1}
Tổng cho một mol ion bạc ở trong kim loại và ở trong nước, trước và sau khi pha loãng. Phần hoá học trong nước giảm 5,7 kJ/mol. Hai tổng lại ngang nhau khi kim loại đã xuống 59 mV. Các chiều cao không vẽ đúng tỉ lệ.
:::

## Không chỉ kim loại {#sec:nst-not-only-metals}

Ở một sợi dây platinum, không có ion platinum nào đi qua. Nếu trong nước có $\ce{Fe^2+}$ và $\ce{Fe^3+}$, thì electron đi qua thay vào đó. Ba dòng ở trên cũng dùng được cho chúng. Electron trong platinum phải có cùng thế điện hoá với những electron mà hai loại ion sắt trao đổi với nhau:
$$ \tilde\mu(\ce{Fe^3+}) + \tilde\mu_\mathrm{e} = \tilde\mu(\ce{Fe^2+}). $$
Mỗi loại ion sắt mang theo $RT\ln a$ của mình, và chúng đứng ở hai vế khác nhau. Vì thế dưới logarit có *tỉ số*.

Bạn có thể làm như vậy với mọi nửa phản ứng. Hãy viết nó sao cho nó nhận electron, $\text{ox} + z\,\ce{e-} \rightarrow \text{red}$, rồi đặt mọi hoạt độ của vế phải lên trên các hoạt độ của vế trái.

::: law law:nst-one-electrode (Định luật Nernst cho một điện cực) {evidence=lab:nst-within-a-millivolt lean="none: một định luật của tự nhiên; phép suy luận bắt đầu từ các thế điện hoá bằng nhau"}
Một điện cực đang nghỉ, ở đó một nửa phản ứng với $z$ electron chạy được theo cả hai chiều, có thế điện cực
$$ E = E^\circ - \frac{RT}{zF}\ln\frac{a_\text{red}}{a_\text{ox}}. $$ {#eq:nst-one-electrode}
Đây là **phương trình Nernst** cho một điện cực. Chất rắn và chất lỏng nguyên chất có hoạt độ bằng một. Chất khí được tính bằng áp suất của nó chia cho 1 bar. Nếu trong công thức có hai hạt cùng loại thì hoạt độ của loại ấy được bình phương.
:::

::: figure fig:nst-kinds-of-border {fig=p7-05-kinds-of-border width=1}
Bốn ranh giới và các hạt đi qua chúng. Ở hàng nào định luật cũng như nhau. Dưới logarit có gì là tuỳ nửa phản ứng. Chất khí được tính bằng $p/p^\circ$, và $p^\circ$ là 1 bar.
:::

::: example ex:nst-three-electrodes (Ba điện cực ở 25 °C)
*Bạc trong ion bạc có $a = 0{,}010$.* Lá bạc ở $0{,}799 + 0{,}0592 \times \lg 0{,}010 = 0{,}799 - 0{,}118 = \qty{0.681}{V}$.

*Platinum trong nước, cứ một $\ce{Fe^2+}$ thì có mười $\ce{Fe^3+}$.* $0{,}770 + 0{,}059 = \qty{0.829}{V}$. Cả hai loại ion sắt đều có thể hiếm. Chỉ tỉ số của chúng là đáng kể.

*Platinum với hydrogen 1 bar ở pH 7.* $0 + 0{,}0592 \times (-7) = \qty{-0.414}{V}$. "Hydrogen là 0 vôn" chỉ đúng ở pH 0.
:::

::: figure fig:nst-check-sign {fig=p7-05-check-sign width=1}
Cho câu hỏi 1. Bốn đường của thế điện cực theo logarit của một hoạt độ. Mọi hoạt độ khác bằng một.
:::

Trong định luật có ba điều kiện, và chúng rất dễ bị bỏ quên. *Đang nghỉ:* khi có dòng điện chạy, thế điện cực là một số khác, và Chương 7 nói khác bao nhiêu. *Cả hai chiều:* phản ứng phải chạy nhanh theo cả hai chiều. Platinum trong nước có oxygen thì có một nửa phản ứng trên giấy, nhưng dòng qua lại của nó thưa đến mức chỉ một vết chất khác cũng quyết định được thế. *Một nửa phản ứng:* nếu có hai nửa phản ứng chạy ở cùng một kim loại, thì kim loại chỉ có thể nghe theo một. Cả Chương 12 sống nhờ trường hợp này, và tên của nó là gỉ sắt.

::: check chk:from-one-border
1. Trong @fig:nst-check-sign, đường nào là của bạc trong ion bạc, đường nào là của đồng trong ion đồng, và đường nào là của silver chloride trong ion chloride? Đường cuối cùng có thể là gì?
2. Lá bạc của ví dụ lớn lên gấp đôi. Thế của nó thay đổi thế nào, và một nanôgam kia thay đổi thế nào?
3. Một dung dịch có 0,001 mol/L $\ce{Fe^2+}$ và cũng chừng ấy $\ce{Fe^3+}$. Bạn rót thêm nước cất cho thể tích tăng gấp đôi. Lúc ấy platinum chỉ bao nhiêu?
4. Trong phép suy luận, không ai nhắc đến việc các ion đáp xuống và rời đi nhanh bao nhiêu. Đó có phải là một thiếu sót không?
:::
