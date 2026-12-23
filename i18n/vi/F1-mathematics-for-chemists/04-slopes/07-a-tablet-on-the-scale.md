---
title: Viên sủi trên bàn cân
source: content/F1-mathematics-for-chemists/04-slopes/07-a-tablet-on-the-scale.md
source_hash: 1f1db8c8
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi soạn bài này bằng một định luật tốc độ, một quy tắc tự đặt ra cho nhiệt độ và một chương trình nhỏ. Chưa ai đặt cái cốc này lên cân, nên mọi số đo in ở đây đều là số mô phỏng.

## Câu hỏi

Một viên sủi rơi vào nước lạnh, một viên khác rơi vào nước ấm. Ai cũng thấy viên trong nước ấm sủi mạnh hơn. Nhanh hơn *bao nhiêu lần*? Mắt bạn không nói được. Một cái cân và một chiếc điện thoại thì nói được, vì khí thoát khỏi cốc và mang theo khối lượng của mình.

Trước khi bắt đầu, hãy viết ra dự đoán của bạn. Ở 34 °C, độ dốc đầu tiên lớn gấp ______ lần ở 10 °C. Đến cuối, viên trong nước ấm đã mất (nhiều hơn, ít hơn, bằng) ______, vì ______.

::: lab lab:slo-tablet (Viên sủi tan nhanh đến đâu?) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="effervescent-tablet 3 tablets, water, warm-water 200 mL, ice 200 g, safety-glasses 2 pieces, pocket-scale 1 piece"}

Bạn thả ba viên vitamin C loại sủi bọt, lần lượt từng viên, vào 100 mL nước lạnh, nước bằng nhiệt độ phòng và nước ấm tay. Điện thoại quay phim con số trên cân. Sau đó, cứ 5 giây bạn đọc phim một lần, và mỗi cốc cho bạn một đồ thị. Hãy dành ra một giờ.

::: safety {ghs=GHS07}

- **Đeo:** kính bảo hộ, cả bạn và mọi người nhìn vào cốc, từ viên đầu tiên đến lúc rửa xong lần cuối. Bọt làm bắn lên những giọt nhỏ, và trong viên có citric acid, thứ làm xót mắt. Dấu chấm than (GHS07) nói điều đó.
- **Luôn để hở cốc,** vì một viên sinh ra khoảng một phần ba lít khí, và đồ đậy kín có thể vỡ tung. Không bao giờ làm bài này trong chai, trong ống hay trong lọ có nắp.
- **Không phải để uống.** Cái cốc trông như một cốc nước uống, nhưng không phải. Không ai uống nước trong đó, và không ai nuốt viên nào đã dùng trong bài này. Hãy viết KHÔNG PHẢI ĐỒ UỐNG lên cốc.
- **Nước ấm, không phải nước nóng.** Một người lớn lấy nước từ vòi và đo nhiệt độ. Nước luôn dưới 40 °C.
- **Trẻ nhỏ:** các em tưởng viên vitamin là kẹo, nên hãy đậy ống thuốc lại và cất đi trước khi bắt đầu cân.
- **Pin của cái cân:** cân bỏ túi hoặc nhiệt kế có màn hình có thể có pin cúc áo bên trong, và một em nhỏ nuốt phải pin cúc áo có thể bị thương nặng trong vòng hai giờ [@poisoncontrolbattery2026]. Vì vậy nắp pin luôn đóng, và làm xong thì cất cả hai ở nơi trẻ nhỏ không với tới. Nếu một em nhỏ đã nuốt pin, hãy gọi số cấp cứu ngay (ở Việt Nam là 115, nếu không được thì 113), và không gây nôn.
- **Đổ bỏ:** đổ cốc vào bồn rửa cùng với nước. Lau bàn bằng khăn ướt. Cái cốc không trở về bếp nữa, còn thìa thì rửa sạch rồi mới trả về.
- **Vào mắt:** rửa ngay dưới vòi nước chảy, ít nhất 15 đến 20 phút, và tháo kính áp tròng. Sau đó gọi trung tâm chống độc [@poisoncontrol2026].
- **Dưới 14 tuổi:** một người lớn ngồi ở bàn suốt buổi.
- **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______

:::

**Trên bàn.** @fig:slo-tablet-setup có đủ mọi thứ. Cân là loại cân bỏ túi hiện đến 0,01 g và chịu được từ 150 g trở lên. Cân nhà bếp chỉ hiện đến 1 g thì không thấy gì ở đây, vì một viên chỉ mất khoảng nửa gam. Cốc bằng nhựa, nhẹ và rộng, có miệng cao hơn mặt nước khoảng 4 cm. Bạn còn cần một cái đĩa nhẹ, một nhiệt kế, một cái thìa sạch và khô, một tấm bìa để quạt, và một bình nước đá.

::: figure fig:slo-tablet-setup {fig=f1-04-tablet-setup width=1}
Mọi thứ cho ba lần làm. Viên thuốc chờ trên đĩa, bên cạnh cốc, nên cân nó cả trước lẫn sau. Những giọt rơi xuống đĩa cũng được cân.
:::

**Trước hết, một cốc không có viên nào.** Rót 100 mL nước ấm tay vào cốc, đặt cốc lên đĩa, đặt đĩa lên cân. Mỗi phút đọc khối lượng một lần, trong 5 phút. Thứ đang mất đi lúc này là nước bay hơi. Ghi lại lượng mất trong mỗi phút. Làm như thế với 100 mL nước bằng nhiệt độ phòng. Mỗi con số thuộc về lần làm của nó: sau này, cứ mỗi phút bạn lại trừ nó một lần khỏi kết quả của lần làm ấy. Với nước lạnh thì không trừ gì, vì nước lạnh hầu như không mất đi.

**Một lần làm.**

1. Chuẩn bị nước đúng nhiệt độ: 10 °C từ bình nước đá, khoảng 22 °C từ nhiệt độ phòng, 34 °C từ vòi. Đong 100 mL vào cốc rỗng, không để lọt đá vào. Ghi nhiệt độ.
2. Đặt cốc và một viên khô lên đĩa, rồi đặt đĩa lên cân. Không để thứ gì chạm vào bàn. Ghi khối lượng lúc đầu.
3. Bắt đầu quay phim. Con số phải nét, và điện thoại phải tự đứng được.
4. Dùng thìa nhấc viên lên và để nó trượt vào nước. Không đè lên đĩa. Lúc viên chạm nước là thời điểm không.
5. Bỏ tay ra. Đừng thổi, đừng đi lại, hãy đóng cửa sổ. Quay cho đến khi con số không đổi trong trọn một phút. Trong nước lạnh, việc này có thể mất 7 phút hoặc lâu hơn.
6. Quạt tấm bìa trên miệng cốc trong 10 giây, chờ một chút, rồi đọc thêm một lần. Sau đó đo lại nhiệt độ.
7. Đổ cốc vào bồn rửa, tráng sạch rồi lau khô cho lần sau.

| Thời gian, s | Lượng mất ở 10 °C, g | Lượng mất ở 22 °C, g | Lượng mất ở 34 °C, g | Của bạn, g |
| --- | --- | --- | --- | --- |
| 0 | 0,00 | 0,00 | 0,00 | |
| 10 | 0,07 | 0,11 | 0,20 | |
| 20 | 0,11 | 0,19 | 0,32 | |
| 30 | 0,16 | 0,27 | 0,38 | |
| 40 | 0,19 | 0,32 | 0,44 | |
| 50 | 0,23 | 0,35 | 0,46 | |
| 60 | 0,26 | 0,38 | 0,48 | |
| 80 | 0,32 | 0,43 | 0,49 | |
| 100 | 0,36 | 0,46 | 0,50 | |
| 120 | 0,39 | 0,48 | 0,51 | |
| 140 | 0,41 | 0,48 | | |
| 180 | 0,45 | 0,48 | | |
| 240 | 0,47 | 0,50 | | |
| 300 | 0,48 | | | |
| 420 | 0,49 | | | |

:::

Mọi số đo trong bảng đều là số mô phỏng. Chỗ nào trống thì phim của lần làm ấy đã hết. Chương trình cho độ dốc tỉ lệ với phần còn lại, như với đường của năm 1850. Đến cuối, cả ba viên đều mất 0,50 g. Cứ thêm 12 độ thì tốc độ tăng gấp đôi, một quy tắc chúng tôi tự đặt ra cho ví dụ này. Trên mỗi số đo có một sai số ngẫu nhiên khoảng 0,006 g, và cân làm tròn đến 0,01 g.

## Điều bạn thấy, điều các hạt làm, điều kí hiệu nói {#sec:slo-tablet-views}

**Bạn thấy:** một viên thuốc nhả bọt và nhỏ dần đi. Con số trên cân giảm, lúc đầu nhanh rồi ngày càng chậm.

**Các hạt:** nước ngấm vào chất rắn và giải phóng các ion. Một ion hydrogen gặp một ion hydrogen carbonate, và carbon dioxide hình thành, như trong @rxn:slo-tablet. Các phân tử tụ lại thành bọt, bọt nổi lên và vỡ, rồi khí tràn qua miệng cốc. Một phần khí ở lại, hoà tan trong nước.

**Kí hiệu:** gọi $m$ là khối lượng đã rời khỏi cốc sau thời gian $t$, và $m_\mathrm{end}$ là lượng mất ở cuối. Độ dốc $\mathrm{d}m/\mathrm{d}t$ là tốc độ sủi, tính bằng gam mỗi giây. Phần còn có thể thoát ra là $m_\mathrm{end} - m$.

Nhiều nhất thì bao nhiêu có thể thoát ra? Nhãn của ống thuốc cho biết. Giả sử nhãn ghi mỗi viên có 0,30 g sodium. Nếu tất cả số ấy đi cùng hydrogen carbonate, thì cứ mỗi $\ce{Na^+}$ có một $\ce{HCO3^-}$, và mỗi ion này cho một $\ce{CO2}$:
$$ \frac{\qty{0.30}{g}}{\qty{22.99}{g/mol}} \times \qty{44.01}{g/mol} = \qty{0.57}{g}. $$
Đây là giới hạn trên. Viên thuốc có thể chứa sodium trong những muối khác, và sodium carbonate chỉ cho một $\ce{CO2}$ với mỗi hai $\ce{Na^+}$. Hãy dùng con số trên nhãn của chính bạn, và bỏ phép tính này đi nếu nhãn không ghi.

## Phân tích số liệu {#sec:slo-tablet-analysis}

1. **Từ phim đến đường cong.** Cứ 5 giây đọc con số một lần; bảng số liệu ở trên chỉ ghi một phần các số đo. Lượng mất là khối lượng lúc đầu trừ đi số đo. Vẽ ba lần làm lên cùng một tờ giấy, như trong @fig:slo-tablet-data.
2. **Mỗi lần làm hai độ dốc.** Lấy một độ dốc gần lúc đầu và một độ dốc ở chỗ đã mất một nửa. Chọn hai số đo như ở @sec:slo-too-close: cách nhau 10 giây trong nước ấm, 20 giây ở nhiệt độ phòng, 40 giây trong nước lạnh.
3. **Chia.** Với mỗi độ dốc, hãy tính lượng còn sẽ mất tại thời điểm giữa, rồi chia độ dốc cho lượng ấy.
4. **So sánh các nhiệt độ.** Từ 10 °C đến 34 °C, thương đầu tiên tăng bao nhiêu lần? Hãy so với @sec:slo-ten-degrees.

::: figure fig:slo-tablet-data {fig=f1-04-tablet-data width=1 interactive=tablet-slope}
Một ví dụ tính ra, không phải số đo thật. Các điểm là số đo mô phỏng, các đường cong là định luật mà chương trình đã dùng, và các đoạn thẳng ngắn là độ dốc vào lúc một nửa lượng khí đã thoát ra.
:::

Đây là phép chia cho các lần làm mô phỏng, tính bằng miligam, với 1000 mg là 1 g. Hãy xem hàng đầu tiên của 22 °C. Các số đo ở 0 và ở 20 giây là 0,00 và 0,19 g, nên độ dốc tại 10 giây là 190 mg / 20 s = 9,5 mg/s. Tại 10 giây, 0,11 g trong số 0,50 g đã thoát ra, và còn 390 mg nữa.

| Nước | Điểm giữa, s | Độ dốc, mg/s | Còn sẽ mất, mg | Độ dốc chia cho phần còn sẽ mất, 1/s |
| --- | --- | --- | --- | --- |
| 10 °C | 20 | 4,75 | 380 | 0,013 |
| 10 °C | 60 | 3,25 | 230 | 0,014 |
| 10 °C | 120 | 1,25 | 100 | 0,013 |
| 22 °C | 10 | 9,5 | 390 | 0,024 |
| 22 °C | 30 | 6,5 | 230 | 0,028 |
| 22 °C | 50 | 3,0 | 150 | 0,020 |
| 34 °C | 5 | 20 | 400 | 0,050 |
| 34 °C | 15 | 12 | 240 | 0,050 |
| 34 °C | 30 | 6,0 | 130 | 0,046 |

Trước hết hãy nhìn cột thứ ba. Trong mỗi lần làm, độ dốc giảm còn một phần ba hoặc ít hơn. Rồi hãy nhìn cột cuối. Trong một lần làm, các giá trị có tản mát, nhưng không đi xuống theo độ dốc. Từ nhiệt độ này sang nhiệt độ sau, chúng tăng khoảng gấp đôi. Đơn vị của cột này là "trên giây": ở 22 °C, mỗi giây có khoảng 2,4 phần trăm lượng khí còn sẽ mất thoát ra. Lần làm lạnh và lần làm ấm khác nhau 3,7 lần. Chương trình đã đặt vào 4.

::: pitfall pit:slo-first-slope (Không ai đo được độ dốc lúc bắt đầu)
Độ dốc lấy từ các số đo ở 0 và 20 giây thuộc về điểm giữa, tức là 10 giây. Lúc ấy một phần khí đã thoát ra rồi, nên độ dốc thật lúc bắt đầu còn lớn hơn: 12,5 mg/s trong chương trình của chúng tôi, trong khi các số đo cho 9,5 mg/s. Vì vậy bạn chia cho phần còn lại *tại điểm giữa*, chứ không chia cho toàn bộ lượng mất.
:::

## Hai ý tưởng, một cột số {#sec:slo-tablet-ideas}

Cột cuối có buộc phải không đổi không? Hoàn toàn không. Viên thuốc là chất rắn, và có lẽ chỉ bề mặt của nó sủi. Khi đó ta được một kết quả khác.

::: derivation der:slo-tablet-ball (Một viên bi tan từ bề mặt) {lean="none: một phép chia hai luỹ thừa"}
Hãy nghĩ đến một viên bi có bán kính $r$. Khối lượng của nó tỉ lệ với $r^3$, và diện tích bề mặt tỉ lệ với $r^2$. Nếu độ dốc tỉ lệ với bề mặt, và phần khối lượng còn lại là $x$, thì $r$ đã co lại $x^{1/3}$ lần và bề mặt $x^{2/3}$ lần. Độ dốc chia cho phần còn lại tỉ lệ với
$$ \frac{x^{2/3}}{x} = x^{-1/3}. $$ {#eq:slo-tablet-ball}
:::

Với $x = 1/2$, số này là 1,26, và với $x = 1/4$, nó là 1,59. Vậy với một viên bi, cột cuối *tăng lên* trong khi viên bi biến mất. Nếu tốc độ mất tỉ lệ với phần còn lại, cột ấy đứng yên. @fig:slo-tablet-two-ideas vẽ cả hai, cùng với lần làm ở nhiệt độ phòng.

::: figure fig:slo-tablet-two-ideas {fig=f1-04-tablet-two-ideas width=0.85}
Độ dốc chia cho phần còn lại, theo hai ý tưởng và theo lần làm mô phỏng ở 22 °C. Các thanh đứng cho biết sai số với $\sigma$ = 0,007 g, của độ dốc và của giá trị cuối gộp lại. Lần làm đi từ trái sang phải.
:::

Một lần làm có phân xử được không? Lấy $\sigma = \qty{0.007}{g}$, đã gồm cả việc làm tròn của màn hình. Theo @eq:slo-noise, độ dốc từ hai số đo cách nhau 20 giây có sai số 0,5 mg/s. Lúc đầu, đó là 5 phần trăm của độ dốc. Khi chỉ còn một phần mười lượng khí, đó là 40 phần trăm. Vậy các thanh sai số dài ra đúng ở chỗ hai ý tưởng tách xa nhau.

Trong @fig:slo-tablet-two-ideas, các điểm sau khi đã mất một nửa vẫn nằm gần đường nằm ngang hơn. Phải thế thôi, vì chương trình không biết gì về viên bi. Nhưng mọi điểm đều dùng chung một giá trị cuối. Giả sử bạn dừng phim quá sớm, và giá trị cuối nhỏ đi 0,02 g. Điểm sau cùng còn 0,05 g sẽ mất. Nếu thay bằng 0,03 g, thương tăng từ 0,03 lên 0,05 trên giây, và điểm ấy nằm đúng trên đường cong của viên bi. Nước bay hơi thì làm giá trị cuối quá lớn và đẩy điểm về phía ngược lại. Vậy một lần làm cho bạn một gợi ý, và chỗ yếu của nó là giá trị cuối. Ba lần làm ở cùng một nhiệt độ cho bạn biết nhiều hơn, và bạn có thể làm chúng vào một ngày khác với những viên mới.

Mà viên thuốc của bạn cũng không phải viên bi. Nó là một cái đĩa dẹt, mặt sần, và tự vỡ ra. Chúng tôi không biết cột cuối của bạn sẽ ra sao, và chúng tôi rất muốn biết.

## Những gì làm lệch kết quả {#sec:slo-tablet-errors}

- **Khí ở lại trong nước.** Một lít nước ở 25 °C giữ được 0,034 mol $\ce{CO2}$ khi khí phía trên là khí tinh khiết ở 1 bar [@wagman1968]. Với 100 mL, đó là 0,15 g, một phần tư của 0,57 g tính từ nhãn. Nước lạnh hơn thì giữ nhiều hơn. Vì thế lần làm lạnh có thể kết thúc với lượng mất nhỏ hơn, dù lượng khí sinh ra vẫn bằng nhau.
- **Khí ở lại trong cốc.** Carbon dioxide nặng hơn không khí. Khi nó lấp đầy 0,1 L phía trên mặt nước, cân chỉ thấy phần không khí bị nó đẩy ra. Lượng mất vì thế nhỏ đi 0,06 g, và một phần của độ dốc đầu tiên bị che mất. Sau khi bạn quạt tấm bìa, con số giảm khoảng chừng ấy. Cốc có thành thấp hơn thì sai số này nhỏ hơn, nhưng nhiều giọt bắn ra hơn.
- **Những giọt bắn ra ngoài.** Chúng mang nước đi, và lượng mất trông có vẻ quá lớn. Hãy tìm những chỗ ướt bên cạnh đĩa.
- **Nước ấm lên hoặc nguội đi.** Trong khi viên thuốc sủi, cốc nước tiến dần về nhiệt độ phòng. Vì thế bạn đọc nhiệt kế hai lần.
- **Một cái tên cho độ dốc.** Cân thấy khí rời khỏi cốc, chứ không thấy ion hydrogen gặp ion hydrogen carbonate. Bước chậm có thể là nước ngấm vào viên thuốc, hay bọt khí phải hình thành. Độ dốc cho biết cả dây chuyền chạy nhanh đến đâu. Nó không cho biết mắt xích nào chậm.

## Không thành công?

Đây là những nguyên nhân chúng tôi nghĩ có thể xảy ra. Chưa có bạn đọc nào gửi kết quả về.

- **Con số nhảy lên nhảy xuống.** Bọt khí làm rung cốc. Hãy lấy giá trị ở giữa trong mỗi giây, hoặc lấy độ dốc trên một khoảng thời gian dài hơn.
- **Cân tự tắt.** Một số cân làm thế để đỡ tốn pin khi con số không đổi một lúc. Hãy xem trong sách hướng dẫn cách tắt chức năng này.
- **Con số giảm khi viên thuốc còn chưa vào nước.** Có gì đó chạm vào đĩa, hoặc có gió. Hãy đóng cửa sổ và chờ cho màn hình đứng yên.
- **Viên thuốc nổi lên và một mặt vẫn khô.** Đừng chạm vào, và hãy ghi lại. Nhấn nó xuống là đè lên cân.

## Thay đổi một điều

Bài nào sau đây cũng cần viên mới, nên hãy để sang ngày khác, và mỗi ngày vẫn không quá ba viên.

- Bẻ một viên thành bốn mảnh và dùng nước bằng nhiệt độ phòng. Độ dốc nào thay đổi, độ dốc đầu tiên hay độ dốc ở chỗ một nửa? Hãy vẽ dự đoán của bạn trước khi làm.
- Lấy 50 mL nước thay cho 100 mL. Đến cuối, có nhiều khí thoát ra hơn không? Lượng khí ở lại trong nước cho phép bạn dự đoán điều gì?
- Làm ba lần ở cùng một nhiệt độ rồi vẽ cột cuối như trong @fig:slo-tablet-two-ideas. Các điểm của bạn chọn đường nào trong hai đường?
