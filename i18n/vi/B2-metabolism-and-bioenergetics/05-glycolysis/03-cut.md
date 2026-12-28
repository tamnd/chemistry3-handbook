---
title: Cắt
source: content/B2-metabolism-and-bioenergetics/05-glycolysis/03-cut.md
source_hash: 15a3b426
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chuỗi nguyên tử carbon rất bền. Kéo hai nguyên tử carbon rời nhau ra thì một liên kết C−C tốn khoảng 350 kJ/mol, và không enzyme nào kéo mạnh đến thế. Nhưng một liên kết đâu cứ phải bị giật đứt. Nó mở ra được nếu cặp electron của nó có một chỗ tốt để đến. Bước 4 nói về chỗ ấy.

## Hai electron có chỗ để đến {#sec:gly-place-to-go}

Hãy lấy fructose 1,6-bisphosphate ở dạng mở. Nhóm C=O nằm ở carbon số 2. Carbon số 4, cách đó hai chỗ, có một OH. Bây giờ hãy theo các cặp electron trong @fig:gly-arrows-cut.

::: figure fig:gly-arrows-cut {fig=b2-05-arrows-of-the-cut width=1}
Nhát cắt. *Bên trái:* một base nhận proton của nhóm OH trên carbon số 4. Oxygen tạo liên kết đôi với carbon của mình, cặp electron giữa carbon số 3 và carbon số 4 dời sang, và nhóm C=O ở đầu kia đón lấy. *Bên phải:* hai mảnh ba carbon. Mảnh dưới là một aldehyde. Mảnh trên là một enolate, nó nhận một proton và trở thành ketone.
:::

1. Base nhận proton của nhóm OH trên carbon số 4. Cặp electron ở lại trên oxygen.
2. Cặp này dời vào và làm ra một nhóm C=O ở carbon số 4. Carbon chỉ có chỗ cho bốn liên kết, nên một liên kết khác phải mở ra. Đó là liên kết với carbon số 3.
3. Cặp electron của liên kết vừa mở đi đến carbon số 3 rồi vào một liên kết đôi mới. Cặp electron của nhóm C=O cũ đi sang oxygen của nó.

Không lúc nào có một electron không có chỗ. Vì thế liên kết mở được ở đây, và không ở đâu khác trong chuỗi. Giữa carbon số 5 và carbon số 6 thì không có nhóm C=O nào đủ gần để đón cặp electron.

Nếu đã đọc O2, bạn biết phản ứng này theo chiều kia. Hai phân tử C=O nối lại, và sản phẩm có một OH cách nhóm C=O của nó hai chỗ. Đó là *phản ứng aldol*, và bước 4 là phản ứng aldol chạy ngược (@sec:ald-cut).

*Còn lại gì?* Mảnh trên có carbon số 1, 2 và 3 của glucose. Đó là *dihydroxyacetone phosphate*, một ketone. Mảnh dưới có carbon số 4, 5 và 6. Đó là *glyceraldehyde 3-phosphate*, một aldehyde. Mỗi mảnh có một tay cầm.

## Một chỗ tốt hơn, nhờ một lysine {#sec:gly-lysine}

Nhóm C=O đón cặp electron, nhưng đón không vui vẻ gì: một điện tích âm trên oxygen này chẳng dễ chịu chút nào trong nước ở pH 7. Enzyme của tế bào chúng ta, *aldolase*, giúp một tay rất khéo. Một lysine của túi có nhóm $\ce{NH2}$ ở đầu mút. Nó tạo liên kết với carbon số 2, và nước rời đi. Bây giờ ở chỗ C=O cũ là một C=N⁺ [@wikipediaaldolase2026].

::: figure fig:gly-lysine {fig=b2-05-aldolase-lysine width=0.95}
Chỗ đón cặp electron, vẽ hai lần. *Bên trái:* C=O đón nó và mang một điện tích âm. *Bên phải:* lysine của enzyme đã tạo ra một C=N⁺. Nó đón cặp electron, và điện tích dương của nó biến mất. Không phải tạo ra điện tích mới nào.
:::

Một nguyên tử nitơ có điện tích dương kéo cặp electron mạnh hơn nhiều so với một oxygen không có điện tích ấy. Khi cặp electron đã đến, điện tích cũng hết. Cuối cùng nước trở lại, giải phóng lysine, và ketone rời đi. Enzyme lại như lúc đầu. Chất xúc tác thì phải làm được như thế.

## Một phản ứng ghét chỗ đông {#sec:gly-dilution}

Giá trị chuẩn của nhát cắt là +23,9 kJ/mol. Đây là con số tệ nhất trên cả con đường. Người học gặp nó lần đầu có thể nghĩ rằng đường phân phải dừng ở đây. Trong hồng cầu, bước này chạy suốt ngày.

::: example ex:gly-the-cut (Cộng 23,9 mà vẫn chạy)
Hồng cầu có 0,031 mmol/L fructose 1,6-bisphosphate, 0,14 mmol/L ketone và 0,019 mmol/L aldehyde. *Hằng số $K'$ của nhát cắt ở 37 °C là bao nhiêu? Trong tế bào phản ứng có chạy không?*

*Lời giải.* Từ $\Delta G'^\circ = -RT \ln K'$ ta được
<!-- chb:allow N007 the energy is given in the example, from the table that it cites; the volume names no table of its own -->
$$ K' = \mathrm{e}^{-\qty{23.9}{}/\qty{2.579}{}} = \qty{9.4}{} \times 10^{-5}. $$
Hai phân tử sinh ra từ một phân tử, nên hằng số có đơn vị theo sau: $\qty{9.4e-5}{mol/L}$. Trong tế bào, thương số là
$$ Q = \frac{(\qty{1.4}{} \times 10^{-4}) \times (\qty{1.9}{} \times 10^{-5})}{\qty{3.1}{} \times 10^{-5}} = \qty{8.6e-5}{mol/L}. $$
Nó nhỏ hơn $K'$ một chút. Vậy $\Delta G = 2{,}579 \times \ln(8{,}58/9{,}45)$, vào khoảng $-0{,}25$ kJ/mol. (Hai con số gần nhau đến thế thì cần thêm một chữ số.) Phản ứng chạy theo chiều thuận, nhưng chỉ vừa đủ.

*Kiểm tra.* Các nồng độ phải thay vào theo mol/L, vì trạng thái chuẩn là 1 mol/L. Nếu thay vào theo mmol/L, bạn sẽ được $Q = 0{,}086$ và giá trị $+17{,}6$ kJ/mol. Khi ấy tế bào sẽ xây phân tử đường chứ không cắt nó.
:::

Mẹo nằm ở đâu? Một giá trị chuẩn thuộc về 1 mol/L của *mỗi* chất. Như thế là si rô. Trong tế bào, cả ba chất loãng hơn nhiều nghìn lần. Mà loãng thì tốt cho một phản ứng làm ra hai từ một (@fig:gly-dilution). Hai nửa phải *gặp nhau* thì mới nối lại được. Trong dung dịch loãng, chúng ít khi gặp nhau. Còn tách ra thì không cần gặp ai.

::: figure fig:gly-dilution {fig=b2-05-dilution-helps-the-cut width=0.97 interactive=dilution-helps-the-cut}
Phần fructose 1,6-bisphosphate đã bị cắt lúc cân bằng, theo lượng có lúc đầu (tính ra từ $K'$ ở 37 °C, trong nước không có gì khác). Ở 1 mol/L, một trên một trăm phân tử bị cắt. Ở 1 µmol/L là 99 trên một trăm. Trên màn hình, bạn thay đổi lượng ấy.
:::

Bạn sẽ dẫn ra đường cong này ở @exr:gly-two-from-one. Hãy nhớ câu nằm sau nó: *pha loãng giúp phía có nhiều hạt hơn*. Quy tắc này cũng đúng cho một acid yếu trong nước, và cho một chất khí ở áp suất thấp.

## Hai nửa, một cánh cửa {#sec:gly-one-door}

Enzyme kế tiếp chỉ nhận aldehyde. Còn ketone thì sao? Bước 5 biến nó thành aldehyde (@fig:gly-one-door). Hãy nhìn các mũi tên. Bạn biết chúng rồi: một proton ở cạnh nhóm C=O rời đi, có một enediol trong khoảnh khắc, và một proton trở lại cách đó một chỗ. Đó là bước 2 thêm một lần nữa, trên một phân tử ngắn hơn.

::: figure fig:gly-one-door {fig=b2-05-two-trioses-one-door width=1}
Bước 5. Ketone từ nửa trên trở thành đúng aldehyde của nửa dưới. Các con số là các con số của glucose. Trong sản phẩm, carbon số 3 và carbon số 4 có cùng một chỗ, ở trên cùng.
:::

Enzyme này là *triosephosphate isomerase*, và nó thuộc loại nhanh nhất người ta từng biết. Nó làm việc gần như nhanh bằng tốc độ cơ chất bơi đến được với nó [@wikipediatim2026].

Lúc cân bằng, ketone nhiều hơn aldehyde rất nhiều. Với +7,56 kJ/mol, hằng số là 0,053, nên có 19 ketone cho một aldehyde. Vậy con đường sống nhờ aldehyde bằng cách nào? Nó không chờ đến cân bằng. Bước 6 lấy aldehyde đi, và bước 5 làm ra aldehyde mới. Trong hồng cầu chỉ có 7 ketone cho một aldehyde, và $\Delta G$ là $7{,}56 + 2{,}579 \ln(0{,}019/0{,}14) = +2{,}4$ kJ/mol.

Hãy dừng lại ở đây. Dấu cộng ư? Thế thì bước này phải chạy ngược! Hãy nhớ lấy chuyện này. Đây không phải là trường hợp duy nhất, và ở @sec:the-stairs chúng ta sẽ hỏi sai ở đâu.

::: figure fig:gly-check-the-cut {fig=b2-05-check-the-cut width=0.95}
Cho phần tự kiểm tra bên dưới. Một phân tử đường tưởng tượng có bảy nguyên tử carbon và nhóm C=O ở carbon số 2.
:::

::: check chk:cut
1. Phân tử đường ở @fig:gly-check-the-cut mở ra ở đâu? Các mảnh dài bao nhiêu? Mảnh nào là aldehyde?
2. Vì sao liên kết giữa carbon số 4 và carbon số 5 của fructose 1,6-bisphosphate không mở được theo cách ấy?
3. Ai đó pha loãng hỗn hợp của nhát cắt ra mười lần. Nó thay đổi theo chiều nào?
4. Một dấu nằm ở carbon số 1 của glucose. Sau bước 5, bạn tìm thấy nó ở nguyên tử carbon nào của glyceraldehyde 3-phosphate?
:::
