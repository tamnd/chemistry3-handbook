---
title: Cái gì mang nhiệt đi
source: content/M3-materials-chemistry/10-heat/02-who-carries-the-heat.md
source_hash: 77cb414a
translator: agent:vi-2026-12
reviewed_by: ""
---
Nhiệt đi qua một tấm vì một bên ấm hơn. T2 có định luật cho chuyện này (@law:cdc-fourier). Nó cho biết bao nhiêu nhiệt đi qua, khi bạn biết một con số của chất rắn là độ dẫn nhiệt. T2 viết con số ấy là $\lambda$. Trong tập này $\lambda$ là bước sóng của ánh sáng, nên độ dẫn nhiệt có thêm một chỉ số và được viết là $\lambda_\mathrm{th}$.

Định luật không nói *vì sao* con số này là 401 với đồng và 0,2 với thuỷ tinh hữu cơ. Cái gì mang nhiệt đi?

## Hai thứ mang nhiệt {#sec:xpn-two-carriers}

*Electron.* Trong kim loại, một số electron không thuộc về riêng nguyên tử nào. Chúng chạy khắp tinh thể. Một electron đến từ phía ấm có nhiều năng lượng hơn một chút, và nó mang phần năng lượng ấy theo.

*Dao động.* Các nguyên tử gắn với nhau bằng liên kết. Khi một nguyên tử rung, hàng xóm của nó cũng bắt đầu rung, và một sóng chạy qua tinh thể. Cách này có trong mọi chất rắn, dù có electron tự do hay không.

::: figure fig:xpn-carriers {fig=m3-10-two-carriers width=1}
Bên trái, các electron mang năng lượng đi qua một kim loại. Bên phải, một sóng gồm các nguyên tử đang rung mang năng lượng đi qua một tinh thể không có electron tự do nào.
:::

Với cả hai, có ba điều đáng kể như nhau. Mỗi lần mang được bao nhiêu năng lượng? Đi nhanh đến đâu? Và đi được bao xa thì bị một thứ gì đó hất ra khỏi đường?

Hãy lấy điều bạn dự đoán ra. Kim cương tinh khiết dẫn nhiệt với 2320 W/(m K) ở 25 °C. Đồng có 401 [@ho1972]. Vậy kim cương *tốt hơn* gần sáu lần, mà không cần lấy một electron tự do. Nguyên tử của nó nhẹ, và liên kết của nó cứng. Sóng chạy nhanh. Trong một tinh thể sạch và đều đặn, sóng còn chạy xa.

Nếu bạn đã viết "hầu như không dẫn" thì bạn đã nghĩ đến dòng điện. Rất nhiều người cũng nghĩ thế, và @mis:xpn-only-current sẽ trở lại chuyện này.

## Trong kim loại, hai độ dẫn đi cùng nhau {#sec:xpn-wiedemann-franz}

Trong kim loại, các electron mang dòng điện, và chúng cũng mang phần lớn nhiệt. Vậy hai độ dẫn phải đi cùng nhau. Đúng là như thế, và đằng sau đó có một con số.

::: law law:xpn-wiedemann-franz (Wiedemann và Franz) {lean="none: một định luật về kim loại; hằng số của nó đến từ lí thuyết electron tự do, ở đây chúng tôi không dẫn ra"}
Trong kim loại, độ dẫn nhiệt và độ dẫn điện $\kappa$ gắn với nhau qua nhiệt độ:
$$ \lambda_\mathrm{th} = L_0\,\kappa\,T , \qquad L_0 = \frac{\pi^2}{3}\left(\frac{k_\mathrm{B}}{e}\right)^2 = \qty{2.44e-8}{W.ohm/K^2} . $$ {#eq:xpn-wiedemann-franz}
:::

::: example ex:xpn-electrons (Nhiệt từ một phép đo dòng điện)
*Câu hỏi.* Đồng có $\kappa = \qty{5.84e7}{S/m}$ ở 25 °C [@wikipediaresistivity2026]. Độ dẫn nhiệt của nó là bao nhiêu?

*Tính.* $2{,}44 \times 10^{-8} \times 5{,}84 \times 10^{7} \times 298 = \qty{425}{W/(m.K)}$.

*So sánh.* Giá trị đo được là 401. Định luật cho số cao quá 6 phần trăm.

*Nhìn lại.* Để có con số này, không ai phải đo nhiệt cả. Một cái máy đo điện trở và một cái nhiệt kế là đủ.
:::

| Kim loại | $\lambda_\mathrm{th}$ theo định luật | đo được |
| --- | ---: | ---: |
| bạc | 451 | 429 |
| đồng | 425 | 401 |
| nhôm | 269 | 237 |
| sắt | 74 | 80 |
| chì | 35 | 35 |

Các giá trị tính bằng W/(m K) ở 25 °C, được tính từ điện trở suất trong [@wikipediaresistivity2026] và đo được trong [@ho1972]. Các kim loại chênh nhau đến mười hai lần, và định luật vẫn theo kịp. Với sắt, giá trị đo được lớn hơn mức mà định luật cho phép với electron, và ở đó các dao động góp thêm.

## Cái gì chặn một sóng {#sec:xpn-what-stops}

Trong một chất rắn không có electron tự do, mọi thứ tuỳ vào việc một sóng chạy được bao xa. Có nhiều thứ chặn nó.

::: figure fig:xpn-what-stops {fig=m3-10-what-stops-a-vibration width=1}
Một sóng trong một tinh thể hoàn hảo, và ba thứ hất nó ra khỏi đường. Thuỷ tinh thì không có trật tự nào, và mỗi bước là một khuyết tật.
:::

- *Nguyên tử lạ.* Một nguyên tử nặng hơn hay nhẹ hơn các hàng xóm thì không dao động cùng nhịp với chúng. Sóng bị tán xạ.
- *Biên giới hạt* (@def:spo-boundary). Ở đó hình mẫu dừng lại rồi đi tiếp theo hướng khác.
- *Các sóng khác.* Khi nóng thì có nhiều sóng, và chúng quấy rầy nhau. Vì thế alumina giảm từ 33 W/(m K) ở 20 °C xuống 7,2 ở 1000 °C [@munro1997].
- *Không có hình mẫu.* Trong thuỷ tinh, sóng hầu như không đi xa hơn từ nguyên tử này đến nguyên tử kế tiếp. Vì thế thuỷ tinh chỉ có khoảng 1 W/(m K).

Trong kim loại, khuyết tật cũng cản cả electron. Vì thế một hợp kim dẫn kém hơn kim loại làm ra nó. Sắt có 80 W/(m K), còn thép không gỉ có 14,3 ở 27 °C [@hust1984]. Với 18 phần trăm chromium và 8 phần trăm nickel theo khối lượng, hơn một phần tư số nguyên tử của nó không phải là sắt.

::: figure fig:xpn-ladder {fig=m3-10-ladder-of-conductors width=1}
Mười hai chất rắn trên một thang luỹ thừa của mười. Kim loại, gốm và polymer không nằm thành ba nhóm tách rời.
:::

| Chất rắn | Dạng | $\lambda_\mathrm{th}$ (W/(m K)) | $\alpha_\mathrm{L}$ (10⁻⁶/K) |
| --- | --- | ---: | ---: |
| kim cương | tinh thể tinh khiết, loại IIa | 2320 | 1,0 |
| bạc | tinh khiết | 429 | 19,2 |
| đồng | tinh khiết | 401 | 16,7 |
| aluminium nitride | gốm đặc và tinh khiết | 272 | |
| nhôm | tinh khiết | 237 | 23,0 |
| silicon | tinh thể tinh khiết | 149 | 2,3 |
| thép carbon | 0,8 đến 1 % carbon | 46 (ở 100 °C) | 13,2 |
| alumina | gốm đặc | 33 | 4,6 |
| thép không gỉ | có chromium và nickel | 14,3 (16,3 ở 100 °C) | 15,9 |
| thuỷ tinh silica | thuỷ tinh | 1,38 | 0,52 |
| thuỷ tinh borosilicate | loại 3.3 | 1,2 (ở 90 °C) | 3,3 |
| thuỷ tinh soda-vôi | cốc uống nước | 0,7 đến 1,3 | 9,0 |
| thuỷ tinh hữu cơ | PMMA | 0,17 đến 0,20 | 75 |
| gỗ | gỗ gụ, ngang thớ | 0,16 | |

Đây là Bảng G. Cột cuối của nó thuộc về mục sau. Nếu không ghi gì khác, các giá trị là cho nhiệt độ vào khoảng 20 đến 27 °C. Chúng lấy từ [@ho1972] cho các nguyên tố, [@munro1997] cho alumina, [@duarte2021] cho aluminium nitride, [@shelton1934] và [@hust1984] cho hai loại thép, [@corning2015] và [@schott2026] cho hai loại thuỷ tinh, và [@wikipediathermalconductivities2026] cho ba dòng cuối. Độ nở lấy từ [@corruccini1961], và cho thuỷ tinh thì từ [@corning2015], [@schott2026] và [@wikipediasodalimeglass2026].

Vài lời về dòng đầu tiên. Không phải viên kim cương nào cũng như nhau. Một viên thường gặp, có nitrogen bên trong, có 900 W/(m K) [@ho1972]. Một lượng nhỏ nguyên tử lạ làm mất hơn một nửa độ dẫn.

## Nhiệt đi được bao xa trong một cái tay cầm? {#sec:xpn-handle}

Bây giờ đến cái tay cầm. Nhiệt đi vào ở chỗ gắn với chảo rồi chạy dọc theo thanh. Trên đường đi, nó thoát qua mặt bên ra không khí. Vì thế càng xa chảo thêm một xentimét thì thanh càng nguội. Nguội nhanh đến đâu?

Hai điều kéo về hai phía. Thanh dẫn nhiệt đi tiếp, và điều này theo $\lambda_\mathrm{th}$ cùng tiết diện $A$. Không khí lấy nhiệt đi, và điều này theo chu vi $u$ của tiết diện cùng một con số $h$. Con số $h$ cho biết không khí lấy đi bao nhiêu oát từ mỗi mét vuông cho mỗi kelvin. Lập cân bằng cho một lát mỏng thì từ bốn con số được một chiều dài. Bạn sẽ lập cân bằng này trong @exr:xpn-derive-decay.

$$ \ell = \sqrt{\frac{\lambda_\mathrm{th}A}{hu}} $$ {#eq:xpn-decay}

Trong một thanh dài, phần nhiệt độ cao hơn không khí giảm xuống còn $1/\mathrm{e}$, tức 37 phần trăm, sau mỗi chiều dài $\ell$. Trong một thanh dài $L$ có đầu cuối nằm trong không khí thì
$$ T(x) = T_\mathrm{air} + (T_\mathrm{pan} - T_\mathrm{air})\,\frac{\cosh\big((L-x)/\ell\big)}{\cosh(L/\ell)} . $$ {#eq:xpn-handle}

Ở đây $T_\mathrm{pan}$ là nhiệt độ của chảo và $T_\mathrm{air}$ là nhiệt độ của không khí. Chữ *cosh* chỉ nói rằng rất ít nhiệt thoát ra qua cái đầu nhỏ ở cuối thanh.

::: example ex:xpn-handle (Bốn cái tay cầm cùng một hình dạng)
*Cho biết.* Một thanh có tiết diện 20 mm nhân 4 mm, dài 150 mm, gắn vào một cái chảo 180 °C. Không khí có 20 °C, và chúng tôi chọn $h = \qty{10}{W/(m^2 K)}$ cho không khí lặng trong bếp. Vậy $A = \qty{80}{mm^2}$ và $u = \qty{48}{mm}$.

*Thép không gỉ.* Với 16,3 W/(m K) ta được $\ell = \sqrt{16{,}3 \times 8{,}0 \times 10^{-5}/(10 \times 0{,}048)} = \qty{0.052}{m}$.

*Đầu cuối của nó.* $L/\ell = 2{,}88$, và $\cosh 2{,}88 = 8{,}9$. Vậy đầu cuối có $20 + 160/8{,}9 = \qty{38}{°C}$.

*Các chất khác.*

| Chất rắn | $\ell$ | Đầu cuối |
| --- | ---: | ---: |
| đồng | 259 mm | 156 °C |
| nhôm | 199 mm | 143 °C |
| thép carbon | 87 mm | 76 °C |
| thép không gỉ | 52 mm | 38 °C |
| gỗ | 5 mm | 20 °C |

*Nhìn lại.* Đồng dẫn nhiệt tốt hơn thép không gỉ 25 lần, nhưng chiều dài $\ell$ của nó chỉ lớn hơn 5 lần. Đó là do căn bậc hai. Vậy muốn có tay cầm tốt gấp đôi thì cần một chất rắn dẫn nhiệt kém hơn bốn lần.
:::

::: figure fig:xpn-handle {fig=m3-10-handle-along-its-length width=1 interactive=handle-along-its-length}
Nhiệt độ dọc theo tay cầm cho năm chất rắn của ví dụ, do tính ra. Trên trang web, bạn thay đổi độ dẫn và chiều dài.
:::

Các đầu dây thần kinh trong da bắt đầu báo đau ở gần 43 °C [@caterina1997]. Hãy lấy đó làm giới hạn cho bàn tay. Tay cầm bằng thép xuống dưới mức ấy ở chỗ cách chảo 11 cm. Mười xentimét đầu tiên vẫn quá nóng, và vì thế một cái tay cầm tốt thì dài hơn bàn tay nắm nó.

Mô hình chỉ hỏi một điều. Nhưng tay cầm còn phải đỡ được cái chảo, chịu được nước, và chịu được 180 °C ở gốc. Vì vậy tay cầm thật thường có một đoạn cổ bằng thép và phần để nắm làm bằng thứ khác.

## Dưới con chip thì ngược lại {#sec:xpn-chip}

Một con chip toả nhiệt ở một chỗ nhỏ, và nhiệt phải đi ra. Ở đây người ta cần chất dẫn nhiệt *tốt nhất*.

::: example ex:xpn-chip (Một tấm dưới mười oát)
*Cho biết.* Một con chip 1 cm² toả ra 10 W. Nó nằm trên một tấm dày 1 mm. Mặt trên của tấm ấm hơn mặt dưới bao nhiêu?

*Mật độ dòng nhiệt.* 10 W qua 1 cm² là $10^5$ W/m².

*Độ giảm.* Theo @eq:cdc-slab, độ giảm là $J_q d/\lambda_\mathrm{th} = 10^5 \times 10^{-3}/\lambda_\mathrm{th} = \qty{100}{W/(m.K)}/\lambda_\mathrm{th}$, tính bằng kelvin. Đồng làm mất 0,25 K, aluminium nitride 0,37 K, alumina 3,0 K, và thuỷ tinh hữu cơ 500 K.

*Nhìn lại.* Trước đó rất lâu, thuỷ tinh hữu cơ đã hỏng rồi, nên con số này nói "không làm được". Alumina làm mất nhiều gấp mười hai lần đồng, nhưng 3 K không gây khó khăn gì cho con chip.
:::

::: figure fig:xpn-chip {fig=m3-10-chip-and-base width=1}
Độ giảm nhiệt độ trong một tấm dày 1 mm dưới 10 W trên 1 cm². Các thanh rỗng là những chất dẫn cả điện, và chúng cần thêm một lớp chặn dòng điện.
:::

Tấm nào tốt nhất? Câu hỏi này không có câu trả lời nếu thiếu phần còn lại của công việc. Đồng thắng về nhiệt, nhưng nó sẽ nối mọi dây của con chip với nhau. Alumina không dẫn điện, và nó là một loại gốm thông dụng. Aluminium nitride không dẫn điện và dẫn nhiệt tốt gấp tám lần. Vì thế người ta dùng nó ở nơi mà 3 K là quá nhiều, hoặc nơi con chip toả ra 100 W chứ không phải 10.

::: figure fig:xpn-check-handle {fig=m3-10-check-which-handle width=1}
Ba cái tay cầm cùng hình dạng trên cùng một cái chảo. Tên của chúng đã bị xoá.
:::

::: check chk:xpn-handle
1. Trong @fig:xpn-check-handle, một đường cong là của thép không gỉ, một của nhôm và một của thuỷ tinh. Đường nào là của chất nào?
2. Hãy đọc $\ell$ của đường B. Đó là chỗ còn lại 59 °C trong số 160 °C, nếu thanh dài.
3. Người ta làm một tay cầm mỏng đi một nửa, 2 mm thay cho 4. Đầu cuối của nó ấm hơn hay nguội hơn?
4. Kẽm có độ dẫn điện $\qty{1.66e7}{S/m}$ ở 25 °C. Hãy ước lượng độ dẫn nhiệt của nó.
:::
