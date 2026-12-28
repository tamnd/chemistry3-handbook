---
title: Láng giềng trên lưới ô
source: content/P6-statistical-thermodynamics/13-neighbours-on-a-grid/index.md
source_hash: 089762eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ống thuỷ tinh dày trong phòng thí nghiệm chứa carbon dioxide dưới áp suất cao. Nửa dưới là chất lỏng, nửa trên là hơi, và giữa hai nửa có một vạch rõ ràng. Có người làm ấm cái ống thật chậm từ 30 đến 32 °C. Vạch ấy mờ dần. Ở 31 °C thì nó biến mất. Không có gì sôi, và không có bọt nào nổi lên. Làm sao sự khác nhau giữa hai thứ lại có thể chấm dứt ở một điểm?

::: figure fig:nei-opening {fig=p6-13-opening-line-that-vanishes width=1}
Carbon dioxide trong một ống kín ở 25, 30 và 32 °C. Chỗ nào vẽ dày hơn thì chất ở đó đặc hơn, theo các khối lượng riêng đo được. Ở 32 °C chỉ còn một chất lưu, và không còn vạch.
:::

P3 đã vẽ bản đồ của chất khí này, và ở đó có tên của nơi ấy: điểm tới hạn (@def:fug-critical-point). Đây là cảnh để xem trong một phòng thí nghiệm có tấm chắn, không phải trong bếp. Ở đây, bạn hỏi điều gì xảy ra giữa các phân tử. Câu trả lời đến từ một mô hình đồ chơi: những mảnh giấy vuông, một mặt sẫm và một mặt nhạt, cùng một quy tắc cho các láng giềng.

::: figure fig:nei-two-arms {fig=p6-13-two-arms-that-meet width=1}
Khối lượng riêng của chất lỏng và của hơi nằm trên nó, từ $-23$ °C lên đến đỉnh ở 31 °C. Hai nhánh thuộc về cùng một đường cong. Dữ liệu của [@nistgas2026].
:::

Ở xa dưới đỉnh, chất lỏng đặc gấp hai mươi lần hơi. Rồi hai nhánh của @fig:nei-two-arms tiến lại gần nhau, lúc đầu chậm, cuối cùng thì rất dốc. Đến trang cuối, bạn sẽ biết một đường cong như thế từ đâu mà ra, và một lí thuyết đơn giản nói sai phần nào của nó.

::: figure fig:nei-three-views {fig=p6-13-three-views-carbon-dioxide width=1}
Ba cách nhìn carbon dioxide. Trái: cái ống. Giữa: các phân tử ở gần nhau hoặc ở xa nhau. Phải: một cái lưới có chỗ đầy và chỗ trống.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- đếm trọn vẹn một cái vòng và một cái lưới nhỏ, rồi tìm ra tỉ lệ của mỗi mức năng lượng;
- chơi một cái lưới bằng con xúc xắc, và nói con xúc xắc ấy có nhiệt độ nào;
- nói vì sao một hàng không có bước chuyển nào ở một nhiệt độ, còn một tấm thì có;
- đọc cùng một cái lưới như một nam châm, như một chất lỏng với hơi của nó, và như những chỗ trên một bề mặt;
- nói láng giềng trung bình đúng ở đâu và sai ở đâu;
- tính xem một sợi xoắn lại ra sao, và vì sao sợi dài thì xoắn dứt khoát hơn.

## Bạn đã sẵn sàng chưa?

1. Một trạng thái tốn hơn trạng thái khác $\varepsilon$. So với trạng thái kia, nó có bao nhiêu phân tử?
2. Cộng mọi thừa số Boltzmann của một mẫu thì bạn được gì?
3. Một bước đi tốn năng lượng. Khi nào thì quy tắc Metropolis làm bước ấy?
4. Trong một ống có chất lỏng và hơi, cái gì giống nhau ở hai bên vạch?

Các câu trả lời là: tỉ lệ nhỏ hơn theo thừa số $\mathrm{e}^{-\varepsilon/(kT)}$ (@law:bol-ratio). Bạn được [[partition-function|tổng thống kê]] $Q$ của mẫu (@sec:prt-whole-sample). Quy tắc ấy làm bước đi với xác suất $\mathrm{e}^{-\Delta E/(kT)}$ (@law:rnd-metropolis). Nhiệt độ, áp suất và thế hoá học giống nhau, còn khối lượng riêng thì khác (@sec:fug-flat-line).

## Dự đoán

Một hàng người rất dài đứng trên phố, một triệu người. Mỗi người mặc áo sẫm hoặc áo nhạt. Ai mặc cùng màu với người đứng cạnh thì được lợi một chút. Nếu chỉ có người đứng cạnh là đáng kể, có nhiệt độ nào trên không mà cả hàng cùng một màu được không? Hãy viết có hoặc không. Rồi trả lời cũng câu hỏi ấy cho một quảng trường đầy người, trong đó mỗi người có *bốn* láng giềng.
