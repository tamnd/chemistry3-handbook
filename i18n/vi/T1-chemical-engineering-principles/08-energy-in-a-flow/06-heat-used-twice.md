---
title: Nhiệt dùng hai lần
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/06-heat-used-twice.md
source_hash: 7112396c
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Chương 3, bạn đã cô 1000 kg nước mía xuống còn 230,8 kg si-rô, và 769,2 kg hơi nước bay lên. Đó là cuốn sổ thứ nhất. Bây giờ hãy mở cuốn thứ hai, và tìm chỗ mà tiền bay đi.

## Nồi cô đặc với cả hai cuốn sổ {#sec:enf-evaporator}

::: example ex:enf-evaporator (Cần bao nhiêu hơi nước để làm ra si-rô?)
*Câu hỏi.* Mỗi giờ có 1000 kg nước mía đi vào ở 80 °C. Nó sôi ở 100 °C. Nhiệt đến từ hơi mới ở 120 °C, tức là hơi vừa từ nồi hơi sang. Hơi ấy ngưng thành nước trong *áo hơi*, lớp vỏ bọc quanh nồi. Nồi cần bao nhiêu hơi mới?

*Đã biết.* Nước mía có $c_p = 3{,}8$ kJ/(kg K). Với phần nước bay hơi, ta lấy nhiệt ẩn trong bảng, 2256,5 kJ/kg ở 100 °C. Các con số là số tròn của chúng tôi. (Nước mía thật sôi ở trên 100 °C một chút, vì có đường.)

*Vẽ, đường bao, cơ sở tính toán.* Đường bao đi quanh phần nước mía, không đi quanh áo hơi. Cơ sở là một giờ.

*Sổ thứ nhất.* 769,2 kg hơi nước và 230,8 kg si-rô, như trước.

*Sổ thứ hai.* Đi đường nào cũng được, vậy hãy chọn đường dễ: trước hết đun tất cả nước mía lên 100 °C, rồi làm nước bay hơi.
$$ \qty{1000}{kg} \times \qty{3.8}{kJ/(kg.K)} \times \qty{20}{K} = \qty{76.0}{MJ} $$
$$ \qty{769.2}{kg} \times \qty{2256.5}{kJ/kg} = \qty{1735.7}{MJ} $$
Cộng lại, nồi cần 1811,7 MJ.

*Hơi mới.* Mỗi kilôgam cho nhiệt ẩn của nó ở 120 °C, 2202,1 kJ:
$$ \frac{\qty{1811.7}{MJ}}{\qty{2.2021}{MJ/kg}} = \qty{822.7}{kg} . $$

*Nhìn lại.* 822,7 kg hơi mới đuổi đi 769,2 kg nước. Vậy là 1,07 kg cho mỗi kilôgam.
:::

Hãy nhớ con số này: *một nồi cần hơn một kilôgam hơi nước một chút cho mỗi kilôgam nước*. Phải như thế thôi. Ở phía này của vách, một kilôgam hơi ngưng thành nước, và ở phía kia, một kilôgam nước thành hơi. Hai nhiệt ẩn gần bằng nhau. Phần lẻ trên 1 là để đun nóng nước mía.

::: figure fig:enf-evaporator-with-energy {fig=t1-08-evaporator-with-energy width=1}
Nồi cô đặc của @ex:enf-evaporator. Mỗi dòng có số kilôgam và số megajun của mình, với mốc 0 là nước và nước mía ở 0 °C.
:::

::: figure fig:enf-evaporator-widths {fig=t1-08-evaporator-widths width=1}
Năng lượng của nồi cô đặc vẽ thành các dải. Gần như tất cả những gì đi vào đều ra đi cùng hơi nước ở phía trên. Si-rô là thứ mà người ta làm tất cả việc này vì nó, thế mà nó mang theo chưa đến 3 phần trăm.
:::

Hãy nhìn @fig:enf-evaporator-widths một lúc. 1811,7 MJ đi vào qua vách và 304 MJ vào cùng nước mía. 2058,1 MJ ra cùng hơi nước và 57,6 MJ ra cùng si-rô. Vậy năng lượng có bị dùng hết đâu! Nó vẫn còn đó, gần như đến megajun cuối cùng, trong làn hơi đang bay lên. Hơi ấy ở 100 °C. Trong các nhà máy ngày xưa, nó bay lên trời.

Bạn sẽ làm gì với nó?

## Thêm một nồi nữa {#sec:enf-second-pan}

Bạn muốn dùng nó để đun sôi thứ gì đó. Chẳng hạn thêm nước mía. Nhưng khoan: hơi nước 100 °C có đun sôi được nước mía ở 100 °C không? Cuốn sổ không phản đối gì. Nhưng nhiệt chỉ đi qua vách khi một phía nóng hơn phía kia (@rem:enf-no-direction). Hai bên cùng ở 100 °C thì chẳng có gì xảy ra.

Vậy nồi thứ hai phải sôi ở nhiệt độ *thấp hơn*. Làm thế nào? Câu trả lời nằm trong bảng: nước sôi ở 60 °C khi áp suất là 19,9 kPa, bằng một phần năm áp suất của không khí. Nồi thứ hai đậy kín, và một cái bơm giữ cho áp suất thấp.

::: figure fig:enf-why-the-second-boils-colder {fig=t1-08-why-the-second-boils-colder width=1}
Đường cong của nước sôi, có cả hai nồi trên đó. Giữa chúng là 40 K. Bậc này đẩy nhiệt đi qua vách của nồi thứ hai.
:::

::: example ex:enf-two-pans (Cũng si-rô ấy, với hai nồi)
*Câu hỏi.* Nước mía đi qua một nồi ở 100 °C rồi qua một nồi ở 60 °C. Hơi nước của nồi thứ nhất đun nồi thứ hai. Bây giờ cần bao nhiêu hơi mới?

*Ẩn* là lượng hơi nước của nồi thứ nhất, $m_1$, và của nồi thứ hai, $m_2$, tính bằng kg trong một giờ.

*Sổ thứ nhất,* quanh cả hai nồi:
$$ m_1 + m_2 = \qty{769.2}{} . $$

*Sổ thứ hai,* quanh phần nước mía trong nồi thứ hai. Hơi nước của nồi thứ nhất ngưng ở đó và cho $2256{,}5\,m_1$. Nước mía chảy sang có $1000 - m_1$ kilôgam, và nó nguội từ 100 xuống 60 °C. Việc này cũng cho nhiệt, $3{,}8 \times 40 = 152$ kJ cho mỗi kilôgam. (Với nước mía đặc hơn, ta vẫn giữ 3,8. Thật ra nó nhỏ hơn một chút.) Cả hai cùng làm $m_2$ bay hơi ở 60 °C:
$$ \qty{2256.5}{}\,m_1 + 152\,(1000 - m_1) = \qty{2357.7}{}\,m_2 . $$

*Giải.* Thay $m_2 = 769{,}2 - m_1$ vào:
$$ m_1 = \frac{\qty{2357.7}{} \times \qty{769.2}{} - 152 \times 1000}{\qty{2256.5}{} - 152 + \qty{2357.7}{}} = \qty{372.4}{kg} , \qquad m_2 = \qty{396.8}{kg} . $$

*Hơi mới* phải đun nước mía lên 100 °C và làm $m_1$ bay hơi:
$$ \frac{\qty{76.0}{MJ} + \qty{372.4}{kg} \times \qty{2.2565}{MJ/kg}}{\qty{2.2021}{MJ/kg}} = \qty{416.1}{kg} . $$

*Kiểm tra* bằng sổ thứ hai quanh nồi thứ nhất: cần $76{,}0 + 840{,}3 = 916{,}3$ MJ, và $416{,}1 \times 2{,}2021 = 916{,}3$ MJ đi vào.

*Trả lời.* 416 kg, trong khi trước đó là 823 kg. Vậy là 0,54 kg cho mỗi kilôgam nước.
:::

::: figure fig:enf-one-pan-or-two {fig=t1-08-one-pan-or-two width=1 interactive=enf-one-pan-or-two}
Một nồi và hai nồi cho cùng một lượng si-rô. Dải của hơi mới chỉ còn rộng chừng một nửa. Trong bản chuyển động, bạn thêm nồi thứ ba và thứ tư.
:::

Sao không dùng một trăm nồi? Hãy tính tiếp y như vậy:

| Số nồi | Sôi ở, °C | Hơi mới, kg | Cho một kilôgam nước |
| ---: | --------------------- | ---: | ---: |
| 1 | 100 | 823 | 1,07 |
| 2 | 100; 60 | 416 | 0,54 |
| 3 | 100; 80; 60 | 280 | 0,36 |
| 4 | 100; 85; 70; 55 | 210 | 0,27 |

Nồi thứ hai tiết kiệm 407 kg, nồi thứ ba 136, còn nồi thứ tư chỉ 70. Nồi nào cũng đắt như nồi trước. Và còn một lí do thứ hai. Giữa nồi nóng nhất và nồi nguội nhất chỉ có chừng 40 K, và tất cả các nồi phải chia nhau. Với nhiều nồi, mỗi cái vách chỉ được một bậc nhỏ, và bậc nhỏ thì đẩy được ít nhiệt. Vậy mỗi cái vách phải lớn hơn. Dừng ở nồi thứ mấy là chuyện tiền, và Chương 12 trả lời câu hỏi ấy.

Nồi thứ hai có *tiết kiệm* năng lượng không? Hãy cẩn thận với chữ này. Vẫn có 1035 MJ ra đi cùng làn hơi cuối, và bây giờ hơi ấy ở 60 °C. (Đó là $396{,}8 \times 2608{,}8$ kJ, tính từ 0 °C như trong @fig:enf-evaporator-widths.) Nhiệt đã được dùng hai lần, một lần ở 100 °C và một lần ở 60 °C. Mỗi lần, nó sang đến bên kia thì nguội hơn một chút. Bạn chỉ dùng lại được nhiệt chừng nào vẫn còn đường đi xuống.

## Người nghĩ ra ý ấy {#sec:enf-rillieux}

::: figure fig:enf-rillieux-drawing {fig=t1-08-rillieux-drawing width=1}
Trước và sau, vẽ lại theo ý tưởng. Phía trên là các nồi hở đứng thành hàng trên lửa: nồi nào cũng cho hơi nước bay lên trời. Phía dưới là các nồi kín: nồi nào cũng gửi hơi nước của mình sang nồi tiếp theo.
:::

Ở Chương 1 bạn đã gặp Norbert Rillieux. Năm 1843 và năm 1846, ông nhận các bằng sáng chế cho những cái nồi nối tiếp nhau [@inventrillieux2026; @parishesrillieux2026]. Bây giờ bạn thấy được ý ấy hay đến đâu. Các nồi hở trên lửa cần nhiệt mới cho từng kilôgam nước. Ba nồi kín chỉ cần chừng một phần ba, và bảng của chúng ta cho biết vì sao.

Mà các con số chỉ là một nửa câu chuyện. Nước mía đang sôi không còn phải múc bằng tay từ nồi này sang nồi kia nữa. Những người làm việc ấy là người bị bắt làm nô lệ, và họ bị bỏng. Chương 1 đã kể cái máy thay đổi điều gì cho họ, và điều gì thì không.

Ngày nay nước quả, sữa, nước biển và nước kiềm của nhà máy giấy đều chảy qua những cái nồi nối tiếp nhau. Ít có ý tưởng nào tiết kiệm được nhiều nhiên liệu hơn thế.

## Đi đường nào cũng được {#sec:enf-route}

Trong mục này, ta đã hai lần chọn một "đường dễ": trước hết đun nóng tất cả, rồi mới làm sôi. Trong nồi thật, cả hai xảy ra cùng lúc. Vì sao ta được phép làm thế?

::: figure fig:enf-route-does-not-matter {fig=t1-08-route-does-not-matter width=1}
Từ nước 20 °C đến hơi nước 100 °C. Một đường đun nóng trước rồi làm sôi ở 100 °C. Đường kia làm sôi ở 20 °C dưới áp suất thấp, rồi làm nóng và nén làn hơi loãng ấy lại. Cả hai tổng đều là 2592 kJ.
:::

Hãy nhìn hai con đường trong @fig:enf-route-does-not-matter, cho một kilôgam. Đường thứ nhất đun nước lên 100 °C rồi làm sôi ở đó: $335{,}2 + 2256{,}5 = 2591{,}7$ kJ. Đường thứ hai làm nước bay hơi ở 20 °C, tốn 2453,5 kJ. Sau đó hơi nước đi từ hàng 20 °C đến hàng 100 °C của bảng, tốn $2675{,}6 - 2537{,}5 = 138{,}1$ kJ. Cộng lại là 2591,6 kJ. Chữ số cuối lệch nhau chỉ vì bảng đã làm tròn.

Đây không phải là tình cờ. Enthalpy thuộc về *trạng thái*. Nó không nhớ nước đã đến đó bằng đường nào. Vậy bạn được phép đi từ đầu đến cuối theo bất cứ con đường nào dễ tính. Bạn đã biết điều này từ Tập P2, nơi một tổng các phản ứng cũng làm như vậy (@sec:hea-hess-law). Ở Chương 9, cả hai gặp nhau.

::: figure fig:enf-check-second-pan {fig=t1-08-check-second-pan width=1}
Câu hỏi tự kiểm tra. Có người dựng hai nồi thành hàng, và cả hai đều hở ở phía trên. Hơi nước của nồi thứ nhất đi qua áo hơi của nồi thứ hai. Trong nồi thứ hai xảy ra chuyện gì?
:::

::: check chk:enf-twice
1. Hãy trả lời câu hỏi của @fig:enf-check-second-pan.
2. Nước mía đi vào ở 100 °C chứ không phải ở 80 °C. Khi ấy một nồi cần bao nhiêu hơi mới? Tính cho một kilôgam nước thì là bao nhiêu?
3. Trong nồi thứ nhất, 372 kg nước bay hơi, còn trong nồi thứ hai là 397 kg, dù hơi đi vào đó ít hơn. Phần còn lại từ đâu ra?
4. Một bạn nói: "Nồi thứ hai tự làm ra năng lượng từ chỗ không có gì, vì bây giờ chỉ cần một nửa hơi nước." Hãy trả lời bằng các dải của @fig:enf-one-pan-or-two.
:::
