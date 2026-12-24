---
title: Vách đứng của pM
source: content/A1-quantitative-analysis/07-complexes-and-hard-water/03-the-cliff-in-pm.md
source_hash: dddd8dbf
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 5 bạn đi theo các proton, và vì số lượng của chúng chạy qua nhiều luỹ thừa của mười, bạn đi theo pH. Ở đây bạn đi theo kim loại tự do, và nó cũng chạy qua chừng ấy luỹ thừa. Vậy hãy viết nó theo cùng một cách.

::: definition def:edt-pm (pM) {lean="none: một định nghĩa, không có gì để chứng minh"}
Với một ion kim loại M, *pM* là logarit của nồng độ tự do của nó tính bằng mol/L, lấy dấu trừ: $\mathrm{pM} = -\log_{10}[\ce{M}]$. Với calcium, người ta viết pCa. Kim loại đang ngồi trong một phức chất thì không tính.
:::

pCa cao nghĩa là ít calcium tự do. Trong nước của làng dưới, tất cả calcium và magnesium đều tự do, cộng lại là 2,50 mmol/L. Lúc này hãy coi tất cả là calcium. Khi đó pCa là 2,60. @fig:edt-three-views cho thấy thứ nước này theo ba cách.

::: figure fig:edt-three-views {fig=a1-07-three-views-hard-water width=1}
Cùng một thứ nước, ba lần: điều bạn thấy, những gì bơi trong đó, và điều nhà hoá học viết. Ở hình giữa, hàng nghìn hàng vạn phân tử nước cho mỗi ion không được vẽ.
:::

## Ba điểm và một vách đứng {#sec:edt-three-points}

Bạn không cần máy tính để có đường cong. Ba điểm và một ý là đủ: trước điểm cuối, phần calcium còn thừa quyết định, và sau điểm cuối thì phần EDTA còn thừa quyết định.

::: example ex:edt-curve (Đường cong tính bằng tay)
50,00 mL calcium 2,50 mmol/L đứng trong một dung dịch đệm pH 10, ở đó $\log_{10} K' = 10{,}25$. Trong burette là EDTA 0,0100 mol/L. Bình chứa 0,125 mmol calcium, nên điểm cuối ở 12,50 mL.

**Nửa đường, 6,25 mL.** Một nửa calcium đã bị lấy. Còn lại 0,0625 mmol trong 56,25 mL: 1,11 mmol/L, pCa = 2,95. Trong cả nửa đầu của phép chuẩn độ, pCa tăng được 0,35.

**Ngay trước điểm cuối, 12,40 mL.** Còn lại 0,0010 mmol trong 62,40 mL. pCa = 4,80.

**Ở điểm cuối, 12,50 mL.** Không bên nào còn thừa. Phức chất có nồng độ $0{,}125/62{,}50 = 2{,}00$ mmol/L. Một vài phức chất đang mở, và mỗi cái mở cho một calcium và một càng tự do, nên $[\ce{Ca^2+}] = [\mathrm{Y}'] = x$. Từ @eq:edt-conditional
$$ x = \sqrt{\frac{\qty{0.00200}{}}{10^{\qty{10.25}{}}}} = \qty{3.4}{} \times 10^{-7}\ \mathrm{mol/L}, \qquad \mathrm{pCa} = \qty{6.48}{} . $$

**Ngay sau điểm cuối, 12,60 mL.** Lúc này thừa 0,0010 mmol EDTA, so với 0,125 mmol phức chất. Tỉ lệ là 1 trên 125. Vậy $[\ce{Ca^2+}] = 125/K'$ và pCa = 10,25 − 2,10 = 8,15.

**Ở 25,00 mL.** Đây là hai lần thể tích của điểm cuối, và có bao nhiêu phức chất thì có bấy nhiêu EDTA tự do. Khi đó $[\ce{Ca^2+}] = 1/K'$, và pCa = $\log_{10} K'$ = 10,25.

**Kiểm tra lại.** Đường cong chính xác, tính bằng một phương trình cho mọi thể tích, cho 2,95; 4,79; 6,48; 8,16 và 10,25.
:::

Từ 12,40 đến 12,60 mL, khoảng bốn giọt, pCa nhảy 3,4 đơn vị. Trước đó nó cần 12 mL cho hai đơn vị (@fig:edt-pca-curve). Điểm cuối nổi lên như một bậc thềm trên sàn nhà.

::: figure fig:edt-pca-curve {fig=a1-07-pca-curve width=1}
Đường cong của pCa ở pH 10. Ở phần đầu, calcium tự do quyết định, và ở phần cuối thì EDTA tự do quyết định. Năm điểm của ví dụ được đánh dấu.
:::

Trong lúc ấy các ion làm gì? Trong @fig:edt-crowd bạn có thể đếm chúng. Ở hộp thứ nhất có calcium tự do bên cạnh những cái càng đã khép. Ở điểm cuối chỉ toàn càng đã khép, vì những cái mở quá ít nên không vẽ ra được. Sau đó, những cái càng trống bơi khắp nơi và đợi thứ calcium không bao giờ đến.

::: figure fig:edt-crowd {fig=a1-07-what-swims-at-each-part width=1}
Đám đông ở nửa đường, ở điểm cuối và ở một lần rưỡi điểm cuối. Với mỗi hộp, hãy đếm calcium tự do và càng tự do.
:::

Nếu bạn nghĩ mình đã gặp đường cong này rồi, hãy nhìn @fig:edt-same-cliff. Acid và base của Chương 5 cũng vẽ ra nó. Có một chỗ khác nhau buồn cười. Với một acid yếu, đoạn phẳng ở p$K_\mathrm{a}$ nằm trước vách đứng, ở nửa đường (@sec:buf-half-way). Ở đây đoạn phẳng ở $\log_{10} K'$ nằm sau nó, ở hai lần thể tích. Trong cả hai trường hợp, hằng số cho biết chỗ mà hai bên của một cặp có lượng bằng nhau. Acid và base của nó bằng nhau ở nửa đường. Phức chất và càng trống chỉ bằng nhau khi bạn đã thêm mọi thứ hai lần.

::: figure fig:edt-same-cliff {fig=a1-07-same-cliff-as-acid width=1}
Hai đường cong có cùng một hình dạng. Bên trái, acetic acid với một base mạnh. Bên phải, calcium với EDTA. Dấu trên mỗi đường cong là chỗ bạn đọc được hằng số.
:::

## Ba giá trị pH, ba vách đứng {#sec:edt-three-cliffs}

Bây giờ ta quay lại phần dự đoán ở trang đầu. Người bạn có calcium trong một cốc nước ở pH 5. Hãy lấy cái bình của ví dụ và không đổi gì ngoài dung dịch đệm.

| pH | $\log_{10} K'$ | pCa ở 12,40 mL | ở 12,50 mL | ở 12,60 mL | bước nhảy | calcium còn tự do ở điểm cuối |
| --- | --: | --: | --: | --: | --: | --: |
| 10 | 10,25 | 4,79 | 6,48 | 8,16 | 3,4 | 0,02 % |
| 7 | 7,39 | 4,70 | 5,05 | 5,39 | 0,7 | 0,45 % |
| 5 | 4,26 | 3,50 | 3,52 | 3,53 | 0,02 | 15 % |

Ở pH 5 hoàn toàn không có vách đứng (@fig:edt-three-cliffs). Phép chuẩn độ không phải là làm được nhưng kém. Nó không làm được. Hằng số của bảng, $5 \times 10^{10}$, vẫn lớn như trước, mà chẳng giúp được gì, vì những bàn tay đang bận.

::: figure fig:edt-three-cliffs {fig=a1-07-three-ph-three-cliffs interactive=cliff-by-constant width=1}
Cùng một lượng calcium ở pH 10, 7 và 5. Các đường cong là một đường cho đến sát điểm cuối. Bước nhảy được tính từ 12,40 đến 12,60 mL. Trong bản web bạn chọn hằng số bền điều kiện và nồng độ, và độ cao của bước nhảy được ghi bên cạnh đường cong.
:::

Hãy để ý chỗ các đường cong tách nhau. Trước điểm cuối, chúng nằm chồng lên nhau, vì ở đó phần còn thừa là calcium tự do, và chẳng ai hỏi đến hằng số. Sau điểm cuối, mỗi đường leo lên $\log_{10} K'$ của riêng nó rồi ở lại đó. Vậy hằng số đặt ra cái trần, và nồng độ đặt ra cái sàn. Vách đứng là thứ nằm vừa giữa hai cái ấy.

## Lớn bao nhiêu là đủ? {#sec:edt-ten-to-eight}

Cuối cùng bạn có thể thấy $10^8$ từ đâu mà có.

::: derivation der:edt-ten-to-eight (Quy tắc mười luỹ thừa tám) {lean="none: một phép suy ra trên giấy, một phép ước lượng cho tỉ phần tự do nhỏ"}
Ở điểm cuối, phức chất có nồng độ $c$, và một tỉ phần nhỏ $f$ của nó đang mở. Khi đó kim loại tự do và EDTA tự do đều là $f c$, và
$$ K' = \frac{c}{(f c)^2} = \frac{1}{f^2 c} , \qquad f = \frac{1}{\sqrt{K' c}} . $$ {#eq:edt-free-share}
Bạn muốn nhiều nhất 0,1 phần trăm đang mở, nên $f = 10^{-3}$. Điều này đòi hỏi
$$ K' c \ge 10^{6} . $$ {#eq:edt-ten-to-six}
Với 0,01 mol/L trong bình, $K'$ phải là $10^8$.
:::

Vậy $10^8$ không phải là một định luật tự nhiên. Nó là một mong muốn, một phần nghìn, ghép với một nồng độ thường gặp. Ai bằng lòng với một phần trăm thì chỉ cần $K'c = 10^4$. Còn trong nước loãng, đòi hỏi tăng lên: với 2 mmol/L, quy tắc đòi $5 \times 10^8$.

Hãy so điều này với ranh giới của Chương 5. Ở đó $K_\mathrm{a}c'$ phải là $10^{-8}$, và khi ấy vách đứng trong khoảng ± 0,1 phần trăm thể tích cao 0,42 đơn vị (@sec:abt-will-it-work). Hãy đặt $K'c = 10^6$ vào đường cong chính xác ở đây, và vách đứng trong khoảng ± 0,1 phần trăm lại là 0,42. Đó là cùng một ranh giới. Một cái máy dùng được nó, còn con mắt thì muốn thêm một ít.

Magnesium ở pH 10 cho thấy điều đó nghĩa là gì. $\log_{10} K'$ của nó là 8,35, nhưng trong nước loãng với 2 mmol/L, tích $K'c$ chỉ là $4{,}5 \times 10^5$, hơi dưới đường ranh giới. Từ 12,40 đến 12,60 mL, pMg đi từ 4,78 đến 6,27. Như thế là đủ cho một chất màu, và cho một kết quả đúng đến khoảng nửa phần trăm. Với độ cứng của nước, không ai đòi hơn.

::: check chk:edt-will-it-work
Có người muốn chuẩn độ magnesium ở pH 7, vì dung dịch đệm ammonia có mùi. Cái bình vẫn như trong ví dụ, với 2,50 mmol/L magnesium thay cho calcium.

1. Tính $\log_{10} K'$ của magnesium ở pH 7.
2. Ở điểm cuối, tỉ phần nào của magnesium còn tự do? Dùng @eq:edt-free-share.
3. Đường cong nào trong @fig:edt-check-works là phép chuẩn độ này, A, B hay C?
4. Bạn sẽ nói gì với người ấy?
:::

::: figure fig:edt-check-works {fig=a1-07-check-will-it-work width=1}
Dùng cho phần kiểm tra. Ba đường cong của pMg cho cùng một cái bình, ở ba giá trị pH.
:::

Bây giờ bạn có một vách đứng, cao hơn ba đơn vị. Nhưng bạn không nhìn thấy nó. Calcium không màu trước điểm cuối và không màu sau điểm cuối, và EDTA cũng vậy. Phải có ai đó kêu lên "bây giờ".
