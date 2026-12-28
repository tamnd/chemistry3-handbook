---
title: Khí nâu vào nước
source: content/T4-industrial-chemistry/05-nitric-acid-and-fertilizer/02-brown-gas-into-water.md
source_hash: 2f6eb089
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngay sau lưới, khí nóng và không có màu. Đi thêm vài mét, ở chỗ đã nguội, chính khí ấy có màu nâu. Không ai thêm gì vào. Chuyện gì đã xảy ra ở giữa, và vì sao nó phải đợi?

## Nâu khi lạnh {#sec:ost-brown}

NO có một electron không có bạn cặp (@sec:pho-odd-electron), và nó tự nhận lấy oxygen, không cần chất xúc tác nào:
$$ \ce{2NO + O2 -> 2NO2} $$ {#eq:ost-to-brown}
Nitrogen dioxide, NO₂, chính là chất màu nâu. Oxygen cho nó là phần mà tấm lưới để thừa lại. Nhưng ở phía nóng của ống cũng có oxygen, mà ở đó chẳng có gì hoá nâu. Vậy hãy nhìn hai người bạn cũ, nhiệt và trật tự.

::: example ex:ost-turning-of-no (Câu trả lời đổi chiều ở đâu?) {assume="constant-H-S"}
*Câu hỏi.* Dưới nhiệt độ nào thì NO₂ thắng?

*Nhiệt.* Phản ứng là $\ce{2NO(g) + O2(g) -> 2NO2(g)}$. Với nó, các bảng số cho $\Delta H^\circ = 2 \times 33{,}18 - 2 \times 90{,}25 = -114{,}1$ kJ/mol. Nhiệt toả ra.

*Trật tự.* Ba phân tử khí thành hai, nên entropy giảm: $\Delta S^\circ = -146{,}5$ J/(K mol).

*Nhiệt độ đổi chiều.*
$$ T_1 = \frac{\qty{114100}{}}{\qty{146.5}{}} = 779\ \text{K} = 506\ \text{°C} . $$
Dưới nhiệt độ này thì sản phẩm thắng, trên nó thì các chất ban đầu thắng.

*Nhìn lại.* Lưới làm việc ở 900 °C. Như thế là lệch 400 K về phía sai. Vậy nhà máy không thể làm ra NO₂ ngay lập tức, dù có chất xúc tác tốt nhất thế giới.
:::

::: figure fig:ost-cold {fig=t4-05-no-likes-the-cold width=1}
Bao nhiêu phần của NO có thể là NO₂, theo nhiệt độ, ở 1 bar và ở 8 bar. Tính cho khí ở phía sau lưới, có 9,8 phần trăm NO và 6,2 phần trăm oxygen.
:::

@fig:ost-cold là toàn bộ câu trả lời trong một đường. Ở 900 °C, một phần trăm của NO có thể màu nâu. Ở 506 °C là một phần năm. (Ở đó không phải là một nửa, vì oxygen quá loãng.) Ở 200 °C là 97 phần trăm. Tăng áp suất thì có lợi, vì ba phân tử thành hai.

Vậy phải làm nguội khí. Điều này cũng giải thích cái ống: khí hoá nâu không phải *vì* có thứ gì được thêm vào, mà vì có thứ được lấy đi, và thứ ấy là nhiệt.

## Lạnh, rồi kiên nhẫn {#sec:ost-patience}

Bây giờ là một điều bất ngờ. Gần như mọi phản ứng đều nhanh hơn khi ấm. Phản ứng này thì chậm đi. Từ 25 lên 35 °C, nó mất 6 phần trăm tốc độ, và Tập P2 có một bức hình cho lí do: hai NO ghép đôi trong chốc lát, và khi ấm thì những đôi ấy tan sớm hơn (@sec:fas-two-mechanisms). Vậy cái lạnh có lợi hai lần, cho việc đi được bao xa và cho việc đi nhanh đến đâu.

Nhưng nói là nhanh thì chưa đúng. Muốn làm ra NO₂, ba phân tử phải gặp nhau, hai NO và một O₂. Trong một thứ khí có 10 phần trăm NO và 6 phần trăm oxygen, ở 40 °C và 1 bar, một nửa số NO cần 9 giây, dù oxygen không vơi đi. Chúng tôi tính số này từ hằng số đo được [@atkinson2004, page 1573]. Ở tấm lưới chỉ là một phần nghìn giây. Bước thứ hai chậm hơn bước thứ nhất gần mười nghìn lần!

Và càng về sau càng tệ. Khi chỉ còn một phần mười số NO, hai NO gặp nhau ít đi một trăm lần. Vậy nửa tiếp theo cần lâu gấp mười, 90 giây trở lên.

Nhà máy làm được gì? Nó cho khí chỗ. Những cái tháp phía sau lưới cao bằng một ngôi nhà, và phần lớn những gì ở trong đó là chờ đợi. Hoặc nó nén khí lại. Ở 8 bar, mỗi phân tử tìm được số bạn gấp tám lần, cả hai loại, nên một nửa đã nâu sau 0,14 s, sớm hơn 64 lần. Vì thế các nhà máy hiện đại làm việc dưới áp suất, tuy ở đó lưới mất nhiều platinum hơn (@sec:ost-platinum). *Một nhà máy là tổng của nhiều cuộc mặc cả nhỏ.*

## Mỗi lần hai phần ba {#sec:ost-rounds}

Giờ nước đổ xuống từ phía trên, và khí nâu gặp nó trên đường đi lên:
$$ \ce{3NO2 + H2O -> 2HNO3 + NO} $$ {#eq:ost-to-acid}
Hãy đếm số oxi hoá của nitơ. Ở vế trái là ba lần +4, cộng lại 12. Ở vế phải là hai lần +5 và một lần +2, cộng lại cũng 12. Hai nguyên tử nitơ mỗi nguyên tử leo lên một bậc, và để trả cho việc ấy, nguyên tử thứ ba rơi xuống hai bậc. Nguyên tố tự đánh nhau với mình. Đó là sự tự oxi hoá khử, như bạn đã biết với chlorine (clo) trong nước.

Với nhà máy thì chuyện này thật phiền. Cứ ba nguyên tử nitơ thì chỉ hai thành acid. Nguyên tử thứ ba lại là NO, đúng chỗ chúng ta đứng cách đây một trang. Giờ làm sao?

::: example ex:ost-rounds (Bốn lần đi vòng)
*Câu hỏi.* Chỗ NO quay lại nhận oxygen, thành NO₂ rồi lại gặp nước. Sau bốn vòng, bao nhiêu phần của nitơ đã là acid?

*Một vòng.* Hai phần ba thành acid, và còn lại một phần ba.

*Hai vòng.* Của một phần ba ấy còn lại một phần ba: $\tfrac13 \times \tfrac13 = \tfrac19$, tức 11 phần trăm.

*Bốn vòng.* Còn lại $\left(\tfrac13\right)^4 = \tfrac1{81} = 1{,}2$ phần trăm, vậy 98,8 phần trăm là acid.

*Bằng chữ.* Sau $n$ vòng thì còn lại phần $3^{-n}$.

*Nhìn lại.* Vòng đầu đem về 67 trong 100 nguyên tử, vòng thứ hai 22, vòng thứ ba 7 và vòng thứ tư 2,5. Vòng nào cũng tốn cái tháp như nhau và phải đợi lâu như nhau, hoặc lâu hơn. Những nguyên tử cuối cùng là những nguyên tử đắt. Bạn đã thấy điều này ở Chương 4, khi một cái vòng rẻ hơn một cái tháp dài hơn (@sec:hab-around).
:::

::: figure fig:ost-round-steps {fig=t4-05-rounds-in-water width=1 interactive=ost-rounds-in-water}
Sau mỗi vòng, phần nào là acid và phần nào còn là khí. Trong bản chuyển động, bạn đặt số vòng.
:::

Trong một cái tháp thật, chẳng ai đếm vòng. Khí leo từ tầng này lên tầng khác, và ở tầng nào cũng có nước bên dưới và chỗ trống cho khí bên trên. NO thành NO₂ trong chỗ trống, NO₂ thành acid trong nước, và chỗ NO sinh ra lại đi lên tầng trên. Nếu bạn cộng ba bước lại và gạch bỏ những gì quay về thì cả nhà máy chỉ còn một dòng ngắn:
$$ \ce{NH3 + 2O2 -> HNO3 + H2O} $$ {#eq:ost-whole}

::: figure fig:ost-line {fig=t4-05-acid-line width=1}
Cả nhà máy và sổ sách của nó. Màu tím là thứ đi vòng, màu đất son là thứ ra đi mãi mãi.
:::

Ở chân tháp, acid có màu vàng, vì có khí nâu tan trong đó. Người ta thổi không khí qua, không khí lấy khí nâu ra và đem trở lại tháp. Đó là bước "làm sạch bằng không khí" trong @fig:ost-line, và acid ra đi không còn màu.

Chiếc hộp trong @fig:ost-line là cho một tấn acid tinh khiết. 0,27 t ammonia đi vào, và trong một tấn đi ra có 222 kg là nitơ. Toàn bộ phần còn lại là oxygen từ không khí, cùng một ít hydrogen. Hãy cộng cả hai bên: 1,29 t đi vào, và 1,29 t đi ra.

Năm 1987, thế giới làm ra 26 triệu tấn nitric acid, và 75 đến 80 phần trăm trong đó đi vào phân bón [@wikipedianitricacid2026]. Cách đơn giản nhất là dùng ammonia thêm một lần nữa:
$$ \ce{HNO3 + NH3 -> NH4NO3} $$
Một acid và một base cho một muối, và trong muối này hai loại nitơ đứng cạnh nhau, loại ở đỉnh cầu thang và loại ở chân cầu thang. Tên nó là ammonium nitrate (amoni nitrat). Hãy nhớ cái tên ấy. Mục cuối của chương không nói về gì khác.

## Thứ ra đi ở trên đỉnh {#sec:ost-tail}

Trên tầng cuối cùng, một thứ khí đi ra ống khói. Nó gần như toàn là nitơ của không khí. Trong đó còn sót một ít NO và NO₂, và nếu sót quá nhiều thì cả thị trấn thấy một dải khói vàng. Thêm một chất xúc tác nữa thì bỏ được đến 95 phần trăm chỗ ấy, và thứ nó cần cho việc này, lại một lần nữa, là ammonia [@alhasan2024].

Một vị khách khác khó thấy hơn. Tấm lưới đã để một ít ammonia đi theo lối thứ hai của @fig:ost-three-ways, đến dinitrogen monoxide (đinitơ monoxit, còn gọi là khí cười), N₂O. Nó không có màu và không có mùi. Nước không giữ nó, và không tầng nào của tháp chặn được nó. Nhiều năm liền chẳng ai hỏi đến nó. Chúng ta sẽ hỏi, ở @sec:ost-warm-gas.

::: check chk:brown-gas-into-water
1. Thiết bị làm mát phía sau lưới bị bẩn, và khí vào tháp ở 300 °C thay cho 40. Phần NO₂ có thể có thay đổi ra sao, và tốc độ thay đổi ra sao?
2. Một nhà máy dừng sau ba vòng. Trong 100 nguyên tử nitơ, bao nhiêu còn là khí?
3. Chứng tỏ rằng @eq:ost-to-acid đã cân bằng, cả về nguyên tử lẫn về số oxi hoá.
4. Vì sao thổi *thêm không khí* vào tháp lại có ích, tuy trong khí đã có oxygen?
:::

Giờ có một chất acid trong bồn và một thứ muối chất thành đống. Người nông dân không mua thứ nào trong hai thứ ấy. Ông mua một cái bao có ba con số.
