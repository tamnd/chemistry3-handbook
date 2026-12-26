---
title: Nước trong không khí
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/04-water-in-the-air.md
source_hash: ff22ac84
translator: agent:vi-2026-12
reviewed_by: ""
---

Đài báo: "Độ ẩm 60 phần trăm." Sáu mươi phần trăm *của cái gì*? Nếu 60 phần trăm không khí là nước thì nước sẽ nhiều hơn cả nitơ và oxygen cộng lại, và bạn không thể sống trong đó. Ở Chương 2, một con số phần trăm mà không có cái toàn thể của nó thì chẳng có giá trị gì (@sec:ucf-wet-and-dry). Ở đây cái toàn thể thật lạ. Nó là thứ không có ở đó. Nó là lượng nước *có thể* có ở đó.

::: definition def:vap-relative-humidity (Độ ẩm tương đối) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
Không khí ở nhiệt độ $T$ có hơi nước với áp suất riêng phần $p_\mathrm{w}$. **Độ ẩm tương đối** của nó là
$$ \varphi = \frac{p_\mathrm{w}}{p^*(T)} . $$ {#eq:vap-relative-humidity}
Ở đây $p^*(T)$ là áp suất hơi của nước ở nhiệt độ của không khí. Khi $\varphi = 1$, tức là 100 phần trăm, không khí *bão hoà*.
:::

Hãy nghĩ đến một thanh mới tô đầy một nửa. Phần đã tô là nước đang có. Cả thanh là nước có thể có, và chiều dài của nó phụ thuộc vào nhiệt độ (@fig:vap-two-bars-of-humidity).

::: figure fig:vap-two-bars-of-humidity {fig=t1-06-two-bars-of-humidity width=1}
Đang có và có thể có. Cả ba phòng có cùng một lượng nước, 1,90 kPa hơi nước. Cái khung quanh nó dài ra theo nhiệt độ, vì thế số phần trăm giảm xuống.
:::

Con số phần trăm gây rắc rối chính vì vậy. Nó thay đổi khi lượng nước thay đổi, và nó cũng thay đổi khi *không ai đụng đến nước*. Lấy không khí 25 °C và 60 phần trăm. Nước của nó có $0{,}60 \times 3{,}17 = 1{,}90$ kPa. Làm phòng ấm lên 35 °C: vẫn là 1,90 kPa, nhưng bây giờ là trên 5,63, tức là 34 phần trăm. Làm phòng lạnh xuống 17 °C thì nó là 98 phần trăm. Hãy tự kéo trong @fig:vap-same-water-other-percent.

::: figure fig:vap-same-water-other-percent {fig=t1-06-same-water-other-percent width=1 interactive=vap-same-water}
Hãy thay đổi nhiệt độ của không khí. Nước giữ nguyên, cái khung dài ra rồi ngắn lại, và số phần trăm chạy theo cái khung. Hãy kéo xuống từ từ và xem điều gì xảy ra khi thấp hơn 17 °C.
:::

## Một con số giữ nguyên {#sec:vap-number-that-stays}

Để làm phép cân bằng, bạn cần một con số giữ nguyên khi không khí được làm ấm, làm lạnh hay nén lại. Ở Chương 2, mẹo là so sánh với phần ở lại (@eq:ucf-dry-basis). Trong không khí, phần ấy là *không khí khô*: nitơ, oxygen và argon. Chúng đi qua lò sưởi hay thổi qua phô mai ướt mà chẳng có gì xảy ra. Vậy hãy đếm nước cho mỗi kilôgam không khí khô.

::: definition def:vap-humidity-ratio (Dung ẩm) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Dung ẩm** $\omega$ của không khí ẩm là khối lượng hơi nước trong đó chia cho khối lượng không khí khô. Với áp suất toàn phần $p$ thì
$$ \omega = \frac{m_\mathrm{w}}{m_\mathrm{dry}} = \qty{0.622}{} \cdot \frac{p_\mathrm{w}}{p - p_\mathrm{w}} . $$ {#eq:vap-humidity-ratio}
Chữ "dry" ở chân chỉ không khí khô.
:::

*Số 0,622 từ đâu ra.* Trong cùng một thể tích, các lượng chất tỉ lệ với các áp suất riêng phần: $n_\mathrm{w}/n_\mathrm{dry} = p_\mathrm{w}/(p - p_\mathrm{w})$. Muốn ra khối lượng, hãy nhân ở trên với khối lượng mol của nước và ở dưới với khối lượng mol của không khí khô, và $18{,}02/28{,}97 = 0{,}622$.

Tỉ số này nhỏ, nên người ta ghi bằng gam cho mỗi kilôgam không khí khô. Trong phòng khách nó nằm giữa 5 và 12 g/kg. Sách khác gọi nó là $w$, $x$ hay $Y$. Chúng tôi dùng $\omega$, vì trong tập này $w$ là phần khối lượng và $Y$ là hiệu suất.

::: example ex:vap-summer-air (Một ngày hè bằng con số)
*Câu hỏi.* Không khí có 25 °C và 60 phần trăm, ở 101,3 kPa. Trong đó có bao nhiêu nước cho mỗi kilôgam không khí khô, và bao nhiêu trong mỗi mét khối?

*Áp suất của nước:* $p_\mathrm{w} = 0{,}60 \times \qty{3.17}{kPa} = \qty{1.90}{kPa}$.

*Cho mỗi kilôgam không khí khô:*
$$ \omega = \qty{0.622}{} \times \frac{\qty{1.90}{}}{\qty{101.3}{} - \qty{1.90}{}} = \qty{0.0119}{} = \qty{11.9}{g/kg} . $$

*Trong mỗi mét khối,* dùng định luật chất khí cho riêng nước:
$$ \frac{p_\mathrm{w} M_\mathrm{w}}{RT} = \frac{1900 \times \qty{18.02}{}}{\qty{8.314}{} \times \qty{298.15}{}} = \qty{13.8}{g/m^3} . $$

*Nhìn lại.* Một mét khối không khí này nặng 1,18 kg, nên 11,9 g cho một kilôgam và 13,8 g cho một mét khối hợp với nhau. Một phòng khách 50 m³ có $50 \times 13{,}8 = 690$ g nước trong không khí. Rót ra thì được gần đầy một cái chai.
:::

::: figure fig:vap-grams-in-a-room {fig=t1-06-grams-in-a-room width=1}
Hơi nước trong 50 m³ không khí, rót vào những cốc 200 mL. Phòng tắm sau khi tắm nước nóng, 25 °C và 95 phần trăm; phòng khách, 20 °C và 50 phần trăm; đường phố mùa đông, 0 °C và 80 phần trăm.
:::

Giờ hãy trở lại với dự đoán của bạn ở trang đầu.

::: example ex:vap-winter-room (Vì sao mùa đông không khí khô)
*Câu hỏi.* Không khí 0 °C và 80 phần trăm vào phòng rồi được làm ấm lên 20 °C. Bây giờ độ ẩm của nó là bao nhiêu?

*Cái gì giữ nguyên?* Nước và không khí khô, và cả áp suất toàn phần. Vậy $p_\mathrm{w}$ cũng giữ nguyên.
$$ p_\mathrm{w} = \qty{0.80}{} \times \qty{0.611}{kPa} = \qty{0.489}{kPa}, \qquad \varphi = \frac{\qty{0.489}{}}{\qty{2.34}{}} = \qty{0.21}{} . $$

*Câu trả lời là 21 phần trăm.* Trước và sau, mỗi kilôgam không khí khô vẫn có 3,0 g nước.

*Nhìn lại.* Lò sưởi không "đốt" mất nước, và nó cũng không lấy nước khỏi không khí. Số gam vẫn thế. Thứ dài ra là cái khung. Cũng vì vậy mà mùa đông nên mở cửa sổ một lúc: không khí ẩm trong phòng đi ra, và không khí có 3,0 g/kg đi vào, ngay cả khi trời mưa.
:::

::: example ex:vap-laundry (Quần áo ướt trong phòng kín)
*Câu hỏi.* Bạn phơi mớ quần áo có 2,0 kg nước trong một phòng kín 50 m³ ở 20 °C. Quần áo có khô được không?

*Nước cần bao nhiêu chỗ:* $2000/50 = 40$ g trong mỗi mét khối, nếu tất cả đi vào không khí trong phòng.

*Có thể có bao nhiêu:* ở 20 °C, hơi nước có nhiều nhất là 2,34 kPa, tức là 17,3 g trong mỗi mét khối.

*Câu trả lời là không.* Chưa đến một nửa số nước tìm được chỗ, dù lúc đầu không khí khô hoàn toàn. Nếu lúc đầu là 50 phần trăm thì mỗi mét khối chỉ còn trống $17{,}3 - 8{,}6 = 8{,}7$ g, tức là 430 g trong cả phòng. Sau đó quần áo cứ ướt, và tường cũng ướt theo.

*Nhìn lại.* Cửa sổ mở thì không khí được thay hết lần này đến lần khác, và mỗi lần nó mang đi phần nước của mình. Chỉ ấm mà không có không khí mới thì quần áo không khô. Nước cần một *lối ra*.
:::

## Một ngày trong một căn phòng {#sec:vap-day-in-a-room}

@fig:vap-day-in-a-room cho cả hai con số trong một ngày. Ban đêm phòng nguội đi, và số phần trăm đi lên, tuy không ai thêm chút nước nào. Đến trưa nắng chiếu vào, và nó đi xuống. Buổi tối có người nấu ăn: bây giờ cả số gam cũng đi lên. Rồi cửa sổ mở ra, và cả hai cùng giảm. Nếu chỉ có số phần trăm, bạn thấy một đường lên lên xuống xuống, mà không nói được lần nào lên là do nước, lần nào là do lạnh.

::: figure fig:vap-day-in-a-room {fig=t1-06-day-in-a-room width=1}
Một ngày trong phòng, với những con số chúng tôi tự nghĩ ra rồi tính. Trên cùng là nhiệt độ, ở giữa là số gam nước cho mỗi kilôgam không khí khô, dưới cùng là độ ẩm tương đối.
:::

Hơi nước cũng chiếm chỗ của các chất khác. Trong không khí bão hoà ở 30 °C, nó chiếm 4,2 phần trăm số phân tử, và oxygen giảm từ 20,95 xuống 20,1 phần trăm. Bạn không nhận ra điều đó. Nếu là một chất khí khác tràn vào phòng thì có khi chết người, vì không ai ngửi hay nhìn thấy là đang thiếu oxygen: phép tính cho nitơ nằm ở @ex:air-nitrogen-in-a-room.

::: figure fig:vap-check-which-is-wetter {fig=t1-06-check-which-is-wetter width=1}
Cho câu 1 dưới đây. Sa mạc buổi trưa, 35 °C và 20 phần trăm, và cánh đồng mùa đông có sương mù, 0 °C và 100 phần trăm.
:::

::: check chk:vap-water-in-air
1. Không khí nào trong @fig:vap-check-which-is-wetter có nhiều hơi nước hơn cho mỗi kilôgam không khí khô? Hãy đoán trước, rồi mới tính.
2. Không khí có 20 °C và 50 phần trăm. Áp suất riêng phần của nước là bao nhiêu? $\omega$ là bao nhiêu?
3. Bạn sưởi một phòng kín từ 20 lên 25 °C. Trong các số sau, số nào thay đổi: $p^*$, $\varphi$, $\omega$? (Hãy bỏ qua thay đổi nhỏ của áp suất toàn phần.)
4. Có người nói: "Hôm qua là 80 phần trăm, hôm nay là 40, vậy một nửa số nước đã đi mất." Bạn sẽ hỏi lại câu gì?
:::
