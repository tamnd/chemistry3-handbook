---
title: Chất khí, chất lỏng và áp suất hơi
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/index.md
source_hash: eb7776e4
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:vap-opening-two-glasses {fig=t1-06-opening-two-glasses width=1}
Một cái bàn, một căn phòng, hai cái cốc. Cốc bên trái có nước và nước đá, cốc bên phải có nước máy đã để đó một tiếng.
:::

Một buổi chiều ấm áp, hai người ngồi cùng một bàn. Cốc của bạn có nước đá. Sau năm phút, mặt ngoài của nó mờ đi vì hơi sương. Sau mười phút, nước chảy xuống thành giọt, và chân cốc đứng trong một vòng nước. Cốc của người ngồi cạnh thì khô (@fig:vap-opening-two-glasses).

Cốc không bị rò. Lau đi, nó lại ướt. Vậy nước đến từ bên ngoài, từ không khí trong phòng. Nhưng cả hai cốc đứng trong *cùng* một không khí. Sao không khí cho bạn nước mà không cho người ngồi cạnh?

"Vì cốc của bạn lạnh." Đúng thế, nhưng đó chưa phải là câu trả lời. Cốc phải lạnh *đến mức nào*? 18 °C đã đủ lạnh chưa? Vì sao mỗi căn phòng, mỗi mùa lại cần một độ lạnh khác? Đến cuối chương này bạn nói được chính xác đến từng độ, chỉ cần một bảng dài một trang và một phép chia.

Một xưởng sữa, một lò bánh và một nhà máy điện ngày nào cũng hỏi câu ấy. Không khí ấm thổi qua phô mai ướt và mang nước đi. Mang bao nhiêu? Khí chạy qua một đường ống lạnh quá, và nước đọng lại ở những chỗ uốn. Bắt đầu từ đâu? Đằng sau mỗi câu hỏi ấy vẫn là giọt nước này trên cái cốc này.

::: figure fig:vap-look-here-first {fig=t1-06-look-here-first width=1}
Cả chương trong một hình. Không khí ấm có hơi nước đến gặp một vách lạnh. Một phần nước ở lại đó, và không khí đi tiếp với ít nước hơn.
:::

Ở Chương 1 bạn đã vẽ cái hộp, ở Chương 2 bạn đã ghi số cho các mũi tên. Cho đến giờ, phần lớn các mũi tên là chất lỏng và chất rắn, và chúng rất ngoan. Chất khí thì không: số lít của nó thay đổi theo thời tiết. Không khí còn khó hơn, vì nó có một vị khách lúc đến lúc đi.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính khối lượng riêng và lưu lượng của một chất khí từ nhiệt độ và áp suất của nó;
- nói được khi nào một chất khí quá đặc để dùng định luật đơn giản, và sửa phép tính bằng một con số;
- tra bảng áp suất hơi của nước theo cả hai chiều, và nói nước sôi ở nhiệt độ nào dưới một áp suất bất kì;
- đổi "độ ẩm 60 phần trăm" thành số gam nước, và ngược lại;
- tìm điểm sương của không khí trong phòng bạn, và nói vách nào sẽ ướt;
- theo dõi việc làm ấm, làm lạnh, làm khô và làm ẩm trên một biểu đồ, và khép lại phép cân bằng cho một dòng không khí bị mất nước.

## Bạn đã sẵn sàng chưa?

1. Một bình 10 L chứa một chất khí loãng ở 1 bar. Bạn nén nó vào 5 L ở cùng nhiệt độ. Áp suất của nó là bao nhiêu?
2. Một hỗn hợp khí có 0,4 mol oxygen và 1,6 mol nitơ. Phần mol của oxygen là bao nhiêu?
3. Mớ quần áo ướt 5,0 kg, phơi xong còn 3,0 kg. Cái gì giữ nguyên, cái gì đã đi mất?
4. 27 °C là bao nhiêu kelvin?

Đây là câu trả lời. Câu 1: 2 bar. Câu 2: $0{,}4/2{,}0 = 0{,}20$. Câu 3: vải khô ở lại, và 2,0 kg nước đã đi mất. Câu 4: 300 K. Các định luật chất khí nằm ở Chương 13 của Tập P1, phần mol nằm ở Chương 2 của tập này. Nếu thấy câu 3 dễ thì bạn đã biết mẹo hay nhất của chương này: hãy tìm thứ ở lại.

> **Nước đi vào không khí.** Ở nhiệt độ nào cũng có phân tử rời khỏi mặt nước, và cũng có những phân tử khác từ không khí trở về. Khi số rời đi nhiều hơn số trở về, nước *bay hơi*. Khi số trở về nhiều hơn, nước *ngưng tụ*. Trong một cái chai đậy kín, sau một lúc thì hai số bằng nhau, và khi ấy áp suất của hơi đứng yên. Chương 9 của Tập P3 kể vì sao áp suất này chỉ phụ thuộc vào nhiệt độ. Ở đây bạn dùng các con số đo được.

## Dự đoán

Đang là mùa đông. Không khí ngoài trời có 0 °C và độ ẩm 80 phần trăm. Bạn mở cửa sổ, cho không khí ấy vào phòng rồi đóng cửa lại. Lò sưởi làm không khí ấm lên 20 °C. Không ai thêm nước, và cũng không mất chút nước nào. Bây giờ độ ẩm trong phòng là 80, 40 hay 20 phần trăm? Hãy ghi câu trả lời và một lí do. Phép tính nằm ở @ex:vap-winter-room.
