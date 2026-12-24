---
title: Mười độ
source: content/P4-chemical-kinetics/05-why-warm-is-fast/02-ten-degrees.md
source_hash: d5b00128
translator: agent:vi-2026-12
reviewed_by: ""
---

"Ấm hơn mười độ, nhanh gấp đôi." Bạn nghe thấy quy tắc này trong nhà bếp, trong phòng thí nghiệm và trong những cuộc nói chuyện về pin. Nó ngắn, nó không có đơn vị, và nó không nêu tên chất nào. Điều đó phải làm bạn thận trọng. Một quy tắc về *mọi* phản ứng sẽ nói rằng tất cả đều có cùng một rào năng lượng.

## Số hai ấy từ đâu ra {#sec:war-where-two}

Viết định luật cho hai nhiệt độ rồi chia. Thừa số $A$ mất đi:
$$ \frac{k(T_2)}{k(T_1)} = \exp\!\left[\frac{E_\mathrm{a}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]. $$ {#eq:war-factor}

Với một bước mười độ, chúng tôi gọi con số này là *thừa số mười độ* của phản ứng. Nó phụ thuộc vào hai thứ, độ dốc và chỗ bạn đang đứng. Với độ dốc nào thì nó bằng 2?

::: derivation der:war-barrier-of-two (Rào năng lượng làm tốc độ tăng gấp đôi) {lean="none: logarit của một thương, giải theo một ẩn"}
Cho vế trái của @eq:war-factor bằng 2 rồi lấy logarit:
$$ E_\mathrm{a} = \frac{R\ln 2}{\frac{1}{T_1} - \frac{1}{T_2}} = R \ln 2\;\frac{T_1T_2}{T_2 - T_1}. $$ {#eq:war-barrier-of-two}
Từ 25 đến 35 °C, dấu ngoặc là $1{,}0884 \times 10^{-4}\ \mathrm{K}^{-1}$, và $8{,}314 \times 0{,}6931/(1{,}0884 \times 10^{-4})$ là 52,9 kJ/mol. Từ 200 đến 210 °C nó là $4{,}374 \times 10^{-5}\ \mathrm{K}^{-1}$, và cũng phép tính ấy cho 131,7 kJ/mol.
:::

Vậy quy tắc này thuộc về *một* rào năng lượng và *một* chỗ. Ở gần nhiệt độ phòng nó cần 53 kJ/mol. Trong lò nướng nó cần 132.

::: figure fig:war-ten-degree-map {fig=p4-05-ten-degree-map width=0.85}
Thừa số cho mười độ theo năng lượng hoạt hoá, ở ba chỗ trên thang nhiệt độ. Đường đứt nét là quy tắc cũ. Mỗi đường cong cắt nó ở đúng một rào năng lượng.
:::

Vì sao quy tắc này sống lâu thế? Đó là một quy tắc về con người. Hãy nghĩ đến những phản ứng mà bạn ngồi xem được trong bếp. Phản ứng có rào 20 kJ/mol xong trước khi bạn kịp nhìn. Phản ứng có rào 150 thì cả năm chưa bắt đầu. Những phản ứng mất vài phút hay vài ngày ở nhiệt độ phòng thường có rào ở đâu đó gần khoảng giữa, và với rào từ 40 đến 80 kJ/mol thì thừa số nằm giữa 1,7 và 2,8. Vậy "hai" là một phỏng đoán khá ổn cho những thứ mà bạn đã đủ kiên nhẫn để ngồi xem.

::: figure fig:war-where-two {fig=p4-05-where-two-comes-from width=1}
Thời gian để một nửa lượng chất mất đi ở 25 °C theo rào năng lượng, cho các phản ứng bậc một với $A = 10^{13}\ \mathrm{s}^{-1}$. Đây là một mô hình với một thừa số cho tất cả. Dải là những gì con người ngồi xem, từ một giây đến một tháng.
:::

Nhưng hãy xem hình ấy cần đến điều gì. Với $A = 10^{13}$ mỗi giây, rào năng lượng của những thứ mất từ một giây đến một tháng nằm giữa 75 và 112 kJ/mol, và với chúng thì thừa số là 2,7 đến 4,3, chứ không phải 2. Phản ứng của ester với kiềm trong bài báo năm 1889 có 47 kJ/mol, vậy mà người ta vẫn theo dõi được nó bằng đồng hồ. Vậy $A$ của nó phải nhỏ hơn $10^{13}$ rất nhiều. Một người kiên nhẫn chọn ra một *tốc độ*, và trong một tốc độ có hai con số.

::: example ex:war-ten-degrees (Mười độ với năm rào năng lượng)
Thừa số cho thêm mười độ lớn bao nhiêu, ở gần điểm băng tan, trong phòng và trong lò nướng?

Với @eq:war-factor:

| $E_\mathrm{a}$, kJ/mol | 0 đến 10 °C | 25 đến 35 °C | 200 đến 210 °C |
| --- | --- | --- | --- |
| 30 | 1,59 | 1,48 | 1,17 |
| 53 | 2,28 | 2,00 | 1,32 |
| 80 | 3,47 | 2,85 | 1,52 |
| 103 | 4,96 | 3,85 | 1,72 |
| 170 | 14,1 | 9,3 | 2,45 |

Hãy đọc một dòng từ trái sang phải. Rào năng lượng vẫn thế, vậy mà thừa số nhỏ dần. Mười độ là một bước lớn hơn của $1/T$ khi $T$ nhỏ. Hãy đọc một cột từ trên xuống dưới, và bạn thấy vì sao không thể có một quy tắc cho tất cả.
:::

::: figure fig:war-ten-degree-dial {fig=p4-05-ten-degree-dial width=1 interactive=ten-degree-dial}
Kéo rào năng lượng và nhiệt độ. Đường cong là định luật, và bước mười độ di chuyển dọc theo nó. Hãy tìm mọi cặp cho thừa số bằng hai.
:::

## Sữa, cơn sốt, lò nướng {#sec:war-milk}

Bây giờ hãy dùng nó. Mỗi trường hợp dưới đây là một ước đoán, với một rào năng lượng mà phải có ai đó cung cấp, nên chúng tôi cho mỗi rào một khoảng.

*Sữa.* Tủ lạnh ở 5 °C và nhà bếp ở 25. Với 50 kJ/mol, thừa số là 4,3, với 80 thì là 10, và với 100 thì là 18. Vậy "mười độ thì gấp đôi" sẽ cho 4, còn một rào thường gặp là 80 thì cho mười. Đây là câu trả lời đầu tiên cho câu hỏi ở trang đầu của chương: bốn thuộc về rào 50 kJ/mol, và mười thuộc về rào 80. Thừa số bằng hai sẽ cần 24 kJ/mol, và ít phản ứng có rào nhỏ như thế. Thứ bạn cần là độ dốc. (Sữa có mùi thơm vẫn có thể làm người ta bị bệnh. Mũi không đếm được vi khuẩn, nên hạn dùng và tủ lạnh quyết định, chứ không phải một công thức.)

*Cơn sốt.* Một cơ thể đi từ 37 lên 40 °C. Với 50 kJ/mol, các phản ứng của nó sẽ nhanh gấp 1,2 lần, và với 80 kJ/mol thì gấp 1,35 lần. Như thế còn xa mới gấp đôi. Nó cũng không nhỏ, đối với một cơ thể mà ở đó hàng nghìn phản ứng ăn khớp với nhau.

*Lò nướng.* Từ 200 lên 210 °C, rào 100 kJ/mol cho 1,7. Một lớp vỏ bánh cần 30 phút ở 200 °C sẽ cần 18 phút ở 210. Mười độ ở đây còn có ý nghĩa là nhờ rào năng lượng lớn.

::: figure fig:war-milk-fever-oven {fig=p4-05-milk-ice-engine width=1}
Ba bước trên thang nhiệt độ. Các cột là thừa số cho rào 50 và rào 100 kJ/mol. Với cùng một rào, đầu ấm của thang là đầu lười.
:::

Bạn có thể hỏi tủ lạnh có đáng đồng tiền không, nếu nó chỉ được lợi từ bốn đến mười tám lần. Hãy lật ngược lại. Một phản ứng đơn lẻ cần một ngày ở bên ngoài thì cần bốn đến mười tám ngày ở bên trong. Đây không phải là quy tắc cho thực phẩm. Thực phẩm giữ được bao lâu trong tủ lạnh thì ghi trên bao bì của nó, và @sec:war-living cho thấy vì sao không một độ dốc nào nói được điều ấy.

::: check chk:ten-degrees
1. Một phản ứng nhanh gấp 3 lần từ 25 đến 35 °C. Rào năng lượng của nó lớn hơn hay nhỏ hơn 53 kJ/mol? Sau đó hãy tính nó.
2. Vẫn phản ứng ấy, vẫn rào năng lượng ấy, đi từ 100 đến 110 °C. Thừa số là 3, lớn hơn, hay nhỏ hơn?
3. Có người đo được thừa số 2 từ 25 đến 35 °C và nói: "Vậy từ 25 đến 75 °C nó là $2^5 = 32$." Con số này quá cao hay quá thấp?
4. Trong @fig:war-check-ten-degrees, một trong ba đường cong có rào 80 kJ/mol. Đường nào?
:::

::: figure fig:war-check-ten-degrees {fig=p4-05-check-ten-degrees width=0.85}
Cho câu hỏi kiểm tra số 4. Ba phản ứng nhanh như nhau ở 25 °C.
:::

Tất cả những điều trên coi độ dốc như đã biết. Nhưng độ dốc lấy từ các điểm, và các điểm có độ phân tán.
