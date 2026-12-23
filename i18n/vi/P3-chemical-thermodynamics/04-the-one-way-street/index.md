---
title: Đường một chiều
source: content/P3-chemical-thermodynamics/04-the-one-way-street/index.md
source_hash: 1298ca18
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:one-opening-two-films {fig=p3-04-opening-two-films width=1}
Một chiếc cốc trên bàn: năm tấm ảnh từ một loạt ảnh chụp trong 50 phút. Hãy đọc mỗi hàng từ trái sang phải. Một hàng xếp ảnh theo đúng thứ tự chụp, hàng kia xếp chính những tấm ấy theo thứ tự ngược lại. Ảnh: Moussa, phạm vi công cộng.
:::

Hãy nhìn hai hàng ảnh ở @fig:one-opening-two-films. Bạn chưa cần đến một giây để nói hàng nào là thật. Không ai cho bạn biết nhiệt độ căn phòng, cũng không ai đưa bạn công thức nào. Bạn đã thấy bao nhiêu cốc nước đá, và chưa từng thấy cốc nào mà đá mọc trở lại.

Bây giờ hãy hỏi cuốn sổ của Chương 2 cùng câu ấy. Ở hàng trên, nhiệt chảy từ căn phòng vào đá, và năng lượng của chiếc cốc tăng. Ở hàng dưới, cũng chừng ấy nhiệt chảy trở ra, và năng lượng của chiếc cốc giảm. Cả hai hàng đều ghi đủ từng jun, và cả hai cuốn sổ đều khớp. Định luật thứ nhất không phân biệt được hai hàng.

Một tách cà phê nguội đi trên bàn cũng vậy. Nếu một tách nguội lấy nhiệt của không khí rồi sôi lên, nó chẳng vi phạm quy tắc nào về năng lượng. Vì sao chưa ai thấy một tách cà phê như thế?

Có thể bạn đã biết một câu trả lời. Ở Chương 4 của tập P2, ta đã đếm số cách mà năng lượng có thể trải ra trên các hạt, và đoạn phim giả hoá ra có thể xảy ra, nhưng hiếm đến mức không ai thấy được. Câu trả lời ấy cần đến nguyên tử. Những người tìm ra định luật thì không có nó trong tay. Họ có máy hơi nước và nhiệt kế, và họ tìm ra một đại lượng mà chưa quá trình nào trong một chiếc hộp kín từng làm cho nhỏ đi. Chương này đi theo con đường của họ. Con đường ấy không cần nguyên tử nào, nên nó đúng cả ở những nơi không ai đếm được.

## Mục tiêu

Sau chương này bạn có thể:

- kể ra những sự việc mà định luật thứ nhất cho phép nhưng không ai từng thấy, và nói định luật nào cấm chúng;
- nói đường chậm nhất là gì, và tính công trên một đường có 1, 2, 10 hay một triệu bước;
- tính phần nhiệt lớn nhất mà một động cơ có thể biến thành công;
- tính độ biến thiên entropy của hệ và của căn phòng cho cà phê, nước đá, một hỗn hợp và một chất khí.

## Bạn đã sẵn sàng chưa?

Bạn cần hai điều từ Chương 2. Công của một chất khí là diện tích dưới đường cong áp suất theo thể tích. Và khi một chất khí nở ra trong lớp bọc không cho nhiệt đi qua thì nó lạnh đi: $T V^{R/C_{V,\mathrm{m}}}$ giữ nguyên giá trị.

Hai điều nữa đến từ Chương 4 của tập P2. Một vật ở nhiệt độ $T$ nhận vào một chút nhiệt $q$ thì được thêm entropy $q/T$ (@eq:why-heat-over-t). Và entropy đếm số cách: $S = k_\mathrm{B}\ln W$ (@mod:why-boltzmann). Ở tập ấy, $q/T$ đi ra từ phép đếm. Ở đây nó đi ra từ một động cơ, nên bạn có thể lấy cái này kiểm tra cái kia.

Quy tắc dấu là quy tắc của cả tập: nhiệt và công đi vào hệ thì mang dấu dương.

## Dự đoán

Một nhà máy điện đốt than để đun sôi nước, và hơi nước làm quay tuabin. Cứ 1000 J nhiệt thì khoảng 640 J rốt cuộc đi vào một con sông hoặc một tháp làm mát. Đó là do kĩ thuật kém, hay là một định luật của thiên nhiên? Nếu có một định luật đặt ra giới hạn, thì để tính giới hạn ấy bạn sẽ hỏi con số nào: áp suất của hơi nước, nhiệt độ của nó, hay giá than?

Hãy viết ra câu trả lời của bạn kèm một lí do. Giới hạn nằm ở @sec:one-carnot.
