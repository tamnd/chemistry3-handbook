---
title: Phần đầu và phần cuối
source: content/F2-laboratory-practice-and-safety/08-liquids-from-liquids/09-the-first-part-and-the-last.md
source_hash: a4c8b1e4
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chỉ dành cho phòng thí nghiệm của trường phổ thông hoặc đại học.** Ở đây thuỷ tinh nóng, hơi nước và nước đang chảy đứng sát nhau. Bộ chưng cất do một người đã qua đào tạo lắp, và người ấy trông nó từ giọt đầu đến giọt cuối. Trang này cho bạn biết thí nghiệm cho thấy điều gì, và làm gì với các con số của nó. Quy trình làm việc và kế hoạch an toàn là do phòng thí nghiệm của bạn đưa ra. Các nhiệt độ dưới đây là mô phỏng: chương trình trong `data/F2/salt-water-still/` làm ra chúng, và không ai đun một bình nào như thế cả. Chưa có người nào làm thử trang này.

::: lab lab:dis-coloured-water (Phần đầu và phần cuối) {kind=supervised level=upper data=salt-water-still}

**Thí nghiệm cho thấy điều gì.** Người ta chưng cất nước muối có phẩm màu xanh. Có hai nhiệt kế để đọc, một cái ở trong chất lỏng và một cái ở nhánh bên (@sec:dis-thermometer). Ba bình hứng nhận phần đầu, phần giữa và phần cuối. Sau đó các phần được kiểm tra, trước hết bằng mắt, rồi bằng một thứ nhìn tinh hơn mắt.

**Ý tưởng.** Muối và phẩm màu không sôi, nên chưng cất một lần là đủ. Nếu phần cất không tinh khiết thì đã có thứ gì đó *mang* muối sang, và chuyện ấy không liên quan đến điểm sôi. Một giọt dung dịch silver nitrate cho thấy điều đó. Ion silver và ion chloride tạo thành một chất rắn trắng hầu như không tan, nên chỉ một vết muối cũng làm giọt nước đục đi.

::: safety {ghs=GHS03,GHS05,GHS09}

<!-- chb:allow W002, W006 the fixed wording of the law -->
- **Silver nitrate,** ở dạng rắn. Nguy hiểm. Có thể làm lửa mạnh hơn; chất oxi hoá (H272). Gây bỏng da nghiêm trọng và hỏng mắt (H314). "Rất độc đối với sinh vật thuỷ sinh với ảnh hưởng kéo dài" (H410) [@pubchem2026]. Dung dịch loãng dùng cho phép thử có nhãn riêng, và phải theo nhãn ấy. Nó để lại vết sẫm trên da và trên vải. Chỉ người đã qua đào tạo nhỏ nó, có găng tay và kính bảo hộ.
- **Nhiệt:** bình cầu, đầu chưng cất và bể làm bỏng da, và một lúc sau khi xong việc vẫn còn như thế. Hơi nước làm bỏng nặng hơn nước ở cùng nhiệt độ, vì nó toả nhiệt khi hoá lỏng trên da.
- **Áp suất:** bộ chưng cất có một đầu hở trong suốt thời gian làm (@sec:dis-never-closed).
- **Không bao giờ cạn:** nhiệt được lấy đi khi trong bình vẫn còn chất lỏng (@sec:dis-never-dry).
- **Đeo:** kính bảo hộ và áo choàng, cho tất cả những người đứng gần.
- **Dính vào mắt hoặc vào da:** rửa ngay dưới vòi nước chảy với thật nhiều nước, gọi số cấp cứu hoặc trung tâm chống độc trong lúc đang rửa, và không ngừng rửa cho đến khi họ bảo ngừng. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113.
- **Đổ bỏ:** thứ gì có bạc thì cho vào thùng đựng chất thải bạc, không bao giờ đổ vào bồn rửa. Phần còn lại đi đâu là do phòng thí nghiệm quy định. Không ai uống phần cất, vì đồ thuỷ tinh ấy trước đây đã đựng những thứ khác.

:::

**Các con số mô phỏng.** Lúc đầu trong bình cầu có 200,0 g, trong đó 10,0 g là muối.

| Trong các bình hứng, g | Trong chất lỏng, °C | Ở nhánh bên, °C |
| --- | --- | --- |
| giọt đầu tiên | 100,9 | 100,1 |
| 20 | 101,0 | 100,0 |
| 40 | 101,1 | 100,0 |
| 60 | 101,2 | 99,9 |
| 80 | 101,5 | 100,0 |
| 100 | 101,9 | 100,0 |
| 120 | 102,4 | 100,0 |
| 140 | 103,3 | 100,0 |

| Phần | Từ, đến | Nhìn bằng mắt | Với silver nitrate |
| --- | --- | --- | --- |
| A | 0 đến 20 g | trong | đục |
| B | 20 đến 80 g | trong | trong |
| C | 80 đến 140 g | trong | trong |
| bình cầu, một giọt, pha loãng | | xanh nhạt | trắng đặc |

**Việc của bạn.**

1. Hãy vẽ cả hai nhiệt độ theo số gam đã hứng được. Đường nào cho bạn biết cái gì đi sang, và đường nào cho biết cái gì ở lại?
2. Lúc đầu, trong 100 g chất lỏng có bao nhiêu muối? Còn sau khi 140 g đã đi sang thì có bao nhiêu?
3. 100 g nước ở 100 °C giữ được 39 g muối [@seidell1919]. Khi trong các bình hứng có bao nhiêu gam thì những hạt đầu tiên tách ra trong bình cầu? Vì sao người đã qua đào tạo dừng lại từ trước đó rất lâu?
4. Nhìn bằng mắt thì cả ba phần đều trong. Silver nitrate nói gì, và điều ấy có thể từ đâu mà ra?
5. Giả sử một giọt 0,05 g đã bắn từ bình đang sôi sang A. Trong đó có bao nhiêu muối, và màu xanh ở A loãng hơn trong bình cầu bao nhiêu lần?
6. Làm sao bạn tìm ra được đó là do một giọt bắn, hay do một bình hứng chưa sạch?

:::

## So sánh

Hãy tự làm trước đã.

- **Hai nhiệt kế.** @fig:dis-lab-coloured-water có hai đường. Nhiệt độ ở nhánh bên chỉ lệch khỏi 100,0 °C nhiều nhất 0,1 °C, từ giọt đầu đến giọt cuối, vì thứ hoá lỏng ở đó là nước. Nhiệt độ trong bình thì tăng, và tăng càng lúc càng nhanh, vì vẫn chừng ấy muối nằm trong nước càng lúc càng ít.
- **Nước muối.** Lúc đầu có 10,0 g trong 200 g, tức là 5,0 g trong 100 g. Lúc cuối còn 60 g, vẫn với 10,0 g muối ấy: 16,7 g trong 100 g.
- **Những hạt đầu tiên.** 10,0 g muối cần $10{,}0/0{,}39 = \qty{25.6}{g}$ nước. Lúc đầu có 190 g, nên 164 g được phép đi sang. Nhưng một lớp muối ướt trên thuỷ tinh nóng thì nổ lách tách và bắn ra, và sau đó là một cái bình cạn. Người ta dừng ở 140 g, trước những hạt đầu tiên 24 g, và trong bình vẫn còn 50 g nước.

::: figure fig:dis-lab-coloured-water {fig=f2-08-lab-coloured-water width=0.85}
Lần chưng cất mô phỏng. Các điểm ở trên là chất lỏng trong bình cầu, các điểm ở dưới là hơi ở nhánh bên. Đường đứt cho biết những hạt muối đầu tiên sẽ tách ra ở đâu.
:::

- **Phần A.** Trong đó có chloride, còn trong B và C thì không có đến mức phép thử thấy được. Vậy nó không phải do việc sôi, nếu không thì cả ba phần đều có. Hoặc lúc đầu bình cầu đã bắn một lần, hoặc bình hứng A đã được tráng bằng nước vòi, mà nước vòi cũng có chloride.
- **Một giọt.** 0,05 g chất lỏng chứa 2,5 mg muối. Trong 20 g thì đó là 0,13 g muối trong một kilôgam, và phép thử thấy ngay. Màu xanh thì loãng đi 400 lần. Mắt không thấy màu xanh, và mắt không có lỗi. Chỉ là đã dùng nhầm dụng cụ.
- **Giọt bắn hay bình bẩn?** Hãy hỏi bằng một mẫu trắng. Có người tráng bình hứng đúng như lần trước, không chưng cất gì cả, rồi nhỏ cùng giọt thuốc thử ấy vào nước tráng cuối cùng. Nếu nó đục thì là do bình hứng. Nếu nó vẫn trong thì là do bình cầu, và lần sau người ta đổ vào bình ít hơn và đun sôi với đá bọt hoặc có máy khuấy.

**Bạn kết luận được gì?** "Trong" là một từ nói về con mắt, còn "tinh khiết" là một từ nói về một chất. Giữa hai từ ấy là một hệ số mà bạn tính được, ở đây là vài trăm.

**Thay đổi một điều.** Có người quên đổi bình hứng, và hứng A, B, C chung vào một bình. Bây giờ muối của giọt bắn loãng đến đâu, và bạn còn tìm ra được nó từ đâu đến không?
