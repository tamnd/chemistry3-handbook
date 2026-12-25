---
title: Một biểu đồ cho tất cả
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/06-one-chart-for-all.md
source_hash: cacf40db
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn có bốn con số cho cùng một không khí: nhiệt độ, độ ẩm tương đối, số gam nước cho mỗi kilôgam, và điểm sương. Biết hai số thì ra hai số còn lại, miễn là một trong hai số là nhiệt độ hoặc số phần trăm. Chỉ biết số gam và điểm sương thì không giúp gì: chúng nói cùng một điều hai lần. Các kĩ sư làm phép tính này nhiều đến nỗi họ vẽ nó ra một lần cho xong. Bản vẽ chỉ cần một trang giấy, và bạn đọc nó bằng hai ngón tay.

## Vẽ biểu đồ trong bốn bước {#sec:vap-chart-steps}

::: figure fig:vap-chart-in-four-steps {fig=t1-06-chart-in-four-steps width=1}
Biểu đồ lớn dần. Trước hết là hai trục, rồi đường 100 phần trăm, rồi các đường em của nó, rồi một điểm.
:::

1. **Hai trục.** Sang phải là nhiệt độ của không khí, lên trên là dung ẩm $\omega$. Mỗi trạng thái của không khí ẩm là một điểm.
2. **Đường 100 phần trăm.** Với mỗi nhiệt độ, tính $\omega$ khi $p_\mathrm{w} = p^*$. Kết quả là 3,8 g/kg ở 0 °C; 7,6 ở 10; 14,7 ở 20 và 27,2 ở 30. Phía trên đường này không có không khí trong. Ở đó phần nước dư là sương hoặc giọt.
3. **Các đường khác.** Với 50 phần trăm thì cũng làm như thế với một nửa $p^*$, và cứ vậy tiếp. Các đường này đi lên giống đường thứ nhất và nằm bên dưới nó.
4. **Một điểm.** 25 °C và 60 phần trăm: từ 25 °C đi lên cho đến khi nằm giữa đường 50 và đường 70 phần trăm. Trên trục bạn đọc được 11,9 g/kg.

Biểu đồ này vẽ cho một áp suất toàn phần, ở đây là 101,3 kPa. Ở Thành phố Mexico, cao 2240 m, bạn cần một trang khác.

::: figure fig:vap-moist-air-chart {fig=t1-06-moist-air-chart width=1}
Biểu đồ không khí ẩm ở 101,3 kPa, tính bằng @eq:vap-humidity-ratio và áp suất hơi của [@iapws2012]. Trên đó có ngày hè, phòng tắm sau khi tắm và đường phố mùa đông của @fig:vap-grams-in-a-room.
:::

Còn điểm sương thì sao? Đặt ngón tay lên trạng thái của bạn rồi đi sang *trái*, giữ nguyên độ cao, cho đến khi chạm đường 100 phần trăm. Ngay bên dưới ngón tay là điểm sương. Với ngày hè, đó là 16,7 °C. Bạn vừa giải @eq:vap-dew-point bằng một ngón tay.

## Bốn con đường {#sec:vap-four-roads}

Mỗi việc người ta làm với không khí là một con đường trên biểu đồ này (@fig:vap-roads-on-the-chart).

- *Làm ấm* là đi sang phải. Nước giữ nguyên, nên độ cao giữ nguyên. Các đường phần trăm tụt dần xuống dưới ngón tay bạn.
- *Làm lạnh* là đi sang trái. Khi chạm đường 100 phần trăm, bạn rẽ và trượt xuống dọc theo nó. Độ cao mất đi chính là phần nước nhỏ giọt.
- *Làm khô* là đi xuống, nếu có người giữ cho nhiệt độ không đổi. Một lớp hạt hút ẩm giữ nước lại theo cách này. Nếu không làm lạnh thì con đường còn đi chếch sang phải, vì nước trả lại nhiệt khi bị các hạt giữ lại. Cứ lấy đi một gam nước từ một kilôgam không khí khô thì ấm lên khoảng 2,5 độ hoặc hơn.
- *Làm ẩm* bằng hơi nước là đi lên. Nếu bạn phun *nước* lạnh vào không khí thì con đường đi lên và chếch sang trái, vì nước lấy nhiệt của không khí khi bay hơi. Vì thế chiếc khăn ướt có gió thổi qua thì mát.

::: figure fig:vap-roads-on-the-chart {fig=t1-06-roads-on-the-chart width=1}
Làm ấm, làm lạnh, làm khô và làm ẩm là bốn con đường. Chỉ con đường làm lạnh có một chỗ gấp khúc. Đó là điểm sương.
:::

Dàn lạnh của @ex:vap-cold-coil bây giờ là một nét vẽ có một chỗ gấp khúc: từ 30 °C sang trái đến 23,9 °C, xuống dọc theo đường cong đến 10 °C, rồi sang phải đến 22 °C. Không cần tính gì cũng thấy là có nước chảy ra.

::: figure fig:vap-walk-on-the-chart {fig=t1-06-walk-on-the-chart width=1 interactive=vap-walk}
Chọn trạng thái của không khí bằng hai thanh trượt đầu, và bằng thanh thứ ba chọn nhiệt độ mà bạn muốn đưa nó tới. Điểm sẽ đi dọc con đường của nó, và hình cho biết mỗi kilôgam không khí khô mất bao nhiêu nước.
:::

::: example ex:vap-chart-shower (Phòng tắm sau khi tắm)
*Câu hỏi.* Phòng tắm có 25 °C và 95 phần trăm. Mặt trong của cửa sổ có 12 °C. Nó có bị ướt không? Và nó có thể lấy bao nhiêu nước từ mỗi kilôgam không khí khô đi qua?

*Trên biểu đồ:* trạng thái này nằm ở 19,0 g/kg. Đi sang trái: đến 24 °C thì gặp đường 100 phần trăm. Cửa sổ có 12 °C, nên nó ướt ngay. Không khí lạnh xuống 12 °C ở mặt kính thì chỉ còn giữ 8,7 g/kg.

*Câu trả lời:* $19{,}0 - 8{,}7 = 10{,}3$ g cho mỗi kilôgam không khí khô.

*Nhìn lại.* Hãy so với việc mở cửa sổ. Nếu không khí này đi ra và không khí mùa đông có 3,0 g/kg đi vào, thì mỗi kilôgam mang đi 16 g, và khung cửa sổ vẫn khô.
:::

## Nơi biểu đồ ra đời {#sec:vap-history}

Năm 1902, một nhà in ở Brooklyn gặp chuyện khó. Họ in nhiều màu, mỗi màu một lần chạy qua máy. Giữa hai lần chạy, thời tiết thay đổi, giấy hút nước hoặc nhả nước rồi co giãn. Màu thứ hai không còn khớp với màu thứ nhất. Người ta nhờ một kĩ sư trẻ, Willis Carrier, giữ cho độ ẩm trong các phòng như nhau cả mùa hè lẫn mùa đông. Ông làm được bằng dàn lạnh đặt trong dòng không khí [@energyairconditioning2026; @wikipediacarrier2026].

::: figure fig:vap-history-carrier {fig=t1-06-history-carrier width=1}
Vì sao thợ in cần không khí khô và lúc nào cũng như nhau. Giữa hai lần chạy, tờ giấy đã giãn ra, và màu thứ hai nằm lệch bên cạnh màu thứ nhất. Trong hình, độ giãn được vẽ quá lên rất nhiều.
:::

Chín năm sau, ông đọc một bài báo trước các kĩ sư của nước mình, có các công thức cho không khí ẩm và các biểu đồ để tra. Ông kể ra những ngành nghề mà độ ẩm là chuyện quan trọng, và "in thạch bản" có trong danh sách ấy [@carrier1911]. Ngày nay người ta biết đến cái máy này nhờ những căn phòng mát. Lúc đầu, việc của nó là giữ cho giấy khỏi giãn.

::: figure fig:vap-check-road {fig=t1-06-check-road width=1}
Cho câu 1 dưới đây. Ba con đường trên biểu đồ.
:::

::: check chk:vap-chart
1. Hãy gọi tên ba con đường trong @fig:vap-check-road. Trên con đường nào có nước nhỏ giọt?
2. Hai căn phòng có cùng điểm sương, và một phòng ấm hơn. Hai điểm của chúng nằm thế nào trên biểu đồ?
3. Không khí 20 °C và 50 phần trăm được làm ấm lên 35 °C. Hãy đọc hoặc tính độ ẩm tương đối mới.
4. Một trạng thái có thể nằm phía trên đường 100 phần trăm không? Ở đó bạn sẽ thấy gì?
:::
