---
title: Nhanh hơn bao nhiêu?
source: content/E3-food-chemistry/05-browning/04-how-much-faster.md
source_hash: 723fa53e
translator: agent:vi-2026-12
reviewed_by: ""
---

Long nhãn, tức là nhãn sấy khô, một loại trái cây ngọt của châu Á, hoá nâu ngay trong túi. Trong một nghiên cứu năm 2025, năm mươi người cho điểm màu của nó từ 1 đến 9, hết tháng này sang tháng khác. Trong các túi có khí nitrogen, điểm giảm mỗi tuần 0,076 ở 25 °C và 0,15 ở 35 °C [@le2025longan]. Thêm mười độ, và nhãn khô cũ đi nhanh gấp đôi. *Có phải lúc nào cũng gấp đôi không? Và có dùng điều đó cho cái lò được không?*

## Hệ số cho mười độ {#sec:mad-the-factor}

Trước hết hãy xem màu nâu đến thế nào. Nó không tăng theo một đường thẳng ngay từ đầu.

::: figure fig:mad-colour-time {fig=e3-05-colour-against-time width=1}
Độ nâu theo thời gian ở ba nhiệt độ. Đây là một mô hình với năng lượng hoạt hoá 110 kJ/mol và với các thời gian do chúng tôi chọn. Độ nâu được đếm bằng các bậc của một thang xám. Lúc đầu không thấy gì: giai đoạn trắng phải diễn ra trước. Rồi màu đến với nhịp đều.
:::

Quãng chờ lúc đầu là giai đoạn thứ nhất của @fig:mad-three-stages. Bây giờ hãy đi dọc theo đường gạch đứt ở độ nâu 3. Lát ở 160 °C đến đó sau 6 phút, lát ở 150 °C sau 12 phút, và lát ở 140 °C sau 25 phút. Lần nào cũng cùng một màu, và thêm mười độ thì lần nào cũng mất khoảng một nửa thời gian. Vậy ta so sánh *thời gian để đến cùng một độ nâu*. Ta không cần đơn vị cho độ nâu, và ta không cần biết màu nâu làm bằng gì.

Với một bước của một phản ứng, phương trình Arrhenius nói hằng số tốc độ lớn lên ra sao (@law:fas-arrhenius). Hãy viết nó cho hai nhiệt độ cách nhau 10 K, rồi chia.

::: law law:mad-ten-degrees (Hệ số cho mười độ) {evidence=lab:fas-n2o5 lean="none: đây là phương trình Arrhenius cho hai nhiệt độ"}
Khi một phản ứng có năng lượng hoạt hoá $E_\mathrm{a}$ đi từ nhiệt độ $T_1$ lên $T_2 = T_1 + 10\ \mathrm{K}$, hằng số tốc độ của nó lớn lên theo hệ số
$$Q_{10} = \exp\left(\frac{E_\mathrm{a} \cdot 10\ \mathrm{K}}{R\,T_1\,T_2}\right).$$
Cả hai nhiệt độ tính bằng kelvin. $Q_{10}$ là một con số không có đơn vị. Thời gian để đến cùng một điểm ngắn lại cũng theo hệ số ấy.
:::

Bạn tìm thấy đường đến dạng này ở @der:fas-arrhenius-two-point, và @exr:mad-derive-q10 mời bạn tự đi con đường ấy. Hãy nhìn mẫu số của phân số. $T_1 T_2$ lớn lên khi ấm hơn, nên *cùng một năng lượng hoạt hoá cho một hệ số nhỏ hơn ở trong lò so với ở trong tủ.*

::: example ex:mad-factor (Một năng lượng, hai hệ số)
*Câu hỏi.* Một sự hoá nâu có năng lượng hoạt hoá 100 kJ/mol. Hệ số cho 10 °C là bao nhiêu ở trên kệ, từ 20 lên 30 °C, và bao nhiêu ở trong lò, từ 150 lên 160 °C?

*Kế hoạch.* Đổi sang kelvin, đặt cả hai cặp vào định luật, và dùng $R = 8{,}314\ \mathrm{J/(mol\,K)}$.

*Tính.* Ở trên kệ: $T_1 T_2 = 293{,}15 \times 303{,}15 = 88\,868\ \mathrm{K^2}$. Số mũ là $100\,000 \times 10 / (8{,}314 \times 88\,868) = 1{,}353$, và $\mathrm{e}^{1{,}353} = 3{,}9$. Ở trong lò: $T_1 T_2 = 423{,}15 \times 433{,}15 = 183\,287\ \mathrm{K^2}$. Số mũ là 0,656, và $\mathrm{e}^{0{,}656} = 1{,}9$.

*Kiểm tra.* Tích của hai nhiệt độ ở trong lò lớn gấp khoảng hai lần, và số mũ bằng khoảng một nửa. Khớp.

*Điều đó nghĩa là gì.* Quy tắc "mười độ thì nhanh gấp đôi" dùng tốt ở gần 150 °C với một năng lượng như vậy. Ở trên kệ, cũng phản ứng ấy nhảy lên gần bốn lần. Một nhà kho chứa sữa bột được lợi nhiều khi mát đi mười độ.
:::

::: example ex:mad-back (Đi ngược từ hệ số về năng lượng)
*Câu hỏi.* Một thứ bột hoá nâu ở 30 °C nhanh gấp 2,25 lần so với ở 20 °C. Năng lượng hoạt hoá nào ứng với điều đó?

*Kế hoạch.* Lấy logarit của định luật rồi giải ra $E_\mathrm{a}$.

*Tính.*
$$E_\mathrm{a} = \frac{R\,T_1\,T_2\,\ln Q_{10}}{10\ \mathrm{K}} = \frac{\qty{8.314}{} \times 88\,868 \times \qty{0.811}{}}{10}\ \mathrm{J/mol} = 59\,900\ \mathrm{J/mol}.$$
Đó là 60 kJ/mol.

*Kiểm tra.* 100 kJ/mol cho hệ số 3,9. Hệ số ở đây nhỏ hơn, vậy năng lượng phải nhỏ hơn.

*Điều đó nghĩa là gì.* Hai khoảng thời gian trên đồng hồ và một cái nhiệt kế là đủ để có một năng lượng hoạt hoá. Nhưng con số ấy đúng cho thứ bột này và cho khoảng nhiệt độ này. Nó không nói gì về thứ bột ấy ở 150 °C.
:::

::: figure fig:mad-factor {fig=e3-05-factor-for-ten-degrees width=1}
Hệ số cho mười độ theo nhiệt độ, tính từ định luật cho ba năng lượng hoạt hoá. Cả ba đường cong đều đi xuống. Đường gạch đứt là quy tắc áng chừng, hệ số bằng hai.
:::

Các hỗn hợp thật có bao nhiêu? Một bài tổng quan cho 109 kJ/mol với glucose và glycine trong nước ở pH 5,5, 145 kJ/mol với glucose và phenylalanine ở pH 7, và 125 kJ/mol với một thứ bột gồm protein sữa và lactose [@elhosry2025]. Nhãn khô chỉ được khoảng 40 kJ/mol, khi ta kẻ một đường thẳng qua cả bốn nhiệt độ của nó, từ 4 đến 45 °C.

*Số nào là số thật?* Không số nào. Định luật nói về một bước. Sự hoá nâu là tổng của nhiều bước, và mỗi bước có năng lượng riêng. Con số lấy ra từ màu là một giá trị trung bình qua các bước ấy, và nó có thể thay đổi theo nhiệt độ, loại đường, amine, nước và acid. Vậy hãy dùng một con số như thế ở giữa những nhiệt độ mà người ta đã đo, đừng đi ra ngoài xa.

## Mặt ướt vẫn nhạt màu {#sec:mad-wet-stays-pale}

Bây giờ trở lại với ba lát bánh. Cả ba nằm trong cùng một luồng không khí nóng. Chúng có cùng nhiệt độ không?

::: figure fig:mad-wet-100 {fig=e3-05-wet-stays-at-100 width=1}
Nhiệt độ của một mặt khô và một mặt ướt trên một tấm kim loại 180 °C. Đây là một mô hình: 3 g nước trên 100 cm², và các con số tròn cho dòng nhiệt. Mặt ướt lên đến 100 °C rồi ở lại đó cho đến khi hết nước. Chỉ khi ấy nó mới nóng thêm.
:::

Nước sôi bay đi thì mang nhiệt theo, 2257 J cho mỗi gam (ở 100 °C). Chừng nào trên mặt còn nước lỏng, toàn bộ nhiệt đi vào việc này, và nhiệt độ dừng ở 100 °C hoặc thấp hơn. Trong không khí nóng nó còn thấp hơn nữa, vì không khí mang hơi nước đi. Vậy lát ướt hoá nâu chậm nhất, dù lò của nó nóng như lò của các lát kia.

Đây là câu trả lời cho phần dự đoán. *Lát ướt nhạt nhất, lát khô nâu hơn, và lát khô có đường và protein nâu nhất.* Nhiều mùi nhất đến từ lát thứ ba, ngay trên mặt của nó, vì ở đó các bên nằm sát nhau, khô và nóng. Phần ruột mềm của lát bánh cũng vẫn nhạt. Nó ướt, và nó không bao giờ lên quá 100 °C.

Củ khoai tây trong nước sôi cũng là trường hợp ấy, nhưng không có hồi kết. Đặt 110 kJ/mol vào phương trình Arrhenius: ở 100 °C, sự hoá nâu chạy chậm hơn 66 lần so với ở 150 °C. Việc mất 12 phút ở đó thì mất 13 giờ trong nồi. Và nước còn làm nó chậm hơn nữa, như bạn sắp thấy. Vì vậy khoai tây luộc vẫn nhạt màu.

::: figure fig:mad-pan {fig=e3-05-pan-with-sliders width=1 interactive=brown-in-a-pan}
Độ nâu theo thời gian của một bề mặt trong ba cái chảo, theo mô hình của mục này. Đường cong đợi ở số không cho đến khi hết nước. Trên màn hình, bạn chọn được nhiệt độ của chảo, lượng nước trên mặt và pH. Ở đó, mỗi đơn vị pH làm sự hoá nâu nhanh gấp đôi, một con số chọn cho mô hình. Một cái chảo thật có nhiều biến hơn: độ dày, chất béo, đường, không khí ở trên.
:::

Hãy so đường cong thứ nhất với đường thứ hai trong @fig:mad-pan. Cái chảo 180 °C nóng hơn 30 °C. Thế mà khi trên mặt có nhiều nước, nó không bắt đầu sớm hơn chút nào, và lát bánh vẫn nhạt trong bốn phút đầu. Rồi so đường thứ hai với đường thứ ba. Chảo thì như nhau, và lát có ít nước hơn đi trước khoảng 1,6 phút. Đây là lí do của một thói quen ở nhiều đầu bếp: họ thấm khô mặt miếng thức ăn trước khi cho vào chảo nóng.

## Một ngọn đồi ở giữa {#sec:mad-water-hill}

Có phải cứ khô hơn là nhanh hơn không? Với một tấm kim loại nóng thì đúng, vì bề mặt nóng lên nhiều hơn. Nhưng hãy giữ nguyên *nhiệt độ* và chỉ thay đổi lượng nước. Khi ấy bạn thấy một ngọn đồi.

::: figure fig:mad-water-hill {fig=e3-05-water-and-browning width=1}
Sự hoá nâu chạy nhanh đến đâu ở các hoạt độ nước khác nhau, tại cùng một nhiệt độ. Chỗ của ngọn đồi, từ 0,5 đến 0,8, lấy từ một bài tổng quan [@elhosry2025]. Chiều cao của đường cong được vẽ cho ý tưởng.
:::

Ở bên trái, khi hoạt độ nước thấp hơn khoảng 0,4, các bên không di chuyển được. Đường và protein nằm cạnh nhau như những hòn đá. Ở bên phải, khi hoạt độ nước cao hơn khoảng 0,9, nước nhiều đến mức chúng ở xa nhau. Và còn lí do đã hứa ở @sec:mad-four-needs: nước là một *sản phẩm* của trạm thứ nhất. Càng nhiều nước, imine càng hay mở ra trở lại.

Sữa bột cho thấy điều này có ích gì. Khi khô, nó đứng ở chân đồi bên trái. Khi không khí ẩm lọt vào, nó leo lên đồi và ngả vàng sớm hơn. Bản đồ ở @fig:jam-map cũng có một đường cong dạng này, và bây giờ bạn có lí do cho cả hai phía của nó.

::: check chk:mad-how-much-faster
::: figure fig:mad-two-pans {fig=e3-05-check-two-pans width=1}
Hai cái chảo, hai lát bánh, hai đường cong từ mô hình. Một lát đã bị ướt.
:::

1. Trong @fig:mad-two-pans, đường cong nào là của cái chảo nóng hơn? Hãy nhìn độ dốc sau lúc bắt đầu. Lát nào bị ướt?
2. Một sự hoá nâu mất 40 phút ở 130 °C và 19 phút ở 140 °C. Hãy tính hệ số cho 10 °C và năng lượng hoạt hoá.
3. Vẫn một thứ bột ấy đứng 12 tháng trong phòng 20 °C thì ngả vàng. Hệ số cho 10 °C của nó là 3. Ở 30 °C thì mất bao lâu, và ở 10 °C thì bao lâu, với cùng hệ số ấy? Vì sao câu trả lời thứ hai là một phỏng đoán?
4. Một người bạn đậy vung lên chảo để chảo nóng hơn. Các lát bánh vẫn nhạt. Cái vung đã giữ cái gì ở trong?
:::
