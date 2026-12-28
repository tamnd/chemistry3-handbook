---
title: "title: Một khoảng trống nhỏ trong ánh sáng lớn"
source: content/A3-instrumental-analysis/05-molecules-that-absorb-and-glow/01-a-small-gap-in-a-large-light.md
source_hash: 96946891
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngọn đèn gửi 1000 photon vào một cái cốc, và 998 photon đi ra ở phía bên kia. Trong cốc có gì không? Bạn không biết con số 1000. Bạn chỉ thấy những gì đi ra. Liệu bạn có nhận ra hai photon kia không?

## Phần bị thiếu {#sec:glw-missing}

Quy tắc cho các chất lỏng có màu là chỗ quen cũ. Độ hấp thụ $A$ tăng theo nồng độ (@law:bee-beer-lambert), và ánh sáng đi qua là $P = P_0\,10^{-A}$. Nhưng đầu dò không thấy độ hấp thụ. Nó thấy ánh sáng. Vậy hãy hỏi chất ấy đã *lấy đi* bao nhiêu:

$$ \text{phần bị thiếu} = \frac{P_0 - P}{P_0} = 1 - 10^{-A}. $$ {#eq:glw-share}

::: example ex:glw-one-thousandth (Một phần nghìn lấy đi bao nhiêu)
Ba cái cốc có độ hấp thụ 0,001; 0,01 và 0,1. Sau mỗi cốc, phần ánh sáng nào bị thiếu?

*Nghĩ.* Ta đặt các con số vào @eq:glw-share.

*Làm.* $1 - 10^{-0{,}001} = 0{,}0023$. $1 - 10^{-0{,}01} = 0{,}0228$. $1 - 10^{-0{,}1} = 0{,}206$.

*Nhìn lại.* Cốc thứ nhất lấy đi 0,23 phần trăm, cốc thứ hai 2,3 phần trăm. Độ hấp thụ gấp mười thì khoảng trống gấp mười. Cốc thứ ba lấy đi 20,6 phần trăm, chưa đến mười lần. Khoảng trống không thể cứ lớn lên mãi theo đường thẳng, vì không cốc nào lấy được nhiều hơn tất cả.
:::

Con số 2,3 từ đâu ra? Khi $A$ nhỏ, luỹ thừa $10^{-A} = \mathrm{e}^{-2{,}303\,A}$ gần bằng $1 - 2{,}303\,A$. Vậy phần bị thiếu gần bằng $2{,}303\,A$. @fig:glw-share cho thấy điều đó trên bốn luỹ thừa của mười. *Độ hấp thụ nhỏ là một khoảng trống nhỏ, và khoảng trống ấy bằng 2,3 lần con số trên màn hình.*

::: figure fig:glw-share {fig=a3-05-share-against-absorbance width=1}
Phần ánh sáng bị thiếu, theo độ hấp thụ. Cả hai trục đi theo luỹ thừa của mười. Đường nét đứt là $2{,}303\,A$. Trong hình này, đến khoảng 0,1 không ai phân biệt được hai đường.
:::

Giờ đến một nghìn photon kia. Độ hấp thụ 0,001 lấy đi hai photon trong đó (@fig:glw-gap).

::: figure fig:glw-gap {fig=a3-05-gap-in-the-light width=1}
Một nghìn photon trước cốc và 998 photon sau cốc, mỗi photon một chấm. Bên phải thiếu hai chấm. Bạn có tìm ra chỗ thiếu không?
:::

Bạn tìm ra chúng chỉ vì các chấm đứng thành hàng. Photon thì không. Chúng đến như mưa, và một số đếm 1000 phân tán bằng căn bậc hai của nó, tức 32. *Khoảng trống là hai, còn nhiễu là 32.* Với ngọn đèn này bạn không thấy gì.

Một ngọn đèn sáng hơn sẽ giúp được. Phải sáng đến đâu? Ta muốn khoảng trống lớn gấp ba độ phân tán. Với $N$ photon, khoảng trống là $0{,}0023\,N$ và độ phân tán là $\sqrt N$. Vậy $0{,}0023\,\sqrt N = 3$, và $N = (3/0{,}0023)^2 = 1{,}7$ triệu. Với một ngọn đèn thì chẳng khó gì. Một milioát của ánh sáng này mang ngần ấy photon trong một khoảng ngắn hơn một phần triệu giây rất nhiều.

Thế thì một khoảng trống nhỏ rốt cuộc lại dễ đo sao? Sẽ dễ, nếu chỉ có photon là run. Nhưng chính ngọn đèn cũng không cháy đều. Nếu lúc đo mẫu trắng nó sáng hơn 0,23 phần trăm, bạn thấy một khoảng trống mà chẳng ai tạo ra. Và một vết ngón tay trên cuvette lấy đi nhiều hơn hai photon trong một nghìn. *Những sai số ấy không biến mất khi có nhiều ánh sáng hơn, vì chúng lớn lên cùng ánh sáng.* Vì thế không ai tin phần nghìn cuối cùng của một độ hấp thụ.

## Một ngôi sao giữa trưa {#sec:glw-star}

Giữa trưa, trên đầu bạn có nhiều sao chẳng kém lúc nửa đêm. Mỗi ngôi sao gửi vào mắt bạn vẫn lượng ánh sáng ấy. Bạn không thấy ngôi nào, vì bầu trời sáng. Ngôi sao là một thứ nhỏ *cộng thêm* vào một thứ lớn (@fig:glw-star).

::: figure fig:glw-star {fig=a3-05-star-by-day width=1}
Cùng một ngôi sao trên hai bầu trời. Ở cả hai, nó gửi đi cùng một lượng ánh sáng. Ban ngày, bầu trời run nhiều hơn cả phần của ngôi sao.
:::

Cái cốc có độ hấp thụ 0,001 là một ngôi sao giữa trưa, chỉ khác là ngược lại: một thứ nhỏ bị lấy đi từ một thứ lớn. Trong cả hai trường hợp, ánh sáng lớn mang theo cái run của chính nó.

Có đêm thì tốt. Vậy ta cần một cái cốc trong đó phân tử không lấy bớt của một ánh sáng lớn, mà thêm vào một chỗ tối. Ánh huỳnh quang làm đúng việc ấy. Cứ cho rằng một triệu photon đến cái cốc. Quinine của chúng ta lấy 2300 photon trong đó. Hơn một nửa số này một chút quay lại thành ánh sáng xanh lam, theo mọi hướng, cả thảy 1250 photon. Một đầu dò đặt bên cạnh có lẽ bắt được một phần trăm, nên nó đếm được chừng 12.

Mười hai! Mà lúc nãy là một triệu. Làm sao mười hai lại tốt hơn được? Vì bên cạnh chúng *không có gì*. Nếu trong cốc chỉ có nước, đầu dò đếm được gần như 0. Mười hai so với 0 là một tiếng "có" rõ ràng, còn 997 700 so với một triệu thì đành chịu, chỉ cần ngọn đèn run một phần tư phần trăm.

::: figure fig:glw-noise-two-ways {fig=a3-05-noise-of-two-ways width=1}
Một số đọc có thể sai bao nhiêu, tính bằng phần trăm của lượng, khi đo bằng màu và khi đo bằng ánh huỳnh quang. Một mô hình: $10^{11}$ photon của một ngọn đèn run 0,05 phần trăm; đầu dò của ánh huỳnh quang bắt được một phần trăm, và mẫu trắng phát sáng bằng 0,01 mg/L quinine. Càng thấp càng tốt.
:::

@fig:glw-noise-two-ways vẽ cả hai cách trên nhiều nồng độ. Bên trái, nơi có ít chất, ánh huỳnh quang thắng hàng trăm lần. Bên phải, đo bằng màu cũng tốt ngang thế, mà lại đơn giản hơn. Hãy để ý thêm một điều: ở bên trái, ánh huỳnh quang cũng có chỗ dừng. Không thứ nước nào tối hoàn toàn. Trong một cốc không có quinine, cái gì phát ra ánh sáng? Ta sẽ nói đến điều này ở @sec:glw-blank.

Không phải phân tử nào cũng giúp ta. Đa số các chất lấy ánh sáng vào mà không cho ra chút nào. Đo bằng màu thì dùng được cho mọi chất hấp thụ. Đo bằng ánh huỳnh quang chỉ dùng được cho số ít chất phát sáng, và đó cũng là một món quà, vì những chất khác trong cốc vẫn tối.

::: check chk:glw-gap
1. @fig:glw-check-light vẽ ánh sáng sau bốn cái cốc. Ánh sáng trước mỗi cốc là 100. Cốc nào có độ hấp thụ 0,01, và cốc nào có 0,3?
2. Một ngọn đèn run 0,1 phần trăm. Bạn tăng số photon lên gấp mười. Độ hấp thụ nhỏ nhất mà bạn thấy được có nhỏ đi mười lần không?
3. Có người nói "ánh huỳnh quang nhạy hơn vì nó sáng hơn". Câu ấy sai ở đâu?
:::

::: figure fig:glw-check-light {fig=a3-05-check-missing-light width=0.9}
Dùng cho câu hỏi thứ nhất. Ánh sáng sau bốn cái cốc, tính bằng phần trăm của ánh sáng trước cốc.
:::
