---
title: Muối quay đầu
source: content/A1-quantitative-analysis/06-activity/06-the-salt-that-turns.md
source_hash: 8708c1c6
translator: agent:vi-2026-12
reviewed_by: ""
---

## Câu hỏi {#sec:act-turns-question}

Một quy tắc chỉ tốt cho những dung dịch mà ai đó đã thử nó. Trong bài thực hành này bạn thử hai quy tắc bằng các con số của người khác. Bạn cần giấy kẻ ô, một cây bút chì và một máy tính bỏ túi. Câu hỏi là: *bạn được tin mỗi quy tắc đến lượng muối nào, nếu bạn chịu được một sai số 1, 5 hay 20 phần trăm?*

Hãy viết ra một điều đoán cho mỗi quy tắc trước khi bắt đầu.

::: lab lab:act-salt-that-turns (Muối quay đầu) {kind=data data=hamer-wu-nacl}

Đây là 18 trong số 30 giá trị của muối ăn ở 25 °C trong bảng của Hamer và Wu [@hamer1972]. Các lượng tính bằng mol cho mỗi kilôgam nước. Cả ba mươi giá trị nằm trong thư mục số liệu của cuốn sách này.

| $m$, mol/kg | $\gamma_\pm$ | $m$, mol/kg | $\gamma_\pm$ | $m$, mol/kg | $\gamma_\pm$ |
| --- | --- | --- | --- | --- | --- |
| 0,001 | 0,965 | 0,2 | 0,734 | 1,4 | 0,656 |
| 0,005 | 0,928 | 0,3 | 0,709 | 2,0 | 0,668 |
| 0,01 | 0,903 | 0,5 | 0,681 | 3,0 | 0,714 |
| 0,02 | 0,872 | 0,7 | 0,667 | 4,0 | 0,783 |
| 0,05 | 0,822 | 1,0 | 0,657 | 5,0 | 0,874 |
| 0,1 | 0,779 | 1,2 | 0,655 | 6,0 | 0,986 |

1. Lập một bảng như @fig:act-lab-table. Với mỗi hàng, tính $\sqrt m$, rồi tính $\gamma$ từ định luật giới hạn (@eq:act-limiting) và từ quy tắc Davies (@eq:act-davies). Lấy $I = m$.
2. Vẽ các giá trị đo được theo $\sqrt m$. Vì sao căn bậc hai là một trục tốt hơn $m$? Vẽ hai quy tắc đè lên các điểm thành hai đường.
3. Tính sai số của mỗi quy tắc bằng phần trăm: quy tắc trừ giá trị đo được, chia cho giá trị đo được.
4. Mỗi sai số vượt 1, 5 và 20 phần trăm ở giữa hai hàng nào? Hãy ước lượng vị trí giữa hai hàng ấy.
5. Đọc điểm thấp nhất của đường cong đo được. Bạn chắc đến đâu về vị trí của nó trên trục, và chắc đến đâu về độ cao của nó?

:::

::: figure fig:act-lab-table {fig=a1-06-data-lab-table width=1}
Bảng để bạn điền, với hai hàng đã làm sẵn.
:::

## So sánh {#sec:act-turns-compare}

Nếu bạn làm cẩn thận thì bạn có những vị trí sau, tính bằng mol/kg. Định luật giới hạn vượt 1, 5 và 20 phần trăm ở gần 0,006; 0,04 và 0,21. Davies vượt chúng ở gần 0,15; 0,38 và 0,98. Mức 1 phần trăm của bạn có thể ở chỗ khác. Bảng có ba chữ số, và một đơn vị ở chữ số cuối đã là 0,15 phần trăm. Vậy chỗ mà một đường cong thoai thoải vượt 1 phần trăm chỉ được biết đến khoảng một phần mười của chính nó. Mức 20 phần trăm thì dễ.

Dấu của sai số cũng đáng xem. Định luật giới hạn lúc nào cũng quá thấp. Davies quá cao từ 0,1 trở đi. Nếu bạn lấy trung bình của hai quy tắc ở 0,3 mol/kg, bạn sẽ được 0,63 trong khi giá trị đo là 0,709. Vậy trung bình của hai quy tắc sai không phải là một quy tắc tốt hơn.

Điểm thấp nhất ở 0,655, và bạn biết độ cao này đến 0,001. Nhưng vị trí trên trục thì mềm: từ 1,0 đến 1,6 mol/kg đường cong chỉ xê dịch 0,003. Một đường cong trơn đi qua mọi điểm có chỗ thấp nhất ở 1,24. Khi một đường cong nằm ngang, độ cao của nó dễ đọc, còn vị trí thì không.

Và có một lỗi giấu trong bước 1. Các quy tắc nói về mol cho mỗi *lít*, còn bảng nói về mol cho mỗi *kilôgam nước*. Với dung dịch loãng, hai cách gần như giống nhau. Trong nước muối đặc thì không, vì muối tự nó cũng chiếm chỗ. Đó không phải là cái cớ cho các quy tắc: ở 6 mol/kg định luật giới hạn sai 94 phần trăm, và không có việc đổi đơn vị nào sửa được điều đó.

## Thay đổi một điều {#sec:act-turns-change}

Thư mục số liệu còn có hydrochloric acid và potassium nitrate. Hãy lấy potassium nitrate: 0,1 mol/kg 0,735; 0,5 mol/kg 0,546; 1,0 mol/kg 0,444; 2,0 mol/kg 0,332. Bây giờ Davies sai 5 phần trăm ở đâu? Và đường cong này có điểm thấp nhất không? Trước khi tính, hãy nói quy tắc nào trong hai quy tắc sẽ làm tốt hơn ở 0,5 mol/kg.

Để kiểm tra: Davies đã vượt 5 phần trăm ở gần 0,08 mol/kg, và đường cong chỉ đi xuống. Ở 0,5 mol/kg, Davies cao hơn 34 phần trăm, còn định luật giới hạn thấp hơn 20 phần trăm. Vậy ở đây quy tắc đơn giản hơn lại đến gần hơn, do ngẫu nhiên. Một quy tắc đúng do ngẫu nhiên ở một điểm thì vẫn không phải là quy tắc cho muối này.
