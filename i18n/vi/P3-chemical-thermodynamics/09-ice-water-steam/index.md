---
title: Nước đá, nước lỏng, hơi nước
source: content/P3-chemical-thermodynamics/09-ice-water-steam/index.md
source_hash: 73642d20
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ice-opening {fig=p3-09-opening-everest width=1}
Một cái nồi giữa tuyết, trên núi cao. Nước đang sôi, mà với người nấu ăn thì nước ấy chỉ đáng gọi là âm ấm. Đây là hình vẽ, dùng cho đến khi chúng tôi có một bức ảnh tự do.
:::

Trên đỉnh Everest, nước sôi ở khoảng 72 °C. Trà pha ở đó nhạt nhẽo, còn khoai tây thì vẫn cứng, để nồi trên bếp bao lâu cũng thế. Lửa to hơn cũng chẳng ích gì. Nước cạn nhanh hơn chứ không nóng hơn.

Không ai phải leo núi mới biết con số này. Tháng 10 năm 1981, một đoàn thám hiểm đọc khí áp kế trên đỉnh, và nó chỉ 253 torr, bằng một phần ba áp suất ở mặt biển [@west1999]. Có áp suất ấy và một giá trị nhiệt lấy từ bảng, bạn tính được nhiệt độ sôi trong nửa trang giấy, và chỉ sai chưa đến 1 °C. Bạn sẽ làm điều đó ở @ex:ice-everest.

Nửa trang giấy ấy còn dùng được vào việc khác. Nó cho biết nước trong nồi áp suất nóng đến đâu, khi nào sương đọng trên một cái chai lạnh, và vì sao nước 50 °C lại sôi được trong một ống tiêm bạn cầm trên tay. @fig:ice-three-views cho thấy điều gì xảy ra ở đó.

::: figure fig:ice-three-views {fig=p3-09-three-views-boiling width=1}
Ba góc nhìn vào nước đang sôi ở 50 °C. Bạn thấy bọt. Trong một bọt có các phân tử nước, ngoài ra không có gì khác. Viết bằng kí hiệu: áp suất của hơi, $p^*$, cao bằng áp suất bên ngoài.
:::

Đứng sau tất cả là một ý duy nhất. Nước đá, nước lỏng và hơi nước là cùng những phân tử ấy ở ba dạng, và mỗi dạng có thế hoá học $\mu$ của nó. Vật chất đi về dạng có $\mu$ thấp nhất. Đó là dạng nào thì do nhiệt độ và áp suất quyết định. Nếu biết $\mu$ thay đổi thế nào theo cả hai, bạn vẽ được một tấm bản đồ có chỗ của nước đá, của nước lỏng và của hơi nước. Đến cuối chương, bạn sẽ gặp những thứ nằm ngay trên bàn mà lại ở sai chỗ trên bản đồ. Một trong số đó là viên kim cương.

## Mục tiêu

Sau chương này, bạn có thể:

- nói vì sao hai dạng của một chất chỉ ở cạnh nhau được trên một đường của bản đồ;
- tính độ dốc của một đường như thế, cho nước đá cũng như cho hơi nước;
- tính nhiệt độ sôi của nước ở mọi áp suất, từ đỉnh núi đến nồi áp suất;
- đọc một giản đồ pha, vẽ một giản đồ đơn giản, và đếm xem còn được tự chọn bao nhiêu điều kiện;
- kể ra ba dạng vẫn tồn tại dù có một dạng khác thấp hơn, và nói xem chúng đang chờ gì.

## Bạn đã sẵn sàng chưa?

Bạn cần hai chương của tập này. Ở Chương 6, bạn đã thấy năng lượng Gibbs thay đổi thế nào: nó giảm theo nhiệt độ với độ dốc $-S$, và tăng theo áp suất với độ dốc $V$. Ở Chương 7, bạn đã gặp thế hoá học $\mu$, tức là năng lượng Gibbs mà một mol thêm vào mang theo. Với một chất tinh khiết, $\mu$ là năng lượng Gibbs của một mol, $G_\mathrm{m}$. Phép lấy logarit biến một đường cong thành đường thẳng thì ở tập F1 (@sec:lgs-vapour).

1. Một khối chất rắn tinh khiết có $S_\mathrm{m} = 41$ J/(mol K). Khi nó nóng lên 1 K, $\mu$ của nó thay đổi bao nhiêu?
2. Một mol chất rắn ấy chiếm 20 cm³, và ở áp suất nào cũng thế. Từ 1 bar đến 101 bar, $\mu$ tăng bao nhiêu?
3. Vật chất có thể đi từ một chỗ có $\mu = -200$ J/mol đến một chỗ có $\mu = -300$ J/mol. Nó có tự đi không?
4. $\ln y = 3 - 2x$. Khi vẽ $\ln y$ theo $x$, độ dốc của đường thẳng là bao nhiêu?

Đáp án: giảm 41 J/mol; tăng 200 J/mol; có; −2.

## Dự đoán

Bạn ép thật mạnh lên nước đá ở 0 °C, và ép mạnh như thế lên sáp nến ở đúng nhiệt độ nóng chảy của nó. Áp suất có giúp nước đá tan không? Nó có giúp sáp chảy không? Hãy viết ra hai câu trả lời và một lí do. Đáp án ở @sec:ice-which-way.
