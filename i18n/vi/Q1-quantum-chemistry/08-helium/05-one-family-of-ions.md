---
title: Một gia đình ion
source: content/Q1-quantum-chemistry/08-helium/05-one-family-of-ions.md
source_hash: 57b92778
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai electron không cần đúng hai proton. Chúng có thể ngồi ở ba, ở bốn, hay ở hai mươi proton. Các nguyên tử và ion H⁻, He, Li⁺, Be²⁺, B³⁺ và cứ thế tiếp tục chỉ khác nhau một con số trong @eq:hli-energy, và không có gì khác trong phương trình thay đổi. Vậy một phép tính dùng được cho tất cả, và tự nhiên cho ta cả một hàng để thử nó.

## Một công thức cho chín cái giá {#sec:hli-row}

Lấy *một* trong hai electron đi thì tốn bao nhiêu? Trước đó, cặp electron có năng lượng $-(Z - \tfrac5{16})^2$. Sau đó, còn lại một electron ở hạt nhân, với $-\tfrac12Z^2$, và ở đây công thức là chính xác. Cái giá là hiệu của hai số:
$$ I = \left(Z - \tfrac5{16}\right)^2 - \tfrac12Z^2 \text{ hartree.} $$ {#eq:hli-row}

::: example ex:hli-row-of-ions (Từ helium đến calcium)
*Với C⁴⁺,* $Z = 6$: $5{,}6875^2 - 18 = 14{,}348$ hartree, hay 390,42 eV. Bảng có 392,09 eV.

Đây là cả chín [@kramida2024]:

| Ion | $Z$ | Bảng, eV | Công thức, eV | Bảng trừ công thức, eV |
| --- | ---: | ---: | ---: | ---: |
| He | 2 | 24,587 | 23,07 | 1,52 |
| Li⁺ | 3 | 75,640 | 74,09 | 1,55 |
| Be²⁺ | 4 | 153,896 | 152,32 | 1,58 |
| B³⁺ | 5 | 259,374 | 257,76 | 1,61 |
| C⁴⁺ | 6 | 392,091 | 390,42 | 1,67 |
| N⁵⁺ | 7 | 552,067 | 550,29 | 1,78 |
| O⁶⁺ | 8 | 739,327 | 737,36 | 1,96 |
| Ne⁸⁺ | 10 | 1195,808 | 1193,16 | 2,65 |
| Ca¹⁸⁺ | 20 | 5128,858 | 5104,79 | 24,07 |
:::

::: figure fig:hli-ions-of-two {fig=q1-08-ions-of-two width=0.9}
Electron thứ nhất tốn bao nhiêu, với chín hạt nhân có hai electron. Các chấm: bảng [@kramida2024]. Đường: @eq:hli-row. Ở cỡ hình này bạn không thấy khác biệt nào.
:::

Cái giá tăng gấp 200 lần, và công thức theo kịp nó chỉ bằng một cây bút chì và một phân số. Bây giờ hãy nhìn cột cuối (@fig:hli-rest-of-the-formula). Từ helium đến carbon (cacbon), sai số luôn ở gần 1,6 eV. Vì sao nó không tăng theo cái giá?

::: figure fig:hli-rest-of-the-formula {fig=q1-08-rest-of-the-formula width=0.9}
Bảng trừ công thức, phóng to. Phần còn lại gần như phẳng rồi tăng lên. Trên trục của điện tích, mỗi bước là gấp đôi.
:::

Hãy làm hạt nhân mạnh lên. Đám mây co lại theo $1/Z$, lực đẩy giữa các electron tăng theo $Z$, nhưng lực hút tăng theo $Z^2$. Vậy bên cạnh lực hút, lực đẩy ngày càng ít quan trọng. Phần các electron được lợi khi tránh nhau là lực đẩy làm việc lần thứ hai: chúng né sang bên, một đoạn chừng $1/Z$ kích thước của đám mây, trước một lực đẩy tăng theo $Z$. Hai thừa số khử nhau, và còn lại một lượng năng lượng cố định. (Chương 9 nói điều này cho chính xác.)

Còn ở calcium (canxi) thì phần còn lại là 24 eV. Việc này không liên quan gì đến cặp electron. Hãy lấy ion Ca¹⁹⁺, có *một* electron và không có lực đẩy nào. Cái giá của nó là 5469,9 eV, còn công thức $\tfrac12Z^2$ cho 5442,3 eV. Ở đây cũng thiếu khoảng 28 eV. Một electron ở gần 20 proton thì nhanh, chừng một phần bảy tốc độ ánh sáng. Phương trình sóng của cuốn sách này không biết thuyết tương đối, và đây là hoá đơn. Chương 5 tìm thấy dấu hiệu đầu tiên của nó ở hydrogen.

Trong chín cái giá, chỉ có cái giá của helium là đo được. Bảng in tám số kia ở trong ngoặc, vì chúng đến từ một lí thuyết đầy đủ, có thuyết tương đối và có hạt nhân chuyển động. Vậy với tám số này, ta đang so lí thuyết đơn giản của mình với một lí thuyết tốt hơn nhiều.

## Đầu nhẹ của hàng {#sec:hli-light-end}

Hãy đi theo chiều kia. Với $Z = 1$, @eq:hli-row cho −0,74 eV. Một cái giá âm: electron tự rời đi, như ta đã thấy ở @ex:hli-hydride. Nhưng hãy cộng thêm phần còn lại 1,52 eV ở hàng đầu của bảng, như thể H⁻ là một helium có hạt nhân nhỏ. Khi ấy cái giá là +0,78 eV. Giá trị đo được là 0,754. Hai electron được lợi gần như nhau khi tránh nhau, dù hạt nhân có một proton hay sáu. Chỉ với H⁻ thì phần lợi này mới lớn hơn cả cái giá.

Một hạt nhân có thể nhỏ đến mức nào mà vẫn giữ được hai electron? Tự nhiên không có hạt nhân nào có 0,95 proton, nhưng phương trình nhận mọi con số. Một đám mây có một kích thước cần $Z = 1{,}067$ (@exr:hli-critical-charge). Với 22 số hạng, chúng tôi thấy rằng electron thứ hai còn được giữ cho đến khoảng 0,91. Vậy hạt nhân nhẹ nhất của tự nhiên nằm giữa hai số ấy. H⁻ tồn tại, và chỉ tồn tại vì các electron tránh nhau.

Hôm nay bạn đã thấy ánh sáng của nó, nếu trời có nắng. Lớp khí ngoài của mặt trời phần lớn là hydrogen, ở khoảng 6300 K, và một số ít nguyên tử của nó mang thêm electron thứ hai. Năm 1939, Rupert Wildt nêu ý kiến rằng chính chúng làm lớp khí này không cho ánh sáng đi qua [@bhatia2020]. Ánh sáng có hơn 0,754 eV giải phóng electron thứ hai. Đó là ánh sáng có bước sóng dưới 1644 nm, nên mọi ánh sáng mà ta nhìn thấy đều nằm trong số đó. @fig:hli-hydride-in-the-sun có đường cong.

::: figure fig:hli-hydride-in-the-sun {fig=q1-08-hydride-in-the-sun width=0.95}
H⁻ hấp thụ ánh sáng mạnh đến mức nào, theo bước sóng. Tính ra bằng công thức đơn giản cho một electron được giữ lỏng lẻo mà Bhatia và Pesnell đã in [@bhatia2020]. Điểm cao nhất ở gần 820 nm, và quá 1644 nm thì photon quá nhỏ.
:::

Một nguyên tử hydrogen thường không làm được việc này. Electron của nó cần ít nhất 10,2 eV, và chỗ ấy nằm sâu trong vùng tử ngoại. Vậy ánh sáng ban ngày đến với bạn từ độ sâu mà ở đó khí đã đủ loãng về H⁻ để cho nó đi.

::: check chk:hli-family
1. Hãy dùng @eq:hli-row cho F⁷⁺ với $Z = 9$. Bạn cộng thêm gì vào kết quả trước khi tin nó?
2. Vì sao sai số *tương đối* của công thức với C⁴⁺ nhỏ hơn với helium?
3. Trong chín ion, ở ion nào lực đẩy giữa các electron mạnh nhất, tính bằng eV? Ở ion nào nó ít quan trọng nhất?
4. Ánh sáng 2000 nm chiếu vào H⁻. Điều gì xảy ra với electron thứ hai?
:::
