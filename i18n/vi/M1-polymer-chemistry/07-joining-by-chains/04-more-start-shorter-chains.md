---
title: Khởi đầu nhiều hơn, mạch ngắn hơn
source: content/M1-polymer-chemistry/07-joining-by-chains/04-more-start-shorter-chains.md
source_hash: 37d07932
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nồi phản ứng chạy quá chậm. Bạn làm gì? Bạn cho thêm chất khơi mào, hoặc bạn làm nó ấm lên. Cả hai đều có tác dụng, và cả hai đều có giá. Mục này nói cái giá ấy là gì.

## Chất khơi mào gấp bốn {#sec:rdc-four-times}

Hãy nhìn lại @eq:rdc-living. Chất khơi mào đứng dưới một dấu căn. Lượng gấp bốn cho số lần ra đời mỗi giây gấp bốn, nhưng số mạch đang sống chỉ *gấp đôi*. Vậy tốc độ gấp đôi.

Còn độ dài? Số mạch đang sống gấp đôi, nên mỗi mạch gặp bạn sớm gấp đôi. Nó sống bằng một nửa thời gian, và nhận một nửa số đơn vị. Độ dài trung bình giảm còn *một nửa*.

Ở trang đầu, có phải bạn đã chọn "gấp đôi" và "một nửa"? Nếu đúng thế, bạn đã thấy điều cốt lõi. Nếu bạn chọn "gấp bốn" cho tốc độ, bạn đã đếm các lần ra đời và quên các cái chết. Nếu bạn chọn "dài hơn" cho độ dài, bạn đang ở trong cái bẫy của @mis:rdc-more-starter.

::: figure fig:rdc-root {fig=m1-07-rate-with-the-square-root width=1}
Tốc độ và độ dài theo lượng chất khơi mào, cả hai tính bằng bội số của bình đầu tiên, trên các trục mà mỗi nấc nhân với cùng một số. Một đường lên với độ dốc 1/2, đường kia xuống với độ dốc −1/2. Kết quả tính.
:::

::: figure fig:rdc-double {fig=m1-07-double-the-starter interactive=double-the-starter width=1}
**Kéo thanh trượt của chất khơi mào.** Lượng đi từ một phần tư của bình đầu tiên đến gấp bốn. Các thanh cho thấy số lần ra đời, số mạch đang sống, tốc độ, thời gian sống và độ dài. Hãy đoán trước xem thanh nào dài ra, rồi hãy kéo.
:::

Có một cách nói điều này mà không cần công thức. Hãy nghĩ đến một thị trấn có một đống gạch cố định, và những người thợ đi vào, xây tháp, rồi cứ hai người gặp nhau là cả hai cùng bỏ đi. Nhiều thợ hơn thì mỗi giờ đặt được nhiều gạch hơn. Nhưng họ cũng gặp nhau thường xuyên hơn, nên mỗi cái tháp bị bỏ dở sớm hơn. Đống gạch hết nhanh hơn, và các tháp thấp hơn.

## Cái giá trong một dòng {#sec:rdc-price}

Hãy nhân tốc độ với độ dài. Trong $r$, $[\mathrm{M}\bullet]$ đứng trên vạch phân số, còn trong $\nu$ nó đứng dưới. Vậy

$$ r \, \nu = \frac{k_\mathrm{p}^2}{2k_\mathrm{t}} [\mathrm{M}]^2 . $$ {#eq:rdc-price}

Chất khơi mào đã biến mất khỏi phương trình này. Với một monomer đã cho, ở một nhiệt độ và một nồng độ đã cho, tích của tốc độ và độ dài là *cố định*. Ai muốn mạch dài gấp mười thì phải chờ lâu gấp mười. Chọn chất khơi mào nào cũng vậy. Chỉ có một lối thoát khỏi cuộc mặc cả này: một gốc tự do không gặp được gốc thứ hai. Người ta có thể nhốt mỗi gốc trong một giọt nhỏ xíu của riêng nó, và đó là cách của những người làm latex. Các sách gọi đó là polymer hoá nhũ tương, và chúng ta dừng ở một câu này.

## Nhiệt {#sec:rdc-heat}

Bây giờ cái bình ấm lên. Cả ba hằng số đều tăng, nhưng không theo cùng một hệ số, vì các ngọn đồi của chúng cao thấp khác nhau (@fig:rdc-hills). Trộn chúng lại thì được gì?

Một hằng số theo định luật Arrhenius, $k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$ (P4, Chương 5). Nếu bạn nhân hai hằng số thì năng lượng của chúng cộng lại. Nếu bạn chia thì chúng trừ đi. Còn căn bậc hai thì lấy một nửa. Vậy bạn đọc được năng lượng của tốc độ từ @eq:rdc-rate:

$$ E(r) = E_\mathrm{p} + \tfrac{1}{2}\left(E_\mathrm{d} + E_e\right) - \tfrac{1}{2}E_\mathrm{t} . $$ {#eq:rdc-heat-rate}

Trong @eq:rdc-units, các mạch đang sống đứng dưới vạch phân số, nên sự ra đời đổi dấu:

$$ E(\nu) = E_\mathrm{p} - \tfrac{1}{2}\left(E_\mathrm{d} + E_e\right) - \tfrac{1}{2}E_\mathrm{t} . $$ {#eq:rdc-heat-length}

$E_e$ là một số hạng nhỏ, 5,7 kJ/mol. Hiệu suất khơi mào cũng tăng một chút theo nhiệt độ, vì các gốc ấm ra khỏi lồng dễ hơn.

::: example ex:rdc-heat (Thêm mười độ)
*Chúng ta có gì cho styrene.* $E_\mathrm{p} = 32{,}5$; $E_\mathrm{d} = 130{,}2$; $E_e = 5{,}7$ và $E_\mathrm{t} = 25 \pm 6$ kJ/mol [@alghamdi2024].

*Tốc độ.* $32{,}5 + 68{,}0 - 12{,}5 = \qty{88.0}{kJ/mol}$. Từ 60 đến 70 °C, đó là hệ số 2,5.

*Độ dài.* $32{,}5 - 68{,}0 - 12{,}5 = \qty{-48}{kJ/mol}$. Cái mới là dấu trừ. Từ 60 đến 70 °C, độ dài giảm còn 0,60 của độ dài cũ.

*So sánh.* Bài báo có sáu tốc độ đo được của styrene, từ 50 đến 85 °C. Một đường thẳng đi qua chúng cho 88,7 kJ/mol (@fig:rdc-against-heat). Nó phải ra gần 88,0, vì con số 25 đã được tính từ chính những tốc độ này.

*Nhìn lại.* Độ dài là một phép thử từ bên ngoài. Đỉnh của đường cong khối lượng *đo được* dời đi với $-55 \pm 2$ kJ/mol cho styrene và $-52 \pm 6$ cho methyl methacrylate, còn tổng của chúng ta cho $-48 \pm 3$ và $-65 \pm 6$. Dấu thì đúng, và độ lớn đúng trong khoảng một phần tư. Hơn thế thì chúng ta không nên khẳng định.
:::

::: figure fig:rdc-against-heat {fig=m1-07-measured-against-heat width=1}
Styrene và methyl methacrylate từ 50 đến 90 °C. Bên trái: hằng số của tốc độ, mỗi điểm là một số đo. Bên phải: độ dài trung bình, do bài báo tính từ các tốc độ ấy. Các đường là đường khớp của chúng tôi.
:::

::: figure fig:rdc-three-energies {fig=m1-07-three-energies-make-one width=1}
Các năng lượng của styrene cộng lại thế nào, cho tốc độ ở bên trái và cho độ dài ở bên phải, tính bằng kJ/mol. Sự ra đời, con số lớn, có mặt ở cả hai bên, một lần với dấu cộng và một lần với dấu trừ.
:::

Vậy hai tổng chỉ khác nhau ở dấu của sự ra đời. *Nhiệt làm sự ra đời nhanh hơn nhiều, và sự ra đời thì có lợi cho tốc độ mà có hại cho độ dài.* Vì thế những nồi phản ứng ấm cho mạch ngắn.

Nếu ở một bảng khác bạn thấy 9 kJ/mol cho sự kết thúc của styrene thì đừng ngạc nhiên. Đó là giá trị cho hai gốc tự do, mỗi gốc một đơn vị. Các mạch thật thì dài hơn khi lạnh hơn, và mạch dài gặp nhau chậm hơn. Con số 25 đã gồm cả điều đó. Đặt số 9 vào phép tổng, bạn được 96 kJ/mol, và số này không khớp với các điểm.

::: check chk:rdc-hotter (Ấm hơn, hay nhiều hơn?)
::: figure fig:rdc-check-hotter {fig=m1-07-check-hotter width=1}
Bốn thay đổi, và hai cột trống.
:::

1. Hãy điền bảng của @fig:rdc-check-hotter: nhanh hơn hay chậm hơn, dài hơn hay ngắn hơn?
2. Trong bốn thay đổi, có cái nào làm phản ứng nhanh hơn *và* mạch dài hơn không?
3. Bạn muốn mạch dài gấp ba, và bạn chỉ thay đổi chất khơi mào. Bạn lấy bao nhiêu, và bạn chờ bao lâu?
:::
