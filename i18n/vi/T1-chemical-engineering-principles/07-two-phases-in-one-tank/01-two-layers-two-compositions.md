---
title: Hai lớp, hai thành phần
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/01-two-layers-two-compositions.md
source_hash: 948d97f6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người ở chung một phòng suốt nhiều năm. Họ ngủ dưới một mái nhà, ăn cùng một bàn, vậy mà mỗi người vẫn có cuộc đời riêng. Chất lỏng và lớp hơi phía trên nó cũng thế. Chúng có cùng nhiệt độ và cùng áp suất. Cái chúng *không* có chung là thành phần của hỗn hợp.

::: figure fig:fls-look-here-first {fig=t1-07-look-here-first width=1}
Hãy nhìn hình này trước. Một cái bồn với một dòng nguyên liệu, hơi đi ra ở trên và chất lỏng đi ra ở dưới. Cả ba dòng đều có cùng hai chất, nhưng chia phần theo ba cách khác nhau.
:::

## Đếm ở trên, đếm ở dưới {#sec:fls-count}

Hãy nhìn vào bình gas. Chất lỏng là một đám đông gồm hai loại phân tử, propane và butane. Chúng trông giống nhau: một mạch ba nguyên tử carbon và một mạch bốn. Nhưng phân tử ngắn hơn bị hàng xóm giữ lỏng hơn một chút, nên nó rời đám đông thường xuyên hơn. Vì vậy, phía trên chất lỏng bạn gặp nhiều propane hơn ở phía dưới.

::: figure fig:fls-vapour-is-richer {fig=t1-07-vapour-is-richer width=1}
Propane (đỏ) và butane (xám) ở 20 °C. Trong chất lỏng, cứ hai phân tử thì có một propane, còn trong hơi thì cứ năm phân tử có bốn. Hình vẽ cho thấy số phần, không cho thấy khoảng cách: hơi thật loãng hơn nhiều.
:::

Hãy đếm trong @fig:fls-vapour-is-richer. Trong chất lỏng là một chọi một. Trong hơi là bốn chọi một. Sang mục sau bạn sẽ tính ra con số bốn chọi một này. Bây giờ chỉ cần thấy *chiều hướng*: hơi giàu chất dễ rời đi hơn, còn chất lỏng giàu chất kia.

Nếu bạn nhìn chất lỏng rồi nhìn hơi mà quên mất nguyên liệu thì sao? Khi ấy bạn không thể biết mỗi lớp có bao nhiêu. Một xô hơi có bốn phần năm là propane có thể lấy từ một bồn lớn, cũng có thể lấy từ một bồn nhỏ. Thành phần cho bạn biết ở đâu có *những gì*, còn phép cân bằng cho bạn biết có *bao nhiêu*. Chương này cần cả hai. Tất cả chỉ có thế, và thế là nhiều hơn bạn tưởng.

## Chất nào dễ rời đi hơn? {#sec:fls-who-leaves}

Câu trả lời nằm trong một cái bảng. Ở nhiệt độ của bạn, chất nào có áp suất hơi cao hơn thì chất ấy có nhiều hơn trong hơi.

| Nhiệt độ, °C | $p^*$ của propane, bar | $p^*$ của isobutane, bar | $p^*$ của butane, bar |
| ---: | ---: | ---: | ---: |
| −20 | 2,45 | 0,725 | 0,452 |
| −10 | 3,45 | 1,08 | 0,696 |
| 0 | 4,74 | 1,57 | 1,03 |
| 10 | 6,37 | 2,21 | 1,48 |
| 20 | 8,36 | 3,02 | 2,08 |
| 30 | 10,8 | 4,05 | 2,83 |
| 40 | 13,7 | 5,31 | 3,78 |

Các con số lấy từ bảng của NIST [@nistvapour2026]. Isobutane có cùng công thức với butane, nhưng mạch của nó có nhánh. Mọi áp suất ở đây đều là áp suất toàn phần, nên áp suất của không khí đã nằm trong đó. Một áp kế chỉ số 0 khi để ngoài trời sẽ chỉ ít hơn 1 bar.

::: figure fig:fls-two-pure-lines {fig=t1-07-two-pure-lines width=1}
Cái bảng vẽ thành ba đường. Đường gạch đứt là áp suất của không khí ở mực nước biển. Nơi một đường xuống thấp hơn nó, chất khí tinh khiết ấy không còn sức đẩy để rời bình gas.
:::

::: example ex:fls-winter-gas (Hai chất khí tinh khiết trong tuyết)
*Câu hỏi.* Trời −5 °C, và không khí có áp suất 1,01 bar. Một bình gas chứa butane tinh khiết có nuôi được bếp không? Còn một bình chứa propane tinh khiết ở −20 °C thì sao?

*Butane.* Bảng cho 0,696 bar ở −10 °C và 1,03 bar ở 0 °C, vậy ở −5 °C là chừng 0,85 bar. Như thế thấp hơn áp suất của không khí. Van đã mở mà không có gì đi ra. Nếu có gì chuyển động thì đó là không khí đi vào.

*Propane.* Ở −20 °C nó có 2,45 bar. Như thế cao hơn không khí 1,4 bar, và bếp cháy.

*Nhìn lại.* Vậy sao người ta không nạp propane vào mọi bình? Hãy nhìn đầu kia của bảng. Ở 40 °C, propane có 13,7 bar, còn butane có 3,78. Một cái bình giữ được propane trong ngày nóng thì có thành dày và nặng. Thành mỏng của bình gas cắm trại chỉ chịu được một phần áp suất ấy. Vì vậy các nhà sản xuất pha trộn.
:::

::: pitfall
*"Chất lỏng đẩy khí ra ngoài."* Không phải. Cái đẩy là hơi. Chất lỏng chỉ bù vào: một số phân tử đi ra qua van, và những phân tử khác bay hơi lên thế chỗ. Khi áp suất của hơi không cao hơn áp suất của không khí, chất lỏng có sóng sánh bao nhiêu cũng vô ích.
:::

## Các cửa hàng bán gì {#sec:fls-shops}

@fig:fls-cartridges-of-the-shops ghi hỗn hợp của ba nhà sản xuất. Với mỗi hỗn hợp, chúng tôi hỏi cái bảng của mình một câu: ở nhiệt độ nào thì áp suất trong bình đầy vừa đúng bằng áp suất của không khí ở mực nước biển?

::: figure fig:fls-cartridges-of-the-shops {fig=t1-07-cartridges-of-the-shops width=1}
Bốn bình gas và nhiệt độ thấp nhất mà khí vẫn còn ra khỏi bình đầy, tính từ các áp suất của chất tinh khiết theo cách ở mục sau. Các phần lấy từ trang của nhà sản xuất [@campingazcv300n2026; @primuswintergas2026] hoặc của một cửa hàng [@optimusenergy2026]. Chúng tôi coi đó là phần khối lượng. Butane tinh khiết có mặt để so sánh.
:::

Một trong các nhà sản xuất này bán hỗn hợp của mình cho những đêm lạnh đến −22 °C [@primuswintergas2026]. Phép tính của chúng tôi, với ba con số trong bảng, cho −23 °C. Hai số gần nhau như vậy một phần là may: một cái bếp cần áp suất cao hơn mức vừa đủ, và bình lạnh đi trong lúc nó cho khí. Nhưng chiều hướng thì đúng. Với cùng một phần propane, dùng isobutane thay cho butane đổi được năm độ, và đến cuối, khi propane đã hết, đổi được mười một độ.

## Một tỉ số cho mỗi chất {#sec:fls-ratio}

"Có nhiều hơn trong hơi" là lời nói, còn kĩ sư muốn một con số. Hãy lấy phần của chất ấy trong hơi chia cho phần của nó trong chất lỏng:

$$ K_\mathrm{J} = \frac{y_\mathrm{J}}{x_\mathrm{J}} . $$ {#eq:fls-ratio}

Với propane trong @fig:fls-vapour-is-richer, tỉ số là $0{,}80/0{,}50 = 1{,}6$, còn với butane là $0{,}20/0{,}50 = 0{,}40$. Nếu $K$ lớn hơn 1, chất ấy thích ở trong hơi. Nếu $K$ nhỏ hơn 1, nó thích ở trong chất lỏng. Có thể nào mọi $K$ của một hỗn hợp đều lớn hơn 1 không? Không. Nếu phần nào ở trên cũng lớn hơn ở dưới thì các phần trong hơi cộng lại sẽ lớn hơn 1.

Lấy $K$ ở đâu ra? Bạn có thể lấy mẫu của cả hai lớp rồi đo. Người ta đã làm việc đó cho nhiều hỗn hợp, và có những cuốn sách dày ghi kết quả. Với hỗn hợp của những phân tử giống nhau, bạn có thể tính ra $K$, và đó là việc của mục sau.

::: figure fig:fls-check-who-is-richer {fig=t1-07-check-who-is-richer width=1}
Cho các câu hỏi. Hai hộp kín có cùng hai loại phân tử, một loại nhẹ (vòng rỗng) và một loại nặng (vòng đặc). Một hộp là chất lỏng trong bồn, hộp kia là hơi phía trên nó. Cả hai đều được vẽ dồn lại để bạn đếm được.
:::

::: check chk:fls-two-layers
1. Hộp nào trong @fig:fls-check-who-is-richer là hơi? Phân tử nhẹ dễ rời đi hơn.
2. Hãy tính $K$ của cả hai loại từ hai hộp ấy.
3. Ở 20 °C, một chất lỏng có propane và isobutane. Chất nào có nhiều hơn trong hơi? Ở −20 °C câu trả lời có khác không?
4. Một người lấy khí ở *phía trên* một cái bồn suốt một tuần và không đổ thêm gì vào. Thành phần của chất lỏng dưới đáy thay đổi theo chiều nào?
:::
