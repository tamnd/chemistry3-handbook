---
title: Hai hàng dấu trừ
source: content/B3-molecular-biology-for-chemists/02-the-double-helix-as-a-material/02-two-lines-of-minus.md
source_hash: 80f88d33
translator: agent:vi-2026-12
reviewed_by: ""
---

Mặt ngoài của một chuỗi xoắn chẳng liên quan gì đến các chữ. Đó là một cặp đường, và mỗi đường mang một điện tích âm ở mỗi bậc. Các điện tích cùng dấu đẩy nhau. Vậy chuỗi xoắn sống với một lực ở bên trong muốn xé nó ra, và nó sống với lực ấy suốt ngày đêm. Thứ giữ hoà bình là nước ở quanh nó, hay đúng hơn là những gì tan trong nước.

## Sáu điện tích trên một nanômét {#sec:dhm-six-charges}

::: figure fig:dhm-minus-lines {fig=b3-02-minus-every-few-angstroms width=1}
Một đoạn chuỗi xoắn, vẽ thành hai hàng phosphate, trong ít muối và trong nhiều muối. Quanh nó có nhiều ion dương hơn ion âm. Dải màu nhạt là độ dài Debye. Số ion trong hình không theo tỉ lệ.
:::

::: example ex:dhm-charges (Đông đúc đến mức nào?)
**Trên một nanômét chuỗi xoắn có bao nhiêu điện tích, và một điện tích cảm thấy bao nhiêu điện tích trong số đó?** *Mỗi cặp có hai phosphate, và các cặp cách nhau 0,332 nm.*

*Trên một nanômét:* $2/0{,}332 = 6{,}0$. Gen insulin có 1431 cặp. Nó dài 475 nm và mang 2860 điện tích.

*Ai cảm thấy ai?* Một điện tích còn được cảm thấy ở khoảng cách chừng một độ dài Debye. Ở 0,15 mol/L muối, đó là $0{,}304/\sqrt{0{,}15} = 0{,}78$ nm. Dọc theo trục, đó là hơn hai cặp một chút về mỗi phía. Ở 0,01 mol/L, đó là $0{,}304/\sqrt{0{,}01} = 3{,}0$ nm, tức chín cặp về mỗi phía.

*Vậy* trong nước muối loãng, mỗi phosphate có số hàng xóm để cãi nhau nhiều gấp khoảng bốn lần. Còn trong nước tinh khiết thì hầu như không có đám mây nào. Các ion dương duy nhất là những ion mà DNA đã tự mang theo, mỗi phosphate một ion.
:::

Vì sao điều này *mở* chuỗi xoắn ra? Hãy so sánh hai trạng thái. Trong chuỗi xoắn, hai hàng nằm cạnh nhau, cách nhau 2 nm. Sau khi nóng chảy, mỗi mạch ở riêng. Nó chỉ còn một nửa số điện tích, và nó mềm, nên nó uốn được để các điện tích xa nhau ra. Mở ra là nhẹ gánh. Trong nhiều muối thì gánh ấy vốn nhỏ, vì đám mây đã che các điện tích từ trước. Trong ít muối thì nó lớn. *Muối không dán hai mạch lại. Nó lấy đi một lí do để rời nhau.*

Có một cách kể thứ hai, và nó cho cùng một câu trả lời. Một chuỗi xoắn với điện tích dày đặc giữ một đám đông ion dương ở sát mình. Khi nó nóng chảy, một phần đám đông được thả vào nước. Trong nước muối loãng, đó là thêm được rất nhiều tự do, vì nước gần như trống. Trong nước muối đặc thì chỉ thêm được chút ít, vì các ion đi từ đám đông này sang đám đông khác. Bạn đã biết lối nghĩ này từ hơi ở trên một chất lỏng: đi sang một căn phòng trống thì dễ hơn.

## Phép cộng có thêm muối {#sec:dhm-sum-with-salt}

Câu chuyện thứ hai cho ngay một công thức. Phần được thêm của một hạt đi vào dung dịch có nồng độ $c$ thay đổi theo $-R\ln c$. Nếu mỗi bậc của chuỗi xoắn đều thả ra cùng một phần nhỏ của một ion, thì entropy của tổng có thêm một số hạng.

::: law law:dhm-salt (Muối và chuỗi xoắn) {lean="none: một quy tắc khớp với các đường nóng chảy đo được"}
Với một chuỗi xoắn ngắn có $n$ bậc, trong nước chứa các ion dương mang một điện tích ở nồng độ $c$ từ 0,01 đến 1 mol/L, enthalpy giữ nguyên, còn entropy của sự hình thành chuỗi xoắn là

$$ \Delta S^\circ(c) = \Delta S^\circ(1\ \text{mol/L}) + \qty{1.54}{}\ \mathrm{J/(mol\,K)} \cdot n \ln\frac{c}{1\ \text{mol/L}} . $$ {#eq:dhm-salt}
:::

Con số 1,54 là kết quả của phép khớp với 26 chuỗi xoắn ngắn, và SantaLucia cho nó một sai số lớn hơn một phần tư [@santalucia1998]. Hãy chia nó cho $R$, và bạn được 0,19. Vậy trong quy tắc này, mỗi bậc thả ra khoảng một phần năm ion. Đừng tìm một phần năm ion ấy dưới kính hiển vi. Đó là một trung bình lấy trên cả đám mây.

Logarit của một số nhỏ hơn một thì âm. Vậy khi có ít muối hơn, $\Delta S^\circ$ âm hơn, chuỗi xoắn đáng giá ít hơn, và @eq:dna-melt cho một nhiệt độ thấp hơn. Đó là câu đố ở trang đầu, gói trong một dòng.

::: example ex:dhm-salt (Hai mươi chữ trong bốn thứ nước)
**Chuỗi xoắn của AGCCTTTGTGAACCAACACC nóng chảy ở những nhiệt độ nào trong 1; 0,15; 0,05 và 0,01 mol/L muối, khi có 1 µmol/L mạch?** *Trước hết là tổng các bậc, rồi đến muối, rồi đến công thức.*

*Tổng.* Chuỗi xoắn có $n = 19$ bậc, một đầu có A và một đầu có C. Trong 1 mol/L, bảng cho enthalpy −646,0 kJ/mol và entropy −1741,4 J/(mol K). (Một chương trình đã cộng chúng với thêm một chữ số. Tính bằng tay, bạn có thể được nhiều hơn 0,2.)

*Các mạch.* Đó là hai mạch khác nhau, nên $R\ln(C/4) = 8{,}314 \times \ln(2{,}5\times10^{-7}) = -126{,}4$ J/(mol K).

*Muối* cho $1{,}54 \times 19 \times \ln c = 29{,}3 \ln c$.

| $c$, mol/L | $29{,}3 \ln c$, J/(mol K) | toàn bộ $\Delta S$, J/(mol K) | $T_\mathrm{m}$ |
| ---: | ---: | ---: | ---: |
| 1 | 0 | −1867,8 | 72,7 °C |
| 0,15 | −55,5 | −1923,3 | 62,7 °C |
| 0,05 | −87,6 | −1955,4 | 57,2 °C |
| 0,01 | −134,7 | −2002,5 | 49,5 °C |

*Kiểm tra một dòng.* $646\,000/1955{,}4 = 330{,}4$ K, và đó là 57,2 °C.

*Độ lớn.* Từ dòng đầu đến dòng cuối, muối ít đi một trăm lần làm mất 23 độ. Còn biển thì sao? Trong một kilôgam nước biển có 0,47 mol $\ce{Na+}$ [@wikipediaseawater2026]. Con số này cho 69 °C.
:::

::: figure fig:dhm-melting-and-salt {fig=b3-02-melting-and-salt interactive=slide-the-salt width=1}
Nhiệt độ nóng chảy của hai mươi cặp theo lượng muối, trên một trục logarit. Đường này gần như thẳng, và mỗi lần nhân mười đáng giá khoảng 11 độ. Tính theo @eq:dhm-salt. Trên màn hình, bạn dời lượng muối và thấy cả đường nóng chảy đi theo.
:::

Trong @fig:dhm-melting-and-salt, những *thừa số* bằng nhau cho những bước bằng nhau. Bạn đi từ 1 đến 0,1 hay từ 0,1 đến 0,01 thì chênh lệch vẫn như nhau. Với chuỗi xoắn dài, độ dốc lớn hơn, khoảng 16,6 độ cho mỗi lần nhân mười [@wikipediahyperchromicity2026]. SantaLucia tìm được 11,7 cho chuỗi ngắn và 16,2 cho chuỗi dài [@santalucia1998]. Chuỗi xoắn ngắn có hai đầu, và ở gần một đầu thì có ít điện tích phải che hơn.

Và đây là một câu trả lời chúng tôi còn nợ bạn. Vì sao muối lại làm thay đổi một sự *xếp chồng* không có điện tích nào trong đó? Trong thí nghiệm với mạch bị cắt, sự xếp chồng tốt lên khi có nhiều muối hơn, khoảng 1,7 kJ/mol từ 0,015 đến 0,1 mol/L [@yakovchuk2006]. Khi hai tấm khép lại, các phosphate bên cạnh chúng cũng lại gần nhau hơn. Bạn không thể có các mặt mà không có các điện tích. Con số ta gọi là xếp chồng chứa cả hai.

## Hai điện tích trên một ion {#sec:dhm-magnesium}

::: figure fig:dhm-magnesium {fig=b3-02-magnesium-sits-closer width=1}
Các ion mang một điện tích làm thành một đám mây lỏng lẻo. Một ion mang hai điện tích được giữ chặt hơn và có trọng lượng hơn, tuy nó ít hơn nhiều.
:::

Cho đến đây, mọi ion dương đều mang một điện tích. Magnesium mang hai. Một phosphate hút nó mạnh gấp đôi, và nó đứng được giữa hai phosphate. Một ít magnesium làm được việc của nhiều natri. Nhóm của Richard Owczarzy đã đo nhiều chuỗi xoắn trong những hỗn hợp muối và đưa ra một phép thử đơn giản [@owczarzy2008]. Hãy lấy căn bậc hai của nồng độ magnesium rồi chia cho nồng độ của các ion mang một điện tích, cả hai tính bằng mol/L. Dưới 0,22, bạn có thể quên magnesium đi. Trên mức ấy, magnesium có tiếng nói lớn hơn.

Hãy thử với biển: $\sqrt{0{,}053}/0{,}47 = 0{,}49$ [@wikipediaseawater2026]. Trong nước biển, natri nhiều gấp chín lần magnesium, vậy mà magnesium quyết định. Công thức của chúng ta với $\ln c$ không biết gì về chuyện này. *Trước khi dùng công thức, hãy hỏi trong cốc có những ion nào.*

::: check chk:dhm-two-salts
::: figure fig:dhm-check-salts {fig=b3-02-check-two-salts width=1}
Cùng một chuỗi xoắn trong hai thứ nước. Mỗi đường cong cho biết tỉ lệ các chuỗi xoắn đã mở. Tính ra.
:::

1. Trong @fig:dhm-check-salts, đường cong nào thuộc về thứ nước có nhiều muối hơn?
2. Chúng cách nhau 11 độ. Hai lượng muối hơn kém nhau bao nhiêu lần?
3. Có người làm ấm cả hai thứ nước đến 58 °C. Trong mỗi thứ, người ấy thấy gì?
4. Bạn làm thế nào để một chuỗi xoắn nóng chảy ở 37 °C, khi bạn chỉ được thay đổi nước chứ không được thay đổi nhiệt độ?
:::
