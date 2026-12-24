---
title: Một oxide có hai bộ mặt
source: content/I1-main-group-chemistry/07-boron-and-aluminium/04-an-oxide-with-two-faces.md
source_hash: bfb187ab
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong Tập S13 bạn đã xếp bảy oxide thành một hàng (@sec:tre-seven-oxides). Bên trái là các base, bên phải là các acid, và ở giữa có một oxide không chịu chọn bên nào. Đó là aluminium oxide. Bây giờ bạn đã biết đủ để thấy vì sao nó cư xử như thế, và để tính ra điều đó.

## Acid hay base? Cả hai {#sec:bor-both}

::: figure fig:bor-two-faces {fig=i1-07-oxide-with-two-faces width=0.9}
Một chất rắn trắng trong ba cốc, vẽ chứ không chụp. Trong acid nó biến mất, trong base nó biến mất, còn trong nước thường nó nằm dưới đáy. Đây là việc của phòng thí nghiệm, vì cả hai chất lỏng đều ăn da và mắt.
:::

Hãy lấy aluminium hydroxide (nhôm hiđroxit), $\ce{Al(OH)3}$, một chất bột trắng nằm trong quặng. Các nhóm OH của nó có cặp electron riêng ở oxygen. Mỗi nhóm có thể đón một proton và thành nước, rồi nước ra đi cùng ion nhôm. Vậy chất rắn này tan trong acid, như hydroxide của mọi kim loại:
$$ \ce{Al(OH)3(s) + 3H+(aq) <=> Al^3+(aq) + 3H2O(l)} $$

Nhưng nhôm cũng là một kẻ nhận, như boron ở cao hơn một chu kì. Thêm một ion hydroxide mang cặp electron của mình đến, và chất rắn tan trong base:
$$ \ce{Al(OH)3(s) + OH-(aq) <=> Al(OH)4^-(aq)} $$

::: definition def:bor-amphoteric (Oxide hoặc hydroxide lưỡng tính) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một oxide hoặc hydroxide là **lưỡng tính** khi nó phản ứng với acid *và* với base mạnh, trong acid thì tan thành ion dương, trong base thì tan thành ion âm.
:::

Nước cũng làm như thế với proton: nó cho được một proton và nhận được một proton (@sec:pro-one-pair). Từ này nghĩa là "có cả hai tính". Nó không hề nói "mỗi thứ một ít".

## Thung lũng {#sec:bor-valley}

Vậy aluminium hydroxide tan ở bên trái thang pH và tan ở bên phải. Ở đâu đó giữa hai bên, nó phải tan ít nhất. Chỗ ấy ở đâu, và ít đến mức nào?

::: example ex:bor-hydroxide (Hai đường thẳng làm nên một thung lũng)
<!-- chb:allow N007 the values are from Technical Note 270-3, in data/I1/group-13, and the volume names no table -->
*Các năng lượng.* Với gibbsite, tinh thể thường gặp của $\ce{Al(OH)3}$, các bảng cho $\Delta_\mathrm{f}G^\circ = \qty{-1143.7}{kJ/mol}$. Chúng cho −485,3 với $\ce{Al^3+}$, −1297,9 với $\ce{Al(OH)4-}$ và −237,2 với nước lỏng [@wagman1968].

<!-- chb:allow N007 the values are from Technical Note 270-3, in data/I1/group-13, and the volume names no table -->
*Trong acid.* $\Delta G^\circ = -485{,}3 - 3 \times 237{,}2 + 1143{,}7 = \qty{-53.2}{kJ/mol}$. Ở 25 °C, một luỹ thừa của mười trong $K$ tốn 5,708 kJ/mol. Vậy $\log K = 53{,}2/5{,}708 = 9{,}32$, và
$$ [\ce{Al^3+}] = 10^{\qty{9.32}{}}\,[\ce{H+}]^3. $$

<!-- chb:allow N007 the values are from Technical Note 270-3, in data/I1/group-13, and the volume names no table -->
*Trong base.* Ta viết phản ứng thứ hai với nước, $\ce{Al(OH)3 + H2O <=> Al(OH)4^- + H+}$, để cả hai đường có cùng $[\ce{H+}]$. Ở đây $\Delta G^\circ = -1297{,}9 + 1143{,}7 + 237{,}2 = \qty{+83.0}{kJ/mol}$, $\log K = -14{,}54$, và
$$ [\ce{Al(OH)4-}] = 10^{\qty{-14.54}{}}/[\ce{H+}]. $$

*Các con số.* Mỗi bước pH sang phải chia số thứ nhất cho 1000 và nhân số thứ hai với 10.

| pH | $\ce{Al^3+}$ (mol/L) | $\ce{Al(OH)4-}$ (mol/L) | tổng |
| --: | --: | --: | --: |
| 3 | 2,1 | $3 \times 10^{-12}$ | 2,1 |
| 5 | $2{,}1 \times 10^{-6}$ | $3 \times 10^{-10}$ | $2{,}1 \times 10^{-6}$ |
| 6 | $2{,}1 \times 10^{-9}$ | $2{,}9 \times 10^{-9}$ | $5{,}0 \times 10^{-9}$ |
| 7 | $2{,}1 \times 10^{-12}$ | $2{,}9 \times 10^{-8}$ | $2{,}9 \times 10^{-8}$ |
| 9 | $2 \times 10^{-18}$ | $2{,}9 \times 10^{-6}$ | $2{,}9 \times 10^{-6}$ |
| 12 | $2 \times 10^{-27}$ | $2{,}9 \times 10^{-3}$ | $2{,}9 \times 10^{-3}$ |

*Điểm thấp nhất* nằm gần pH 6,1, với $5 \times 10^{-9}$ mol/L.
:::

Hai đường thẳng trong một đồ thị có các luỹ thừa của mười, một đường xuống ba bậc cho mỗi bước pH và một đường lên một bậc: chỉ có thế (@fig:bor-valley). Trong acid, mỗi nguyên tử nhôm cần ba proton, nên bức tường dốc. Trong base, một ion hydroxide là đủ, nên nó thoải hơn.

::: figure fig:bor-valley {fig=i1-07-solubility-valley width=1 interactive=slide-the-ph}
Nhôm tan theo pH, phía trên gibbsite rắn ở 25 °C. Đường nét đứt: chỉ có hai ion, từ các bảng năm 1968. Đường nét liền: năm dạng, từ cơ sở dữ liệu của một chương trình tính nước ngầm. Mỗi nấc đi lên là gấp 100 lần.
:::

Bạn tin được nó đến đâu? Chúng tôi hỏi một nguồn thứ hai, cơ sở dữ liệu của chương trình PHREEQC mà các nhà địa chất dùng để tính nước ngầm [@parkhurst2013]. Nó cho phía acid nhỏ đi mười sáu lần, và phía base gần như giữ nguyên. Lí do là dòng của $\ce{Al^3+}$: chênh 7 kJ/mol giữa hai bảng là chênh 16 lần. Nguồn thứ hai còn biết ba ion và phân tử ở dọc đường, $\ce{AlOH^2+}$, $\ce{Al(OH)2+}$ và $\ce{Al(OH)3}$ tan thành phân tử. Gần pH 6, chúng không ít. Có chúng thì điểm thấp nhất là $1{,}2 \times 10^{-8}$ mol/L ở pH 6,3, vậy ở đáy, hai đường của ta đã hứa hơi ít.

Cả hai nguồn đồng ý ở điều gì? Ở một thung lũng có đáy nằm giữa pH 6 và 6,5, và lên cao gấp trăm nghìn lần hoặc hơn ở cả hai phía. Ở đáy, một mét khối nước hoà tan chừng một miligam khoáng chất này. Trong hình chuyển động, bạn đi bộ qua thung lũng và thấy ở mỗi nơi dạng nào có tiếng nói.

Còn một mối nghi nữa, và đó là mối nghi lớn nhất. Hydroxide vừa lắng xuống thì không phải gibbsite. Nó là một chất keo không trật tự, và cũng theo cơ sở dữ liệu ấy thì nó tan tốt hơn gần 500 lần. Trật tự cần thời gian. Vậy với một cốc nước thật, hãy hỏi trước tiên xem chất rắn bao nhiêu tuổi.

## Còn ai có hai bộ mặt? {#sec:bor-who-else}

::: figure fig:bor-map {fig=i1-07-amphoteric-map width=1}
Các oxide có hai bộ mặt trong bảng các nguyên tố. Đậm: gần như cuốn sách nào cũng kể tên. Nhạt: chỉ có trong các danh sách dài hơn, nơi các cuốn sách không hoàn toàn đồng ý với nhau. Theo [@wikipediaamphoterism2026].
:::

Hãy nhìn xem chúng nằm đâu trong @fig:bor-map: ở hai bên bậc thang giữa kim loại và phi kim. Đó cũng là khoảng giữa mà nhôm đang đứng. Đi sang trái hoặc đi xuống thì oxide thành một base đơn thuần. Đi sang phải hoặc đi lên thì nó thành một acid, như $\ce{B2O3}$. Kẽm đứng riêng một chỗ. Vậy bậc thang là một xu hướng, không phải một định luật.

Điện tích của kim loại cũng có tiếng nói. Một ion nhỏ mang nhiều điện tích kéo mạnh các electron của nhóm OH. Liên kết từ oxygen đến hydrogen yếu đi, hoặc thêm một $\ce{OH-}$ được chào đón. Một ion lớn mang một điện tích kéo yếu, và nhóm OH rời đi nguyên vẹn.

::: misconception mis:bor-metal-oxide-is-base (Oxide của kim loại là base)
<!-- chb:allow W006 the wrong idea in the words of the people who hold it -->
*"Oxide của kim loại là base, oxide của phi kim là acid."* Đây là một quy tắc đầu tiên tốt, và bạn đã học nó như thế. Người ta gặp rắc rối khi dùng nó làm định nghĩa: aluminium oxide tan trong base, vậy nó phải là oxide của phi kim, hoặc chuyện ấy không thể đúng. (Chúng tôi không biết nghiên cứu nào đã đếm xem bao nhiêu người nghĩ vậy.)

@fig:bor-misconception-oxide đặt quy tắc cạnh năm oxide. Quy tắc thì dự báo, độ tan thì quyết định (@sec:bor-valley). Theo @ex:bor-hydroxide, lượng nhôm tan trong nước ở pH 12 gấp một trăm nghìn lần ở pH 7. Không oxide nào "chỉ là base" mà làm như thế.
:::

::: figure fig:bor-misconception-oxide {fig=i1-07-misconception-oxide-is-base width=1}
Quy tắc và điều mà năm oxide làm. Ở hai hàng, quy tắc đầu tiên ấy sai.
:::

## Mưa có acid {#sec:bor-acid-rain}

::: figure fig:bor-acid-rain {fig=i1-07-acid-rain-and-roots width=1}
Nước trong một thứ đất có gibbsite, ở pH 6 và ở pH 4. Các chấm là nhôm tan. Số chấm không theo tỉ lệ: tỉ số thật là chín nghìn trên một.
:::

Rừng và hồ đã nếm bức tường dốc của thung lũng. Đất sét nào cũng có nhôm, và không ai để ý, vì ở gần pH 6 nó nằm yên trong chất rắn. Khói than và khói dầu đưa acid vào mưa. "Mưa acid rửa nhôm ra khỏi đất", cơ quan môi trường của Hoa Kỳ viết như thế, rồi nước mang nó vào các con suối, nơi nó có thể làm hại cá. Ở pH 5, phần lớn trứng cá không nở [@epaacidrain2026].

Hãy tính với năm dạng. Ở pH 6, mỗi lít nước phía trên gibbsite giữ 0,4 microgam nhôm. Ở pH 4 nó giữ 3,9 miligam, gấp chín nghìn lần. Đất thật không phải một cái lọ đựng gibbsite: đất sét và mùn cũng giữ nhôm, và chúng trả lại theo nhịp của riêng mình. Số lần sẽ khác, nhưng chiều thì như thế. Hai bước trên thang pH chỉ có vẻ nhỏ chừng nào bạn còn quên luỹ thừa bậc ba.

::: figure fig:bor-check-faces {fig=i1-07-check-two-faces width=0.95}
Dùng cho phần tự kiểm tra: ba oxide A, B và C, mỗi oxide lắc với một acid và với một base mạnh. Do chúng tôi bịa ra.
:::

::: check chk:an-oxide-with-two-faces
1. Trong @fig:bor-check-faces, oxide nào là base, oxide nào là acid, và oxide nào có hai bộ mặt? Hãy nêu cho mỗi loại một nguyên tố.
2. Hai bức tường của thung lũng có độ dốc khác nhau. Với zinc hydroxide (kẽm hiđroxit), $\ce{Zn(OH)2}$, tan thành $\ce{Zn^2+}$ và thành $\ce{Zn(OH)4^2-}$, hai độ dốc sẽ là bao nhiêu?
3. Người ta cho một muối nhôm vào bể bơi để những bông hydroxide của nó bắt lấy bụi bẩn mịn. Vì sao người trông bể phải canh pH?
4. "Ở pH 7 nước trung tính, nên ở đó nhôm không tan." Lí do sai ở đâu, và kết luận sai ở đâu?
:::

Hoá học của mục này sẽ chỉ là một chuyện lạ trong phòng thí nghiệm nếu nó không có cuộc đời thứ hai. Có người đã dùng bức tường bên phải của thung lũng để làm cho một kim loại thành rẻ.
