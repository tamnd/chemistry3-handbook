---
title: Lẻ và chẵn
source: content/A2-structure-determination-by-spectroscopy/02-missing-mass/05-odd-and-even.md
source_hash: 2d9c203b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đếm móc {#sec:mas-hooks}

Có những manh mối chẳng tốn gì. Đây là một manh mối không cần phần thập phân, không cần máy tính và không cần thiết bị tốt. Bạn chỉ nhìn xem một con số là lẻ hay chẵn.

Hãy ghi các nguyên tử thường gặp trong phân tử hữu cơ kèm hai con số: số khối của đồng vị phổ biến nhất, và hoá trị, tức là số liên kết mà nguyên tử tạo ra (@def:shr-valence). Hãy hình dung các liên kết là những cái móc.

| Nguyên tử | Số khối | Số móc | |
| --- | --- | --- | --- |
| H | 1, lẻ | 1, lẻ | giống |
| C | 12, chẵn | 4, chẵn | giống |
| O | 16, chẵn | 2, chẵn | giống |
| S | 32, chẵn | 2, chẵn | giống |
| F, Cl, Br, I | 19, 35, 79, 127, lẻ | 1, lẻ | giống |
| P | 31, lẻ | 3, lẻ | giống |
| Si | 28, chẵn | 4, chẵn | giống |
| N | 14, chẵn | 3, lẻ | *khác* |

Có một nguyên tử không theo hàng. Chỉ nitơ có số khối chẵn mà số móc lại lẻ.

::: figure fig:mas-odd-valence {fig=a2-02-odd-valence width=1}
Sáu nguyên tử với những cái móc của chúng. Ở năm nguyên tử, số khối và số móc cùng lẻ hoặc cùng chẵn. Nitơ phá lệ.
:::

Bây giờ hãy móc các nguyên tử lại với nhau. Mỗi liên kết dùng hai móc, mỗi bên một móc. Trong một phân tử hoàn chỉnh không còn móc nào thừa, nên tổng số móc là số chẵn. Toàn bộ bí mật chỉ có thế.

::: theorem thm:mas-nitrogen-rule (Quy tắc nitơ) {lean="none: chứng minh bên dưới chỉ đếm số lẻ và số chẵn, và chưa có tệp nào cho nó"}
Cho một phân tử gồm H, C, N, O, F, Si, P, S, Cl, Br và I. Mỗi nguyên tử là đồng vị phổ biến của nguyên tố và có số móc như trong bảng, và không còn móc nào để trống. Khi đó số khối của phân tử là lẻ nếu số nguyên tử nitơ của nó lẻ, và là chẵn nếu số nguyên tử nitơ của nó chẵn hoặc bằng không.
:::

::: proof {of=thm:mas-nitrogen-rule}
Mỗi liên kết dùng hai móc, nên tổng số móc trong phân tử gấp đôi số liên kết. Đó là một số chẵn.

Hãy đi qua từng nguyên tử và so hai tổng, tổng số móc và tổng các số khối. Với mỗi nguyên tử không phải nitơ, hai con số cùng lẻ hoặc cùng chẵn, nên hiệu của chúng là chẵn. Với mỗi nguyên tử nitơ, hiệu là $14 - 3 = 11$, một số lẻ. Vậy hiệu của hai tổng là lẻ nếu số nguyên tử nitơ lẻ, và là chẵn nếu số ấy chẵn. Tổng số móc là chẵn. Do đó tổng các số khối là lẻ đúng khi số nguyên tử nitơ lẻ.
:::

Người ta gọi đây là **quy tắc nitơ**. Chứng minh không hỏi các nguyên tử nối với nhau thế nào, và có liên kết đôi cũng không sao. Lưu huỳnh (sulfur) có bốn hay sáu móc và phosphorus (photpho) có năm móc cũng không sao, vì điều đó không biến lẻ thành chẵn. Hãy so với @eq:ske-unsaturation. Ở đó cũng vậy, số nguyên tử nitơ lẻ đòi hỏi tổng số nguyên tử hydrogen và halogen lẻ, nếu không thì $D$ không nguyên. Đó là cùng một phép đếm, một lần cho móc và một lần cho khối lượng.

::: example ex:mas-odd (Một số lẻ)
Một ion phân tử có khối lượng 185,0836. Bạn nói được gì trước khi mở máy tính, và nói được gì sau đó?

Trước: 185 là số lẻ. Nếu pic ấy là cả phân tử thì nó có một nguyên tử nitơ, hoặc ba, hoặc năm. Mọi công thức không có nitơ và mọi công thức có hai hoặc bốn đều bị gạch.

Sau: với C, H, nhiều nhất bốn N và nhiều nhất tám O, chỉ có một công thức nằm trong 5 ppm. Đó là $\ce{C12H11NO}$, ion nặng 185,0835, cách 0,5 ppm. Nó có một nguyên tử nitơ, và $D = (24 + 2 + 1 - 11)/2 = 8$. Hai manh mối không cãi nhau.
:::

::: figure fig:mas-odd-or-even {fig=a2-02-odd-or-even width=1}
Hai ion phân tử với pic nhỏ bên cạnh: 185 có một nguyên tử nitơ, 166 thì không có. Tính từ các đồng vị cho $\ce{C12H11NO}$ và $\ce{C9H10O3}$ [@nistisotopes2015].
:::

## Khi còn một móc trống {#sec:mas-rule-fails}

Trong quy tắc có mấy chữ "không còn móc nào để trống". Hãy coi trọng chúng. Nitrogen monoxide, $\ce{NO}$, có một nguyên tử nitơ và khối lượng 30. Nitrogen dioxide, $\ce{NO2}$, có một nguyên tử nitơ và khối lượng 46. Cả hai số đều chẵn, và cả hai chất đều là gốc tự do: chúng có số electron lẻ, nên một electron không ghép đôi và một móc để trống. Với chúng, quy tắc không đúng.

Những phân tử có móc trống quan trọng nhất thì ở ngay trong phổ. Hãy bẻ một liên kết, và mỗi mảnh trong hai mảnh có một móc trống. Vì thế với một mảnh sinh ra khi một liên kết đứt, mọi thứ đảo ngược: không có nitơ thì khối lượng của nó *lẻ*. Hãy nhìn lại propane. Phân tử có 44, còn các mảnh đã đứt một liên kết là 43 và 29. Còn 28 thì chẵn, nên đã có hơn một móc được mở ra rồi khép lại: $\ce{C2H4^{.+}}$ đã mất cả một phân tử, $\ce{CH4}$, và chính nó cũng là một phân tử hoàn chỉnh.

| Ion | Không có N, hoặc số N chẵn | Số N lẻ |
| --- | --- | --- |
| cả phân tử, hoặc phần còn lại khi mất đi cả một phân tử | chẵn | lẻ |
| mảnh do đứt một liên kết; phân tử thêm một proton, [M+H]⁺ | lẻ | chẵn |

Hãy đọc bảng theo cả hai chiều. Nếu một phổ có hầu hết là pic lẻ mà pic cuối cùng lại chẵn, điều đó hợp với một phân tử không có nitơ. Nếu pic cao cuối cùng lẻ thì có hai cách giải thích: một phân tử có nitơ, hoặc không phải phân tử nào cả, như 117 ở tetrachloromethane.

## Ba cái bẫy nhỏ {#sec:mas-traps}

*Tên của pic.* Quy tắc nói về số khối. Ở phân tử nhỏ, số khối là khối lượng chính xác đã làm tròn, nhưng các phần thập phân cộng dồn lại. Alkane $\ce{C31H64}$ có số khối 436, còn khối lượng chính xác của nó là 436,501. Ai làm tròn sẽ được 437 và bắt đầu đi tìm nitơ. Từ khoảng 400 u trở lên, hãy đếm số khối từ công thức và đừng làm tròn.

*Đồng vị.* Hãy lấy pic của các đồng vị phổ biến. Pic nhỏ bên cạnh, cao hơn một đơn vị, có một ¹³C, và nó lẻ ở mọi phân tử không có nitơ.

*Chiều suy luận.* Quy tắc chỉ loại trừ. Khối lượng chẵn loại trừ một nguyên tử nitơ, nhưng cho phép hai. Caffeine có bốn, và khối lượng của nó là 194.

Tóm lại, quy tắc này là một phép thử rẻ tiền mà công thức nào cũng phải qua, và nó chỉ mất một giây [@wikipedianitrogenrule2026]. Nên làm nó trước tiên, trước khi bạn tin vào danh sách mà một chương trình in ra.
