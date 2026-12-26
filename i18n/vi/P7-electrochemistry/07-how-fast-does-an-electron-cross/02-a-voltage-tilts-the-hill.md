---
title: Điện áp làm nghiêng ngọn đồi
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/02-a-voltage-tilts-the-hill.md
source_hash: 4daaa89a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một electron ở bên này và một ion ở bên kia, cách nhau chưa đến một nanômét. Sao chúng không gặp nhau ngay? Vì trước đó phải có một việc xảy ra. Ion mặc một lớp áo nước, và một phần áo phải cởi ra hoặc giãn ra. Một nguyên tử phải tìm được chỗ của mình trong kim loại. Tất cả những việc ấy tốn năng lượng trước khi trả lại chút nào. Đó là một ngọn đồi, như trong mọi phản ứng của Tập P4.

## Một ngọn đồi có hai bên bằng nhau {#sec:btv-hill}

Hãy lấy trường hợp đơn giản nhất: một giai đoạn, một electron.
$$ \mathrm{Ox} + \ce{e-}\,(\text{kim loại}) \rightleftharpoons \mathrm{Red}. $$ {#eq:btv-one-electron}
Ox có thể là một ion bạc và Red là một nguyên tử bạc, hoặc cả Ox và Red đều là những ion ở lại trong nước. Bên trái ngọn đồi là Ox và electron nằm trong kim loại. Bên phải là Red. Tập P4 nói một đám đông vượt qua một ngọn đồi cao $\Delta G^\ddagger$ nhanh đến đâu (@law:pas-eyring): tốc độ đi theo $\mathrm{e}^{-\Delta G^\ddagger/RT}$.

Lúc nghỉ, hai chiều nhanh như nhau. Vậy nhìn từ hai bên thì ngọn đồi cao bằng nhau, nếu ta đo chiều cao từ chỗ các đám đông đang đứng, có tính cả nồng độ của chúng. Hãy gọi chiều cao này là $\Delta G^\ddagger_0$. Khi đó mỗi dòng trong hai dòng điện chính là dòng trao đổi, và
$$ j_0 = \text{một hằng số} \times \mathrm{e}^{-\Delta G^\ddagger_0/RT}. $$ {#eq:btv-hill-at-rest}

::: figure fig:btv-hill-at-rest {fig=p7-07-hill-at-rest width=1}
Ngọn đồi lúc nghỉ. Bên trái là dạng oxi hoá, electron của nó còn nằm trong kim loại, bên phải là dạng khử. Từ hai bên nó cao bằng nhau, ở đây là 50 kJ/mol. Dáng của đường cong là do chúng tôi vẽ.
:::

## Điện áp kéo vào đâu? {#sec:btv-where-it-pulls}

Bây giờ hãy làm kim loại dương thêm $\eta$. Trong ba chỗ của @fig:btv-hill-at-rest, chỗ nào nhận ra điều đó?

Bên *trái* nhận ra. Ở đó electron còn nằm trong kim loại. Nó mang điện tích −1, nên trong một kim loại dương hơn thì năng lượng của nó thấp hơn. Với một mol electron, năng lượng đổi $-F\eta$. Với 0,1 V, đó là −9,65 kJ/mol. Còn ion thì ở bên ngoài, và với nó chẳng có gì thay đổi.

Bên *phải* không nhận ra. Ở đó electron đã rời kim loại. Nó ngồi trên Red, trong nước.

::: figure fig:btv-electron-in-the-metal {fig=p7-07-electron-in-the-metal width=1}
Electron trong kim loại ở ba điện thế. Cái bậc trong nước mà electron phải lên thì đứng nguyên một chỗ. Kim loại dương hơn thì giữ electron của nó ở thấp hơn. Ba hình được vẽ theo cùng một thang năng lượng.
:::

Ở đây ta giả sử cả bước $\eta$ nằm giữa kim loại và chỗ Ox với Red đang đứng. Trong nước có nhiều muối, đó là một giả thiết tốt, vì gần như toàn bộ sự thay đổi rơi trên lớp cứng (@sec:btv-what-we-assumed). Trong nước muối loãng, đó là một giả thiết tồi.

## Còn đỉnh thì sao? {#sec:btv-top}

Giữa hai bên là đỉnh đồi. Điện áp làm gì ở đó? Electron không còn ở trong kim loại, mà cũng chưa ở trên Red. Nó đang đâu đó trên đường đi, và lớp áo nước đã cởi một nửa. Vậy đỉnh cũng phải hạ xuống, nhưng ít hơn bên trái.

*Ít hơn bao nhiêu* là điều duy nhất ta không biết. Ta đặt cho điều chưa biết ấy một chữ. Khi bên trái hạ xuống $F\eta$, đỉnh hạ xuống một phần của nó, là $(1-\alpha)F\eta$. Nếu $\alpha = 0{,}5$, đỉnh dịch đi bằng nửa đoạn mà bên trái dịch (@fig:btv-tilt-the-hill).

::: figure fig:btv-tilt-the-hill {fig=p7-07-tilt-the-hill width=1 interactive=p7-tilt-the-hill}
Ngọn đồi ở ba quá thế, với $\alpha = 0{,}5$. Ở −0,2 V, bên trái đứng cao hơn 19,3 kJ/mol, ở +0,2 V thì thấp hơn 19,3. Đỉnh dịch bằng một nửa đoạn ấy. Bên phải không dịch. Các con số là chiều cao của ngọn đồi nhìn từ mỗi bên, theo kJ/mol.
:::

Bây giờ hãy đọc hai chiều cao. Nhìn từ bên phải, từ Red, ngọn đồi thấp đi đúng bằng đoạn mà đỉnh hạ xuống:
$$ \Delta G^\ddagger_\text{ox} = \Delta G^\ddagger_0 - (1-\alpha)F\eta. $$ {#eq:btv-height-ox}
Nhìn từ bên trái, đỉnh hạ xuống $(1-\alpha)F\eta$, còn mặt đất dưới chân bạn hạ xuống $F\eta$. Vậy ngọn đồi *cao thêm* phần chênh lệch:
$$ \Delta G^\ddagger_\text{red} = \Delta G^\ddagger_0 + \alpha F\eta. $$ {#eq:btv-height-red}
Hai thay đổi luôn chia nhau $F\eta$. Phần giúp cho bên này và phần gánh nặng của bên kia cộng lại thành toàn bộ.

::: definition def:btv-transfer-coefficient (Hệ số chuyển điện tích) {lean="none: một định nghĩa"}
**Hệ số chuyển điện tích** $\alpha$ là phần của sự thay đổi $F\eta$ hiện ra trong chiều cao ngọn đồi của sự khử. Phần $1-\alpha$ hiện ra trong chiều cao của sự oxi hoá. Nó không có đơn vị, và với một giai đoạn có một electron, nó nằm giữa 0 và 1.
:::

::: figure fig:btv-where-the-top-stands {fig=p7-07-where-the-top-stands width=1}
Cùng một độ nghiêng với ba vị trí của đỉnh. Khi đỉnh gần bên trái, nó đi theo bên trái, và $\alpha$ nhỏ. Khi đỉnh gần bên phải, nó hầu như không dịch, và $\alpha$ lớn. Các chiều cao là số tính ra, còn dáng đồi là do chúng tôi vẽ.
:::

@fig:btv-where-the-top-stands cho chữ này một ý nghĩa. $\alpha$ gần 0 nói rằng ở đỉnh, electron vẫn còn giống một electron trong kim loại. $\alpha$ gần 1 nói rằng nó đã rất giống một electron trên Red. Với nhiều phản ứng, giá trị đo được không xa một nửa.

## Hai ngọn đồi cho hai hàm mũ {#sec:btv-two-exponentials}

Mọi mảnh đã ở trên bàn, và @fig:btv-path-to-two-exponentials xếp chúng theo thứ tự.

::: figure fig:btv-path-to-two-exponentials {fig=p7-07-path-to-two-exponentials width=1}
Từ một ngọn đồi đến phương trình. Điện áp chỉ đi vào ở một chỗ.
:::

::: derivation der:btv-tilted-hill (Từ ngọn đồi nghiêng đến dòng điện) {lean="none: một chuỗi giả thiết vật lí, rồi hai dòng đại số"}
**Sự oxi hoá.** Dòng điện của nó đi theo $\mathrm{e}^{-\Delta G^\ddagger_\text{ox}/RT}$. Đưa @eq:btv-height-ox vào. Phần có $\Delta G^\ddagger_0$ cùng hằng số đứng trước là dòng trao đổi của @eq:btv-hill-at-rest, và cái còn lại là một hệ số nhân:
$$ j_\text{ox} = j_0\,\mathrm{e}^{(1-\alpha)F\eta/RT}. $$

**Sự khử.** Làm như thế với @eq:btv-height-red, thêm dấu trừ cho chiều:
$$ j_\text{red} = -j_0\,\mathrm{e}^{-\alpha F\eta/RT}. $$

**Tổng.** Đồng hồ cho thấy cả hai gộp lại, $j = j_\text{ox} + j_\text{red}$.
:::

::: law law:btv-butler-volmer (Phương trình Butler-Volmer)
Với một giai đoạn có một electron, chừng nào nguồn cung ở bề mặt còn tốt như ở xa bề mặt,
$$ j = j_0\left[\mathrm{e}^{(1-\alpha)F\eta/RT} - \mathrm{e}^{-\alpha F\eta/RT}\right]. $$ {#eq:btv-butler-volmer}
:::

::: lean law:btv-butler-volmer
**Máy tính đã kiểm tra điều này.** Lean nhận phương trình này và hỏi nó nói gì. Dòng điện tăng ở mỗi bước lên một $\eta$ cao hơn, và nó chỉ bằng không ở $\eta = 0$. Với $\alpha$ nằm giữa 0 và 1, mỗi dòng điện, theo cả hai chiều và lớn bao nhiêu cũng được, ứng với đúng một quá thế. Chính phương trình thì đưa vào làm giả thiết. Nó là một mô hình, và chỉ thí nghiệm mới kiểm tra được nó.
:::

**Phương trình Butler-Volmer** có hai con số thuộc về điện cực, $j_0$ và $\alpha$. Phần còn lại là các hằng số và nhiệt độ. Hệ số $F/RT$ bằng 38,9 cho mỗi vôn ở 25 °C, nên trong số mũ này một vôn là một thứ rất lớn. Bí mật của trang mở đầu chỉ có thế. *Nhiệt cho electron 2,5 kJ/mol để xoay xở, còn một phần mười vôn dời ngọn đồi đi khoảng gấp đôi số ấy.*

::: example ex:btv-factor-of-a-volt (Một phần mười vôn làm được gì)
Một sự oxi hoá chạy nhanh hơn bao nhiêu lần với $\eta = \qty{0.10}{V}$, và với 1,0 V? Lấy $\alpha = 0{,}5$ và 25 °C.

*0,10 V.* Số mũ là $0{,}5 \times 38{,}92 \times 0{,}10 = 1{,}946$, và $\mathrm{e}^{1{,}946} = 7{,}0$.

*1,0 V.* Số mũ lớn gấp mười, nên hệ số là $7{,}0^{10} = 2{,}8\times10^8$.

*Cách thứ hai.* Ngọn đồi của sự oxi hoá thấp đi $0{,}5 \times 9{,}65 = \qty{4.82}{kJ/mol}$, và $\mathrm{e}^{4{,}82/2{,}479} = 7{,}0$.

*So với nhiệt.* Hãy lấy một phản ứng có ngọn đồi 50 kJ/mol. Muốn nó nhanh gấp bảy bằng ngọn lửa, bạn phải làm nó ấm từ 25 lên 57 °C. Một phần mười vôn làm được ngay lập tức, và chỉ ở một chỗ.
:::

Vì thế người ta thích điện cực. Một cái núm trên bàn làm ngọn đồi trong nước cao lên hay thấp xuống bao nhiêu tuỳ ý, và không có gì nóng lên. Tập P4 không có cái núm nào như vậy.

## Ta đã giả sử những gì? {#sec:btv-what-we-assumed}

Bốn điều, và mỗi điều đều gãy ở đâu đó.

1. *Một giai đoạn, một electron.* Hydrogen cần hai electron cho mỗi phân tử, oxygen cần bốn. Khi đó có một giai đoạn chậm nhất, và phương trình vẫn đúng dáng trên nhánh mà giai đoạn này quyết định. Nhưng $\alpha$ và $j_0$ không còn mang ý nghĩa như ở đây nữa (@sec:btv-two-stories).
2. *Nguồn cung tốt.* Ta lấy nồng độ ở bề mặt như lúc nghỉ. Một dòng điện lớn ăn hết những gì có ở đó. Chương 9 nói về cơn đói đến sau đó, và Chương 10 nói về cả hai cùng lúc.
3. *Cả bước điện áp rơi giữa kim loại và ion phản ứng.* Với 0,1 mol/L muối và một bước 0,5 V, khoảng 0,08 V rơi trong đám mây ở trước lớp cứng (Chương 4). Trong dung dịch loãng, phần này lớn hơn và làm hỏng phương trình.
4. *$\alpha$ không phụ thuộc $\eta$.* Nếu dáng đồi giữ nguyên, thì khi nghiêng nhiều, đỉnh trượt đi trên nó, và $\alpha$ thay đổi chậm. Còn vì sao ngọn đồi lại có chiều cao và dáng ấy là chuyện của Tập P12.

Hãy thử đoán xem ở đâu bốn giả thiết ít gây hại nhất. Một cái đẩy ngắn, một cái nhìn nhanh, một dung dịch muối đặc, và một phản ứng mà một electron đi qua, ngoài ra không có gì xảy ra.

::: figure fig:btv-check-which-hill {fig=p7-07-check-which-hill width=1}
Cho câu hỏi 1. Bốn ngọn đồi sau khi thế đã đổi. Đường nét đứt là ngọn đồi lúc nghỉ.
:::

::: check chk:a-voltage-tilts-the-hill
1. Ngọn đồi nào trong @fig:btv-check-which-hill thuộc về một điện cực mà sự oxi hoá thắng, với $\alpha$ gần một nửa? Hãy nói từng ngọn đồi còn lại sai ở đâu.
2. Vì sao bên phải ngọn đồi đứng nguyên một chỗ khi bạn đổi thế của kim loại?
3. Một điện cực có $\alpha = 0{,}3$. Bạn làm nó dương thêm 0,10 V. Mỗi chiều cao trong hai chiều cao đổi bao nhiêu kJ/mol? Chiều nào được giúp nhiều hơn so với khi $\alpha = 0{,}5$?
4. Bạn của bạn nói: "Với $\alpha = 0{,}5$ thì chỉ một nửa số electron qua được." Hãy sửa lại câu này.
:::
