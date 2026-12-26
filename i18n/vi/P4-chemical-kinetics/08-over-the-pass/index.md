---
title: Qua đèo
source: content/P4-chemical-kinetics/08-over-the-pass/index.md
source_hash: fb53cb7d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một tấm bản đồ của mấy ngọn núi. Những đường mảnh nối các nơi có cùng độ cao. Bên trái có một thung lũng, bên phải có một thung lũng, và một sống núi dài đứng chắn ở giữa. Bạn sẽ đi qua ở đâu?

Không ai trèo qua đỉnh núi khi không có lí do. Bạn nhìn dọc theo sống núi và tìm nơi nó thấp nhất. Ở đó có một con đường đi lên từ thung lũng bên trái rồi đi xuống thung lũng bên phải. Người sống ở miền núi có một từ cho nơi này. Họ gọi nó là đèo.

::: figure fig:pas-opening-map-of-a-pass {fig=p4-08-opening-map-of-a-pass width=1}
Bản đồ của hai thung lũng và một sống núi. Những đường mảnh nối các nơi có cùng độ cao, và các con số tính bằng mét. Đường đậm là con đường dễ nhất từ thung lũng bên trái sang thung lũng bên phải. Tự đặt ra.
:::

Bây giờ là một câu hỏi khó hơn. Trong thung lũng bên trái có một nghìn người đi lang thang. Họ không có bản đồ và không có kế hoạch. Mỗi người lúc đi chỗ này, lúc đi chỗ kia, và ít ai trèo lên cao. Trong một giờ tới, bao nhiêu người sang được thung lũng bên phải?

Bạn có thể đi theo từng người trong một nghìn người ấy. Nhưng còn cách thứ hai, đỡ tốn công hơn nhiều. Hãy lên đèo và ngồi xuống đó. Đếm xem có bao nhiêu người đang đứng trên đoạn đường ngắn và phẳng ở chỗ cao nhất, và xem họ rời nó nhanh đến đâu. Bạn chỉ cần có thế. Mỗi người đã lên đến đó bằng cách nào thì không quan trọng.

Nhưng nếu không lên đó thì làm sao biết có bao nhiêu người đang đứng trên đèo? Đèo càng cao thì càng ít người. Đèo càng rộng thì càng nhiều người. Nếu biến được hai câu này thành con số, bạn có thể ngồi ở nhà. Bạn tính số người qua lại từ tấm bản đồ.

Năm 1935, các nhà hoá học bắt đầu làm việc này với các phân tử. Thung lũng bên trái là thứ bạn có lúc đầu, thung lũng bên phải là thứ bạn nhận được, còn tấm bản đồ thì do cơ học lượng tử cho. Kết quả là một công thức ngắn mà phần lớn các nhà hoá học dùng hằng tuần. Nó cũng đưa ra một lời hứa: từ độ cao và độ rộng của một con đèo, nó cho tốc độ của một phản ứng mà chưa ai đo. Trong chương này bạn dựng công thức ấy, dùng nó theo cả hai chiều, rồi đi tìm những nơi nó hỏng.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một bản đồ năng lượng của ba nguyên tử, và tìm các thung lũng và con đèo của nó;
- đếm các phân tử ở trên đèo, và nói con số $6{,}2 \times 10^{12}$ mỗi giây từ đâu ra;
- biến một hằng số tốc độ thành một độ cao và một độ cao thành một thời gian, với đúng trạng thái chuẩn;
- lấy enthalpy và entropy hoạt hoá từ một cái bảng, và nói entropy ấy được biết kém đến mức nào;
- nói entropy kể điều gì về hình dạng của con đèo;
- theo một phép đếm đầy đủ cho phản ứng $\ce{H + H2}$, từng thừa số một;
- kể tên các giả định, và nói chuyện gì xảy ra khi một giả định bị vỡ.

## Bạn đã sẵn sàng chưa?

1. Một giai đoạn có năng lượng hoạt hoá 60 kJ/mol. Ở 25 °C, phần các phân tử có ít nhất năng lượng này là bao nhiêu? Nó gần với một phần nghìn hay gần với một phần mười tỉ hơn?
2. Năng lượng Gibbs của một phản ứng là $\Delta_\mathrm{r}G^\circ = \qty{5.7}{kJ/mol}$ ở 25 °C. Hằng số cân bằng của nó bằng bao nhiêu?
3. Một biến đổi có enthalpy $\qty{50}{kJ/mol}$ và entropy $\qty{+100}{J/(K.mol)}$. Năng lượng Gibbs của nó ở 300 K là bao nhiêu?

Đây là các câu trả lời. Ở câu 1, phần ấy là $\mathrm{e}^{-60/2{,}479} = 3 \times 10^{-11}$, gần với một phần mười tỉ hơn (@eq:fas-fraction-above ở P2). Ở câu 2, $K = \mathrm{e}^{-5{,}7/2{,}479} = 0{,}10$ (@eq:far-gibbs-constant ở P2). Ở câu 3, nó là $50 - 300 \times 0{,}100 = 20$ kJ/mol. Nếu câu 2 khó với bạn, hãy đọc @der:far-k-gibbs trước. Chương này dùng nó làm dụng cụ chính.

## Dự đoán

Hai phản ứng, mỗi phản ứng của một phân tử, đi qua một ngọn đồi 90 kJ/mol ở cùng một nhiệt độ. Một phản ứng nhanh gấp mười lần phản ứng kia. Có thể như thế không? Hãy viết ra có hoặc không, và một câu nêu lí do của bạn. @sec:pas-same-height trở lại với câu hỏi này, và câu trả lời đúng bắt đầu bằng một câu hỏi khác.
