---
title: Nhiệt không vào được
source: content/P3-chemical-thermodynamics/02-where-did-the-energy-go/05-no-heat-gets-in.md
source_hash: 3e02bb9c
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta trở lại với chiếc xe đạp. Bạn ấn tay bơm xuống, và trong nửa giây, không khí trong bơm chỉ còn chưa đến một nửa thể tích. Trong khoảng thời gian ấy, hầu như không có nhiệt nào kịp rời khỏi nó. Vậy một trong hai cửa đã đóng, và cuốn sổ chỉ có một dòng: $\Delta U = w$ (@fig:acc-three-views). Bạn đã sinh công lên không khí, và bây giờ không khí giữ phần ấy. Nó không có cách nào khác để tỏ ra điều đó ngoài việc nóng lên.

::: figure fig:acc-three-views {fig=p3-02-three-views-push width=1}
Một lần đẩy kể bằng ba thứ tiếng. Bạn thấy một chiếc bơm ấm. Các phân tử đập vào một bức tường đang tiến về phía chúng. Các kí hiệu chỉ có một dòng, vì không có nhiệt nào đi qua.
:::

Một quá trình không có nhiệt đi qua gọi là [quá trình đoạn nhiệt]{.idx}. Có hai cách để có một quá trình như vậy. Hoặc bọc hệ kĩ đến mức không gì lọt qua, hoặc làm nhanh đến mức nhiệt không kịp đi.

## Bức tường đang tiến lại {#sec:acc-wall}

Một cú đẩy đi vào các phân tử bằng cách nào? Hãy theo dõi một phân tử (@fig:acc-wall). Nó bay sang phải với 500 m/s và đập vào một pit-tông đứng yên. Nó bật lại với 500 m/s. Bây giờ cho pit-tông tiến về phía nó với 1 m/s. Đứng trên pit-tông mà nhìn, phân tử đến với 501 m/s và đi với 501 m/s. Nhưng chính pit-tông cũng đang chạy với 1 m/s, nên với bạn, phân tử bay trở lại với 502 m/s. Người chơi quần vợt cũng làm như thế với quả bóng.

::: figure fig:acc-wall {fig=p3-02-wall-that-comes-closer width=0.98}
Một phân tử và một pit-tông. Nếu pit-tông tiến lại gần, phân tử rời đi nhanh hơn lúc đến. Nếu pit-tông lùi ra, phân tử rời đi chậm hơn.
:::

Một lần va chạm chỉ đổi tốc độ 0,4 phần trăm. Nhưng trong chiếc bơm, suốt lúc pit-tông đi xuống, phân tử nào cũng đập vào pit-tông hết lần này đến lần khác. Tất cả những phần thêm nhỏ ấy cộng lại, và khí nóng lên. Nếu pit-tông lùi ra, mỗi lần va chạm lấy đi một ít tốc độ, và khí lạnh đi. Nếu pit-tông đứng yên, hoặc không có pit-tông nào cả, thì không có gì thay đổi. Đó lại chính là chiếc bình rỗng ở @sec:acc-no-push.

Bạn có thấy trong câu chuyện này *thiếu* điều gì không? Các phân tử đến gần nhau hơn, nhưng đó không phải là lí do chúng nhanh lên. Trong khí lí tưởng, chúng không hề để ý đến nhau. Khí không nóng vì nó đặc. Nó nóng vì nó đã bị đẩy.

## Nóng đến đâu? {#sec:acc-how-hot}

Bây giờ ta cần một công thức. Khí là lí tưởng, không có nhiệt đi qua, và ta đi từng bước nhỏ, để áp suất bên ngoài luôn bằng áp suất của khí.

::: derivation der:acc-adiabat (Nhiệt độ và thể tích khi không có nhiệt)
1. Trong một bước nhỏ, cuốn sổ là $\mathrm{d}U = -p\,\mathrm{d}V$, vì $q = 0$. Với khí lí tưởng, $\mathrm{d}U = nC_{V,\mathrm{m}}\,\mathrm{d}T$ trên mọi đường.
2. Thay $p = nRT/V$ vào rồi chia cho $nT$. Khi ấy mỗi vế chỉ còn một biến:
$$ C_{V,\mathrm{m}}\,\frac{\mathrm{d}T}{T} = -R\,\frac{\mathrm{d}V}{V}. $$
3. Cộng tất cả các bước. Ta coi $C_{V,\mathrm{m}}$ là hằng số, điều này đủ tốt cho vài trăm kelvin:
$$ C_{V,\mathrm{m}} \ln\frac{T_2}{T_1} = -R \ln\frac{V_2}{V_1}. $$
4. Viết $\gamma = C_{p,\mathrm{m}}/C_{V,\mathrm{m}}$. Theo @eq:acc-cp-cv, thương $R/C_{V,\mathrm{m}}$ là $\gamma - 1$. Vậy
$$ T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}. $$ {#eq:acc-adiabat-tv}
5. Thay các thể tích bằng $V = nRT/p$, và thay $T$ bằng $pV/(nR)$, ta được hai dạng nữa:
$$ \frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{(\gamma-1)/\gamma} \qquad\text{và}\qquad p_1V_1^{\gamma} = p_2V_2^{\gamma}. $$ {#eq:acc-adiabat-tp}
:::

::: lean der:acc-adiabat
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:acc-adiabat-tv và phương trình thứ hai trong @eq:acc-adiabat-tp, cho khí nở ra và cho khí co lại. Nó coi bốn điều là đã cho. Khí là khí lí tưởng, dọc đường không có nhiệt đi vào, áp suất bên ngoài đi theo khí, và $C_{V,\mathrm{m}}$ không đổi. Điều cuối cùng đủ tốt cho vài trăm kelvin, và không chứng minh nào làm nó tốt hơn được.
:::

Con số $\gamma$ là 1,67 với helium, 1,40 với nitơ và không khí, và 1,29 với carbon dioxide. Bạn tìm ra nó từ các cột trong @fig:acc-cv-cp. Một chất khí có nhiệt dung nhỏ thì không có chỗ nào để cất công ngoài tốc độ của các phân tử. Vì thế nó nóng hơn.

::: example ex:acc-pump (Không khí trong chiếc bơm)
*Hệ.* 1 mol không khí trong một chiếc bơm ở 20 °C và 1 bar. Nó bị nén đến 3 bar. (Một lần bơm thật có ít hơn nhiều, khoảng 0,01 mol. Nhiệt độ không phụ thuộc vào điều đó.)

*Những gì đi qua ranh giới.* Công đi vào. Với nhiệt, ta lấy bằng không, và sẽ xem lại điều này ở dưới.

*Nhiệt độ.* Với $\gamma = 1{,}40$, số mũ trong @eq:acc-adiabat-tp là $0{,}40/1{,}40 = 0{,}286$:
$$ T_2 = \qty{293}{K} \times 3^{\qty{0.286}{}} = \qty{401}{K}, \quad\text{tức là } \qty{128}{°C}. $$

*Công.* $w = \Delta U = \qty{20.8}{J/(mol.K)} \times \qty{108}{K} \times \qty{1}{mol} = \qty{2.25}{kJ}$.

*Nhìn lại.* @fig:acc-pump vẽ đường đi này. Về thể tích thì định luật chất khí có tiếng nói cuối cùng: $V_2/V_1 = (1/3) \times (401/293) = 0{,}456$. Áp suất cao gấp ba, nhưng thể tích không còn một phần ba. Trong một bể ở 20 °C, ta có thể làm việc ấy từ từ với 2,68 kJ. Con số này lớn hơn, vì thể tích giảm sâu hơn, đến một phần ba.
:::

::: figure fig:acc-pump {fig=p3-02-bicycle-pump width=0.98 interactive=bicycle-pump}
Trạng thái của không khí trong bơm, từ 1 đến 3 bar. Đường trên: không có nhiệt đi qua. Đường dưới: một bể ở 20 °C. Đường nóng đến đích ở một thể tích lớn hơn.
:::

Không khí trong chiếc bơm của bạn có ở 128 °C không? Không, và biết vì sao thì rất hay. Con số ấy là mức *cao nhất* có thể. Bơm là một ống kim loại, và không khí chạm vào nó. @fig:acc-fast cho thấy một phép tính nhỏ với nitơ đứng yên trong một ống rộng 3 cm. Sau một phần mười giây, phần nhiệt độ tăng thêm còn bốn phần năm, sau nửa giây còn hơn một nửa một chút, và sau năm giây hầu như không còn gì. Trong chiếc bơm thật, không khí xoáy, nên nó mất nhiệt còn nhanh hơn. Chính phần nhiệt mất đi này là thứ tay bạn cảm thấy ở chân bơm. Nó đến dưới dạng công, và nó đi dưới dạng nhiệt.

::: figure fig:acc-fast {fig=p3-02-fast-is-not-heat-free width=0.97}
Phần nhiệt độ tăng thêm còn lại bao nhiêu, trong khối nitơ đứng yên ở một ống có thành lạnh. Ống rộng 3 cm. Đây là tính toán, không phải phép đo [@nistfluid2026].
:::

Vậy "nhanh" là một sự so sánh. Cú đẩy là nhanh nếu nó tốn ít thời gian hơn nhiệt cần để thoát ra. Với bơm xe đạp, nửa giây chỉ mới nhanh một nửa. Với một xi lanh rộng bằng ngôi nhà, làm mất một giờ vẫn là nhanh.

## Không khí leo núi {#sec:acc-mountain}

Có những xi lanh rộng bằng ngôi nhà thật. Khi gió gặp núi, một khối không khí rộng cả kilômét bị nâng lên. Lên cao thì áp suất thấp hơn, nên khối khí nở ra và đẩy phần không khí khác. Nhiệt không kịp vào từ hai bên. Vậy khối khí lấy từ kho của mình ra để trả công, và nó lạnh đi.

Lạnh đi bao nhiêu? Với một bước áp suất nhỏ, @eq:acc-adiabat-tp cho $\mathrm{d}T/T = (R/C_{p,\mathrm{m}})\,\mathrm{d}p/p$. Lên thêm một độ cao $\mathrm{d}h$, áp suất không khí giảm đi bằng trọng lượng của lớp ấy, tức là $\mathrm{d}p = -(Mp/RT)\,g\,\mathrm{d}h$. Thay cái này vào cái kia, và $p$, $T$ cùng $R$ triệt tiêu:
$$ \frac{\mathrm{d}T}{\mathrm{d}h} = -\frac{Mg}{C_{p,\mathrm{m}}} = -\frac{\qty{0.02896}{kg/mol} \times \qty{9.81}{m/s^2}}{\qty{29.2}{J/(mol.K)}} = \qty{-0.0097}{K/m}. $$ {#eq:acc-lapse}

Ở đây \qty{28.96}{g/mol} là khối lượng mol trung bình của không khí [@noaa1976], và ta lấy nhiệt dung của nitơ. Kết quả là gần 10 °C cho mỗi kilômét (@fig:acc-rising-air). Không ai lấy nhiệt của khối không khí này. Nó lạnh vì nó đã làm việc.

::: figure fig:acc-rising-air {fig=p3-02-rising-air width=0.96}
Không khí khô bị nâng qua một ngọn núi. Trên đường lên, nó nở ra và lạnh đi. Trên đường xuống, nó bị nén và ấm trở lại.
:::

Công thức đúng cho đến khi những giọt nước đầu tiên xuất hiện. Không khí có hơi nước sẽ đến một điểm mà mây hình thành. Khi ấy hơi nước toả ra lượng nhiệt mà @ex:acc-boil-one-mole đã cần, và không khí lạnh đi chậm hơn. Khi xuống sườn bên kia mà không còn phần nước này, nó ấm hơn lúc trước. Sau nhiều dãy núi, người ta biết những cơn gió khô nóng như thế.

::: check chk:no-heat-gets-in
1. @fig:acc-check-hot có bốn sự việc. Trong sự việc nào khí nóng lên, trong sự việc nào khí lạnh đi, và trong sự việc nào không có gì thay đổi?
2. Helium và carbon dioxide bắt đầu ở 293 K và bị nén từ 1 bar đến 3 bar mà không có nhiệt đi qua. Khí nào nóng hơn? Hãy đưa ra một lí do mà không cần tính.
3. Bạn mở van lốp xe, và luồng không khí xì ra cho cảm giác lạnh. Cửa nào đã được dùng?
4. Có người nói: "Quá trình ấy đoạn nhiệt, nên nhiệt độ giữ nguyên." Sai ở đâu?
5. Trong một chiếc bơm, thể tích giảm còn một nửa trong nháy mắt, rồi tay bơm được giữ nguyên một phút. Trong phút ấy, áp suất và nhiệt độ thay đổi thế nào?
:::

::: figure fig:acc-check-hot {fig=p3-02-check-hot-or-cold width=1}
Dùng cho câu 1. Bốn sự việc với một khí lí tưởng.
:::

Bây giờ bạn trả lời được câu hỏi ở trang đầu. Năng lượng làm ấm chân bơm trước đó nằm trong bữa sáng của bạn. Nó đi qua cửa thứ nhất của chiếc bơm dưới dạng công, và ra khỏi cửa thứ hai dưới dạng nhiệt (@fig:acc-chain). Định luật chất khí không làm ra nó. Định luật ấy chỉ cho ta biết sau đó áp suất, thể tích và nhiệt độ phải khớp với nhau thế nào.

::: figure fig:acc-chain {fig=p3-02-from-breakfast-to-hand width=0.97}
Đường đi của năng lượng. Ở cửa thứ nhất nó mang tên công, ở cửa thứ hai nó mang tên nhiệt, còn ở giữa thì nó không mang tên nào trong hai tên ấy.
:::
