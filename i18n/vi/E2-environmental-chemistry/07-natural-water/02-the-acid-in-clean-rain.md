---
title: Acid trong nước mưa sạch
source: content/E2-environmental-chemistry/07-natural-water/02-the-acid-in-clean-rain.md
source_hash: 9e5f0870
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cái cốc để hở {#sec:rvr-open-glass}

Hãy nghĩ đến thứ nước tinh khiết nhất mà một phòng thí nghiệm làm ra được. Trong chai kín không có chút không khí nào, nó có pH 7,0 ở 25 °C. Bây giờ ai đó mở chai rồi đi ăn trưa. Một giờ sau, pH thấp hơn hẳn, mà không ai cho gì vào.

Có thứ gì đó đã tự vào. Trong một triệu phân tử của không khí ở trên mặt nước có 425,6 phân tử carbon dioxide [@noaaaggi2026], và một số đi vào nước. Ở đó, vài phân tử gặp một phân tử nước và biến thành một acid, và acid này cho đi một proton. @fig:rvr-co2-drop vẽ ba bước.

::: figure fig:rvr-co2-drop {fig=e2-07-co2-goes-into-a-drop width=1}
Carbon dioxide làm gì ở rìa một giọt nước. Một số phân tử lặn vào, phần lớn số ấy vẫn giữ nguyên, và một ít cho nước một proton. Mọi bước đều diễn ra theo cả hai chiều cùng lúc. Hình vẽ: trong giọt nước thật, quanh mỗi phân tử có hàng triệu phân tử nước.
:::

Mưa có đủ thời gian cho việc này. Giọt mưa nhỏ và rơi trong vài phút. Vậy dự đoán của bạn đã có câu trả lời: nước mưa sạch ở *dưới* 7 một chút. Dưới bao nhiêu? Bạn có thể tính ra từ hai hằng số. Ta đã làm việc này trong P2 (@ex:pro-rain), như một ví dụ giữa những ví dụ khác. Ở đây nó là nền móng cho mọi thứ tiếp theo, nên ta làm chậm lại.

::: derivation der:rvr-root (Các ion hydrogen của thứ nước không có gì khác ở trong)
Trong giọt nước, ba điều cùng đúng một lúc.

*Khí.* Định luật Henry (@law:mvl-henry) cho lượng carbon dioxide trong nước từ áp suất $p$ của nó trong không khí, $[\ce{CO2}] = K_\mathrm{H}\,p$. Trong chương này $K_\mathrm{H}$ tính theo mol/(L atm), vì các bài báo về nước dùng đơn vị ấy.

*Acid.* Một phần khí cho đi một proton, $\ce{CO2 + H2O <=> H+ + HCO3-}$, với
$$ K_\mathrm{a} = \frac{[\ce{H+}]\,[\ce{HCO3-}]}{[\ce{CO2}]} . $$

*Điện tích.* Cả giọt nước thì không mang điện. Mỗi $\ce{H+}$ có một $\ce{HCO3-}$ của mình. Vậy $[\ce{H+}] = [\ce{HCO3-}]$. Ta bỏ qua hydroxide: ở pH 5,6, cứ 600 ion hydrogen thì chưa có đến một ion hydroxide.

Đặt điều thứ nhất và điều thứ ba vào điều thứ hai, và giọt nước nói ra bí mật của mình:
$$ [\ce{H+}]^2 = K_\mathrm{a}\,K_\mathrm{H}\,p . $$ {#eq:rvr-rain}
:::

::: example ex:rvr-clean-rain (pH của nước mưa sạch)
pH của mưa trong không khí năm 2025 là bao nhiêu? Và vào khoảng năm 1750, khi không khí có 278 ppm, thì là bao nhiêu? Ở 25 °C, $K_\mathrm{H}$ là 0,0345 mol/(L atm) [@sander2023] và $K_\mathrm{a}$ là $4{,}45\times 10^{-7}$.

Trước hết hãy đoán. Không khí có ít khí này, và acid của nó thì yếu. pH sẽ xuống 6,9, xuống 6, hay xuống 5?

Phép tính. Áp suất là $425{,}6\times 10^{-6}$ atm, nên
$$ [\ce{CO2}] = \qty{0.0345}{} \times \qty{425.6e-6}{} = \qty{14.7e-6}{}\ \mathrm{mol/L}, $$
$$ [\ce{H+}] = \sqrt{\qty{4.45e-7}{} \times \qty{14.7e-6}{}} = \qty{2.56e-6}{}\ \mathrm{mol/L}. $$
pH là 5,59. Với 278 ppm, bạn được $2{,}07\times 10^{-6}$ mol/L và pH 5,68.

*Điều này có nghĩa là:* nước mưa sạch có số ion hydrogen gấp 26 lần nước tinh khiết. Nó tự chua, và nó đã chua từ trước khi có ống khói đầu tiên. Toàn bộ lượng carbon dioxide mới thêm chỉ làm pH đổi chưa đến một phần mười.
:::

## Cứ bảy phân tử thì một {#sec:rvr-one-in-seven}

Hãy nhìn lại hai con số của ví dụ. Một lít nước mưa đã nhận 14,7 µmol carbon dioxide còn giữ nguyên, và thêm 2,56 µmol đã biến thành ion. Vậy cứ bảy phân tử lặn vào thì một phân tử đã tách ra (@fig:rvr-one-in-seven). Sáu phân tử kia bơi quanh như một chất khí hoà tan, giống oxygen.

::: figure fig:rvr-one-in-seven {fig=e2-07-one-in-how-many width=1}
Trong 100 phân tử carbon dioxide mà một giọt mưa sạch đã nhận, 85 phân tử vẫn giữ nguyên. Mười lăm phân tử đã thành một ion hydrogencarbonate và một ion hydrogen. Tính ra, cho không khí năm 2025 ở 25 °C.
:::

Phần này không cố định. Trong nước có ga mạnh hơn, hàng trăm phân tử mới có một phân tử tách ra. Trong nước loãng hơn thì phần ấy lớn hơn. Bạn đã gặp điều này trong P2: acid yếu càng loãng thì phần tách ra càng lớn (@sec:pro-more-water).

Và hãy nghĩ xem tất cả những thứ này loãng đến mức nào. Cứ một ion hydrogen thì có hơn hai mươi triệu phân tử nước. Không cái lưỡi nào nhận ra. Nhưng con sông thì có thời gian, còn ngọn núi thì không tránh đi đâu được.

## Khí gấp bốn, acid gấp đôi {#sec:rvr-root}

Trong @eq:rvr-rain có một bình phương, nên số ion hydrogen tăng theo *căn* của áp suất. Khí gấp bốn lần thì ion hydrogen gấp đôi, và điều ấy làm pH đổi 0,30.

::: figure fig:rvr-rain-slider {fig=e2-07-rain-from-seven-to-five-six width=1 interactive=rain-with-a-slider}
pH của thứ nước chỉ có carbon dioxide của không khí ở trong. Mỗi bước sang phải là gấp mười lần. Các chấm là không khí năm 1750, năm 2025, và không khí trong đất có 2 phần trăm khí này. Trong hình động, bạn tự đặt lượng khí. Tính bằng @eq:rvr-rain ở 25 °C.
:::

| Ở đâu | CO₂, ppm | pH |
| --- | ---: | ---: |
| không khí năm 1750 | 278 | 5,68 |
| không khí năm 2025 | 425,6 | 5,59 |
| gấp đôi không khí năm 1750 | 556 | 5,53 |
| gấp bốn không khí năm 1750 | 1112 | 5,38 |
| không khí trong đất, 2 phần trăm | 20 000 | 4,76 |
| CO₂ tinh khiết ở 1 atm, như trên nước có ga đã hết sủi bọt | 1 000 000 | 3,91 |

Vậy riêng carbon dioxide không làm ra *mưa acid*. Muốn dùng nó để đưa mưa từ 5,6 xuống 4,3, bạn cần không khí có nhiều khí này gấp 400 lần. Một thứ khác đã làm việc đó (@sec:rvr-two-acids). Lượng carbon dioxide mới thêm thì có làm đổi pH của biển, và ở đó một phần mười đã là nhiều. Chương 8 nói về chuyện ấy.

## 5,6 có phải là ranh giới không? {#sec:rvr-no-border}

Cơ quan môi trường của Hoa Kỳ viết rằng mưa bình thường có pH khoảng 5,6 và mưa acid phần lớn nằm giữa 4,2 và 4,4 [@epa2026]. Người ta dễ biến con số đầu thành một ranh giới: ở trên là sạch, ở dưới là không sạch. Thiên nhiên không biết ranh giới này. Butler và Likens đưa ra pH từ 5,1 đến 5,2 cho mưa ở nơi xa con người [@butler2012]. (Chúng tôi chỉ đọc phần tóm tắt.) Biển, núi lửa và cây cối cũng thải ra những lượng nhỏ acid khác. Và gió có thể cuốn bụi lên. Nơi nào trong bụi có đá vôi thì bụi lấy acid đi, và mưa trên pH 6 rơi xuống từ một bầu trời mà chẳng ai gọi là sạch hơn. Năm 2024, bản đồ lưới của mạng đo mưa Hoa Kỳ ghi 6,1 cho Minneapolis và 5,2 cho khu rừng Hubbard Brook ở New Hampshire [@nadp2026].

Vậy 5,6 không phải là ranh giới. Nó là kết quả của một phép tính: pH của nước *nếu* trong không khí không có gì khác ngoài carbon dioxide. Một phép tính như thế rất đáng giá. Khi pH đo được nằm ở chỗ khác, bạn biết trong mưa có thêm thứ gì đó, và bạn có thể đi tìm.

::: check chk:rvr-rain
Hãy dùng @fig:rvr-check-rain.

1. Đọc pH của nước mưa sạch trong kỉ băng hà gần đây nhất, khi không khí có 190 ppm.
2. Một chai kín đựng nước tinh khiết có pH 7,0. Ai đó mở chai, chờ một giờ rồi đóng lại. pH có trở về 7 không?
3. Muốn mưa sạch có pH 5,0 thì không khí cần bao nhiêu carbon dioxide? Hãy đọc trên hình, rồi tính.
:::

::: figure fig:rvr-check-rain {fig=e2-07-check-rain width=1}
Dùng cho @chk:rvr-rain. Vẫn là đồ thị trong @fig:rvr-rain-slider, trên giấy kẻ ô và không có các chấm. Tính ra.
:::
