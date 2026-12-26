---
title: Nhiệt hay tự do
source: content/I2-coordination-chemistry/09-hard-and-soft-ions/03-heat-or-freedom.md
source_hash: 101a3b95
translator: agent:vi-2026-12
reviewed_by: ""
---

Hằng số là một con số, mà trong đó giấu hai thứ khác nhau. Đã đến lúc tháo nó ra. Điều lộ ra làm phần lớn mọi người bất ngờ: nhiều cặp mạnh trong bảng của ta chẳng toả ra chút nhiệt nào.

## Hai phần của một con số {#sec:hsb-two-shares}

Hãy đo nhiệt của bước $\ce{M + X -> MX}$ trong nước bằng một nhiệt kế tốt. Với nhôm(III) và fluoride, bạn sẽ thấy nước *lạnh đi*. Bước này thu vào 4,6 kJ/mol. Vậy mà hằng số của nó là mười triệu.

::: derivation der:hsb-from-heat-and-entropy (Từ một hằng số và một lượng nhiệt đến entropy) {lean="none: one definition of the Gibbs energy, solved for the entropy"}
Ta biết $\log K_1$ và nhiệt $\Delta H^\circ$ của bước này ở $T = \qty{298.15}{K}$, cả hai ở cùng một lực ion.

*Trước hết* là năng lượng Gibbs, tính từ hằng số: $\Delta G^\circ = -RT \ln K_1 = -5{,}708 \times \log K_1$ kJ/mol.

*Sau đó* là định nghĩa $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$, giải ra cho số hạng cuối:

$$T\Delta S^\circ = \Delta H^\circ - \Delta G^\circ$$

*Điều đã giả định.* Nhiệt và hằng số thuộc cùng một bước, cùng một nhiệt độ và cùng một thứ nước. Nếu một trong hai số lấy từ lực ion khác, sai số sẽ rơi vào entropy, và ở đó chẳng ai nhìn thấy nó.
:::

Vậy sức đẩy của một phản ứng, $-\Delta G^\circ$, có hai phần. Một phần là nhiệt toả ra, $-\Delta H^\circ$. Phần kia là tự do giành được, $T\Delta S^\circ$. Hai phần cộng lại với nhau.

::: example ex:hsb-aluminium-gets-cold (Nhôm với fluoride, chia thành hai phần)
<!-- chb:allow N007 the heat and the constant come from the file minteq.v4.dat, which the example names -->
*Câu hỏi.* $\log K_1 = 7{,}00$ và $\Delta H^\circ = +4{,}6$ kJ/mol. Mỗi phần đẩy bao nhiêu?

*Năng lượng Gibbs.* $-5{,}708 \times 7{,}00 = -40{,}0$ kJ/mol.

<!-- chb:allow N007 the heat and the constant come from the file minteq.v4.dat, which the example names -->
*Tự do.* $T\Delta S^\circ = 4{,}6 - (-40{,}0) = 44{,}6$ kJ/mol. Chia cho 298,15 K, ta được entropy là $+149$ J/(K mol).

*Thử lại theo chiều ngược.* $4{,}6 - 298{,}15 \times 0{,}1494 = -39{,}9$ kJ/mol, và $39{,}9/5{,}708 = 7{,}0$.

*Kết quả này nói gì?* Nhiệt kéo lùi 4,6. Tự do đẩy tới 44,6. Nhôm giữ fluoride rất chặt, và lí do không phải là một liên kết toả nhiệt.
:::

::: figure fig:hsb-shares {fig=i2-09-heat-and-freedom-bars width=1}
Hai phần của sức đẩy ở năm cặp, tính bằng kJ/mol. Sang phải là đẩy tới. Nhiệt (H) của ba fluoride kéo lùi, và tự do (S) làm hết mọi việc. Với thuỷ ngân và iodide thì nhiệt làm việc.
:::

Mọi fluoride mà bảng của ta có một số nhiệt đáng tin đều như vậy, từ sodium đến thuỷ ngân. Tất cả đều thu nhiệt, từ 4 đến 14 kJ/mol, và tất cả đều đi nhờ entropy. (Có hai trường hợp ta không tin. Với chromium, các số nhiệt trong bảng mâu thuẫn nhau. Với bạc, bảng thứ nhất nói fluoride thu nhiệt, còn hai bảng kia nói nó toả một ít.)

## Vì sao một bước lạnh vẫn đi được {#sec:hsb-cold-bond}

Tự do ấy từ đâu ra? Hai ion nhập lại thành một. Đáng lẽ như thế phải mất tự do.

Hãy đếm cả nước nữa. Một ion nhôm giữ sáu phân tử nước, và nước quay oxygen về phía ion rồi đứng yên ở đó. Một ion fluoride nhỏ bé cũng giữ nước quanh mình, bằng các nguyên tử hydrogen. Khi hai ion gặp nhau, ở cả hai phía đều có nước trở nên thừa. Điện tích còn lại, 2+ thay cho 3+ và 1−, cũng hút nước ở xa yếu hơn. Vậy cả một đám phân tử trước đó phải đứng thành hàng nay lại được đi lại.

::: figure fig:hsb-water-leaves {fig=i2-09-water-leaves-aluminium width=1}
Trước: nhôm(III) với sáu phân tử nước, và một ion fluoride có nước vây quanh. Sau: hai ion chạm nhau, và nước lại tự do. Vẽ theo mô hình. Ở các lớp ngoài có bao nhiêu phân tử được tự do, không con số nào ở đây cho biết.
:::

Có bao nhiêu phân tử được tự do? Ta không biết, và entropy không nói điều đó. Nó là một tổng duy nhất trên mọi thứ chuyển động. Nhưng độ lớn thì khớp. Nhôm và sắt(III), có điện tích 3+, được thêm khoảng 150 J/(K mol) với fluoride. Các ion có điện tích 2+ được thêm từ 40 đến 83, còn sodium có điện tích 1+ được thêm 36. Điện tích biến mất càng lớn, tự do trở lại càng nhiều.

Từ đó suy ra một điều có thể đem thử: với fluoride, *điện tích* của kim loại phải là thứ quyết định. Đúng thế. Trung bình của $\log K_1$ là 0,1 cho hai ion có điện tích 1+, là 1,5 cho mười ion có điện tích 2+, và là 6,1 cho ba ion có điện tích 3+. (Thiếc(II) không khớp. Nó có 4,49.)

::: figure fig:hsb-cold {fig=i2-09-cold-and-still-strong width=1}
Nhôm với fluoride và thuỷ ngân với iodide trên hai thang. Trên thang nhiệt, nhôm đi lên. Trên thang năng lượng Gibbs, cả hai đi xuống. Chính thang thứ hai cho biết phản ứng đi về đâu.
:::

::: check chk:hsb-heat-or-freedom
Hãy nhìn @fig:hsb-check-bars. Hai cặp P và Q có hằng số gần bằng nhau.

1. Đọc hai phần của P và của Q.
2. Cặp nào làm nước ấm lên?
3. Tính $\log K_1$ cho cả hai.
4. Một cặp là kim loại với iodide, cặp kia là kim loại với fluoride. Cặp nào là cặp nào, và bạn chắc đến đâu?
:::

::: figure fig:hsb-check-bars {fig=i2-09-check-heat-or-freedom width=1}
Cho @chk:hsb-heat-or-freedom. Hai cặp với các phần sức đẩy của chúng, tính bằng kJ/mol.
:::

## Thuỷ ngân trả bằng nhiệt {#sec:hsb-mercury-heat}

Bây giờ hãy đi dọc theo hàng của thuỷ ngân.

::: figure fig:hsb-four-heats {fig=i2-09-four-heats-of-mercury width=1}
Thuỷ ngân(II) với bốn halide: sức đẩy $-\Delta G^\circ$ và hai phần của nó, tính bằng kJ/mol. Tự do nhỏ dần từ chloride đến iodide. Nhiệt lớn dần, từ dưới số không lên đến 71,5.
:::

| Halide | $\Delta H^\circ$ | $T\Delta S^\circ$ | $\Delta G^\circ$ |
| --- | --- | --- | --- |
| fluoride | +4,0 | 13,0 | −9,0 |
| chloride | −23,0 | 18,7 | −41,7 |
| bromide | −42,2 | 12,7 | −54,9 |
| iodide | −71,5 | 5,0 | −76,5 |

Từ fluoride đến iodide, sức đẩy tăng 67,6 kJ/mol. Nhiệt mang về 75,5, còn tự do mất đi 8. Vậy đường đi lên của thuỷ ngân trong @fig:hsb-cross là một đường của *nhiệt*. Đây không còn là chuyện nước được tự do nữa. Giữa thuỷ ngân và iodide có một liên kết toả ra nhiều hơn hẳn những gì nước đã cho. Người ta thường hình dung rằng hai bên góp chung electron, và một đám mây lỏng nằm cạnh một đám mây lỏng thì việc ấy dễ hơn. Nhiệt không cho thấy các electron. Nó nói rằng có gì đó đang giữ, và không nói đó là gì.

::: example ex:hsb-mercury-exchange (Iodide thay chỗ chloride)
*Câu hỏi.* Thuỷ ngân(II) đang giữ một chloride. Phép đổi $\ce{HgCl+ + I^- <=> HgI+ + Cl^-}$ đi xa đến đâu?

*Hai hàng của cùng một bảng.* $\log K = 13{,}41 - 7{,}30 = 6{,}11$. Cả hai con số đều ở lực ion 0, nên được phép trừ.

*Tính ra năng lượng.* $5{,}708 \times 6{,}11 = 34{,}9$ kJ/mol. Hai số nhiệt cho $-71{,}5 + 23{,}0 = -48{,}5$ kJ/mol. Vậy phải trả mất 13,6 về phía tự do.

*Kết quả này nói gì?* Trước và sau, các điện tích như nhau: một ion 1+ và một ion 1−. Vì thế, với phản ứng này, các ion khác mạnh hay yếu hầu như không quan trọng, và hiệu của hai hàng chắc chắn hơn từng hàng riêng lẻ. Đó là một thói quen tốt: *hãy tìm một phép đổi mà trong đó phần lớn những gì bạn không biết tự triệt tiêu.*
:::

## Nước ấm hơn {#sec:hsb-warmer}

Hai cặp, cặp nào cũng mạnh, một cặp nhờ nhiệt và một cặp nhờ tự do. Nếu chỉ thấy các hằng số ở 25 °C, không ai phân biệt được chúng. Có cách nào nhìn từ bên ngoài mà biết không?

Có, và chỉ cần làm cho nước ấm lên. Bước toả nhiệt yếu đi trong nước ấm, còn bước thu nhiệt mạnh lên. Nếu nhiệt của bước không đổi từ 0 đến 60 °C, các hằng số thay đổi như sau:

| Cặp | 0 °C | 25 °C | 60 °C |
| --- | --- | --- | --- |
| nhôm(III), fluoride | 6,93 | 7,00 | 7,08 |
| sắt(III), chloride | 1,11 | 1,48 | 1,90 |
| thuỷ ngân(II), chloride | 7,67 | 7,30 | 6,88 |
| thuỷ ngân(II), iodide | 14,56 | 13,41 | 12,09 |

Trong bảng này, khi ấm lên, hai cặp cứng tốt hơn một chút, còn hai cặp mềm kém đi. Bốn cặp chưa làm nên một định luật. Và đây là những con số tính ra. Rằng nhiệt không đổi là một giả định, và trong khoảng 35 độ thì giả định ấy không tệ.
