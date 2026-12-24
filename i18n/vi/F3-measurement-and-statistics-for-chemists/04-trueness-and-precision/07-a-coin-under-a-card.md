---
title: Đồng xu dưới tấm bìa
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/07-a-coin-under-a-card.md
source_hash: 8c5b2529
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lên kế hoạch cho bài thực hành này trên giấy. Chưa ai làm nó, và các số in ở đây là số mô phỏng.

## Câu hỏi

Bạn có tìm được khối lượng của một đồng xu mà bạn không nhìn thấy không, trên một cái cân có số không bị sai, và không có khối lượng nào đã biết? @eq:tru-hidden-offset nói là được. Còn nếu ngoài ra cái cân lại có hệ số bị sai nữa thì làm sao bạn nhận ra?

Hãy viết dự đoán của bạn trước khi bắt đầu: khối lượng bị giấu mà tôi tính ra sẽ cách khối lượng thật không quá ______ g, vì ______.

::: lab lab:tru-hidden-coin (Đồng xu dưới tấm bìa) {kind=home kit=kitchen,pharmacy,measuring materials="coin 10 pieces, water, syringe 1 piece, safety-glasses 2 pieces"}

Bạn cần hai người và khoảng 40 phút. Một người giấu, người kia tính.

::: safety

Hãy đọc phần này trước. Ở đây không có gì độc, nhưng các vật nhỏ và nước thì cần cẩn thận.

- **Mặc gì:** trong phần hai, cả hai người đều đeo kính bảo hộ, vì ống tiêm bị đẩy mạnh thì nước bắn ra, và lúc bạn đẩy không khí ra thì đầu ống chĩa lên trên.
- **Các đồng xu:** không bao giờ cho đồng xu vào miệng, và để nó xa trẻ nhỏ, vì trẻ có thể bị hóc. Đếm số đồng xu trước và sau bài thực hành. Xong việc thì rửa tay, vì đồng xu đã qua tay nhiều người.
- **Cái cân:** dùng cân chạy bằng pin. Nước và ổ điện phải ở xa nhau, nên không dùng cân có dây cắm điện. Lau ngay các giọt nước trên cân và trên sàn, vì sàn ướt thì trơn.
- **Pin:** cân nhỏ thường có pin cúc áo. Một viên pin mắc trong họng trẻ nhỏ gây tổn thương nặng trong vòng hai giờ [@poisoncontrolbattery2026]. Vì vậy nắp pin luôn đóng kín, và sau bài thực hành, cân được cất ở nơi trẻ nhỏ không với tới.
- **Ống tiêm:** dùng ống mới mua ở hiệu thuốc, chưa bao giờ gắn kim. Cái nắp nhỏ của nó cũng phải để xa trẻ nhỏ. Sau bài thực hành, viết chữ "thí nghiệm" lên ống tiêm, và không bao giờ dùng nó để cho uống thuốc hay cho ăn.
- **Đổ bỏ:** nước thì đổ vào bồn rửa. Không ai uống nước ấy, vì nó đã đi qua ống tiêm thí nghiệm. Rửa cốc bằng xà phòng. Mọi đồng xu trở lại ví.
- **Nếu có chuyện không ổn:** khi có người bị hóc, hoặc đã nuốt phải đồng xu hay pin, hãy gọi ngay số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Không làm cho người ấy nôn. Ghi số cấp cứu vào đây trước khi bắt đầu: ______

:::

**Trên bàn.** Một cái cân nhà bếp có bước 1 g hoặc tốt hơn là 0,1 g. Một tấm bìa cứng, nhỏ hơn đĩa cân một chút. Một đồng xu, hoặc ba đồng nếu cân của bạn có bước 1 g. Cho câu hỏi 4 của phần phân tích, bạn cần mười đồng xu cùng loại. Hai vật nặng từ 50 đến 300 g và đứng vững, chẳng hạn một cái cốc và một cái hộp nhỏ.

**Phần một, đồng xu bị giấu.** @fig:tru-lab-pan cho xem ba lần cân.

1. Người thứ nhất đặt tấm bìa lên đĩa cân, bật cân và đợi đến khi nó hiện số không. Bây giờ người ấy đặt đồng xu xuống dưới tấm bìa và lấy tay che số hiện. Người thứ hai nhìn đi chỗ khác cho đến khi bàn tay đã che.
2. Người thứ hai đặt cái cốc lên tấm bìa. Bàn tay bỏ ra, và cả hai ghi số hiện $R_1$. Bàn tay che lại trước khi nhấc cốc, vì cân không có cốc thì để lộ bí mật.
3. Làm như thế với cái hộp, được $R_2$, rồi với cả cốc và hộp, được $R_{12}$.
4. Người thứ hai tính $R_1 + R_2 - R_{12}$ và nói to một con số. Lúc ấy đồng xu mới được lấy ra.
5. Đưa cân về số không, cân riêng đồng xu và ghi kết quả.

::: figure fig:tru-lab-pan {fig=f3-04-lab-pan width=1}
Ba lần cân của phần một. Lần nào đồng xu cũng nằm dưới tấm bìa. Các số hiện là số mô phỏng cho một cái cân có bước 0,1 g.
:::

Nếu cân tự tắt giữa chừng, hãy làm lại từ đầu. Khi bật lại, nó coi đồng xu là một phần của số không mới, và không còn gì để tìm nữa.

Hãy làm phần một ba lần và đổi vai cho nhau.

**Phần hai, hệ số.** Lấy tấm bìa và đồng xu ra. Đeo kính bảo hộ, đặt một cái cốc rỗng lên đĩa cân rồi bấm về số không. Hút ống tiêm đến 10 mL, không để có không khí, rồi bơm hết vào cốc. Đọc số hiện sau 10 mL, sau 20 mL và sau 50 mL.

:::

## Bạn thấy gì, đám đông làm gì, kí hiệu nói gì

**Bạn thấy:** ba số hiện không cộng khớp với nhau. Tổng của hai số đầu lớn hơn số thứ ba.

**Đám đông:** hãy nghĩ đến mọi số đọc mà cái cân này có thể cho với cái cốc. Đồng xu đã dời cả đám đông sang phải mà không làm nó rộng ra. Vì thế các số đọc của cái cốc trông vẫn bình thường, và chỉ có tổng là làm lộ đồng xu.

**Kí hiệu:** với hệ số bị sai $c$ và số không bị sai $z$, số hiện là $R = c\,m + z$. Trong $R_1 + R_2 - R_{12}$, mọi thứ có $c$ đều triệt tiêu, còn $z$ ở lại. Vậy phần một mù trước $c$, và vì thế mới có phần hai.

## Phân tích

Ta nói trước xem phần một có thể tốt đến đâu. Số hiện có bước 0,1 g làm tròn mỗi số đọc, và làm tròn như thế có độ lệch chuẩn $0{,}1/\sqrt{12} = 0{,}03$ g. Ba số hiện đi vào khối lượng bị giấu và một số đi vào lần cân trực tiếp. Vậy hai kết quả thường khác nhau khoảng
$$ \sqrt{4} \times \qty{0.03}{g} = \qty{0.06}{g}, $$ {#eq:tru-lab-foretold}
và với bước 1 g thì khoảng 0,6 g. Đó là trường hợp tốt nhất, khi cái cân không làm gì tệ hơn việc làm tròn.

1. **Đồng xu.** Lập một bảng với ba vòng của bạn: khối lượng bị giấu, khối lượng cân trực tiếp, hiệu. Các hiệu có nhỏ như đã nói trước không? Chúng có đủ cả hai dấu không?
2. **Số không.** Bây giờ hãy tính $R_1 + R_2 - R_{12}$ cho cân của bạn khi *không có* đồng xu. Đó là phép thử cho một cái cân chưa quen, và bạn không cần khối lượng nào đã biết.
3. **Hệ số.** Trong không khí, 10 mL nước ở 20 °C cho số hiện 9,97 g trên một cái cân tốt, như @eq:tru-air nói. Hãy vẽ ba số hiện của bạn theo 9,97; 19,94 và 49,86 g. Lần nào cũng lệch như nhau, hay lệch nhiều hơn khi khối lượng tăng? So với @fig:tru-offset-or-factor và với lần chạy mô phỏng của chúng tôi ở @fig:tru-known-volume-check.
4. **Ai sai?** Nếu độ lệch tăng theo khối lượng, có thể là do cái cân, mà cũng có thể là do các vạch của ống tiêm. Phép thử thứ hai nào phân biệt được hai cái ấy?

::: figure fig:tru-known-volume-check {fig=f3-04-known-volume-check width=0.8}
Phần hai mô phỏng với 10, 20 và 50 mL, cho một cái cân hiện dư 1,5 phần trăm (đường đứt nét). Các thanh là phần do bàn tay cầm ống tiêm thêm vào. Ở 10 mL, độ chệch chỉ lớn hơn thanh của nó một chút.
:::

| | Mô phỏng | Của bạn |
| ----------------------- | ------- | ------- |
| $R_1$, cốc, g | 212,6 | |
| $R_2$, hộp, g | 95,1 | |
| $R_{12}$, cả hai, g | 300,3 | |
| Khối lượng bị giấu, g | 7,4 | |
| Riêng đồng xu, g | 7,5 | |
| Số hiện sau 10, 20 và 50 mL, g | 10,1; 20,3; 50,7 | |

Cho câu hỏi 4, bạn có thể dùng các đồng xu một lần nữa. Ở một nước dùng đồng euro, mười đồng xu một euro có khối lượng khoảng 75,2 g (@sec:what-repeating-cannot-do). Lần này cái cân gặp các đồng xu mà không có ống tiêm. Nếu ở đó nó cũng hiện dư 1,5 phần trăm, thì thủ phạm là cái cân (@fig:tru-lab-two-suspects).

::: figure fig:tru-lab-two-suspects {fig=f3-04-lab-two-suspects width=1}
Hai phép thử cho một cái cân. Trong phép thử thứ nhất, cả ống tiêm lẫn cái cân đều có phần, còn trong phép thử thứ hai chỉ có cái cân. Lỗi nào hiện ra ở cả hai thì thuộc về cái cân. Các số hiện là số mô phỏng cho một cái cân hiện dư 1,5 phần trăm.
:::

## Không thành công?

Đây là những nguyên nhân mà chúng tôi dự đoán, vì chưa ai gửi cho chúng tôi kết quả nào.

- **Khối lượng bị giấu ra bằng không.** Đồng xu đã nằm đó khi cân đặt số không của mình.
- **Nó lệch đến mấy gam.** Có gì đó chạm vào tấm bìa, hoặc cái hộp nằm một phần trên vành. Hãy nhìn xem tấm bìa có võng xuống và chạm vào cân ở bên cạnh đĩa không.
- **Số hiện bò dần.** Cân đang ấm lên, hoặc nó chạy theo số không của chính nó. Hãy bật cân năm phút trước khi bắt đầu, và đọc ngay sau khi đặt vật xuống.
- **Ba vòng không khớp nhau.** Trước hết hãy cân cái cốc ba lần và nhìn độ phân tán. Độ chệch nhỏ hơn mức ấy thì một vòng không cho thấy được.

## Thay đổi một điều

- Hãy cân theo thứ tự cốc, cả hai, hộp, cốc. Lần cuối có đó là vì độ trôi. Bạn làm gì với hai giá trị của cái cốc?
- Đặt đồng xu vào cái cốc khô và rỗng, không đặt dưới tấm bìa. Hãy nói trước xem bây giờ $R_1 + R_2 - R_{12}$ cho bao nhiêu.
- Dùng ba vật thay cho hai: $R_1 + R_2 + R_3 - R_{123}$. Trong đó có bao nhiêu đồng xu?
