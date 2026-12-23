---
title: Không khí trong nước
source: content/A1-quantitative-analysis/08-redox-titration/08-air-in-the-water.md
source_hash: 629f2dc8
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai bài thực hành với những cái bảng. Bạn cần một cây bút chì, một cái thước và một máy tính bỏ túi, và bạn không chạm vào chất nào cả.

## Mức nhiều nhất mà nước giữ được {#sec:rdx-air-table}

::: lab lab:rdx-air-in-the-water (Không khí trong nước) {kind=data data=oxygen-in-water}

Bảng này cho lượng oxygen trong nước ngọt đã tiếp xúc với không khí đủ lâu, ở áp suất 760 mmHg (101,3 kPa). Nó là của Cục Khảo sát Địa chất Hoa Kỳ, nơi đã tính nó bằng các phương trình của Benson và Krause [@rounds2020].

| Nhiệt độ, °C | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Oxygen, mg/L | 14,62 | 12,77 | 11,29 | 10,08 | 9,09 | 8,26 | 7,56 | 6,95 |

1. *Đoán.* Trước khi vẽ: đó có phải là một đường thẳng không? Một đường thẳng sẽ nói gì về nước ở 90 °C?
2. *Vẽ* tám điểm, và một đường cong trơn đi qua chúng.
3. *Tính.* Một chai 200 mL được chuẩn độ bằng thiosulfate 0,0250 mol/L. Nước bão hoà cần bao nhiêu mililít ở 5 °C, và bao nhiêu ở 30 °C?
4. *Con cá.* Một con cá cho cùng một thể tích nước đi qua mang ở cả hai con sông. Ở con sông lạnh, có thêm bao nhiêu oxygen đi qua mang của nó?
5. *Một thị trấn trên núi.* Ở 20 °C và 700 mmHg, cũng nguồn ấy cho 8,36 mg/L. Hãy chia cho giá trị trong bảng, rồi chia hai áp suất cho nhau. Bạn nhận ra định luật nào, và vì sao giữa hai con số có một chênh lệch nhỏ?
6. *Con sông của bạn.* Một cảm biến chỉ 10,4 mg/L ở 25 °C vào giữa trưa. Cảm biến có hỏng không?

:::

::: figure fig:rdx-lab-points {fig=a1-08-data-lab-points width=1}
Tám điểm, với một đường thẳng qua điểm đầu và điểm cuối, và với một đường cong trơn. Hãy nhìn hình này sau khi bạn đã vẽ hình của mình.
:::

**So sánh.** Các điểm uốn cong (@fig:rdx-lab-points). Từ 0 đến 5 °C nước mất 1,85 mg/L, còn từ 30 đến 35 °C chỉ mất 0,61. Đường thẳng từ điểm đầu đến điểm cuối giảm 0,219 mg/L cho mỗi độ và về đến không ở 67 °C. Vậy nó sẽ nói rằng nước ở 90 °C chứa ít hơn không có gì. Một đường thẳng tốt ở giữa hai điểm không nói được gì về một chỗ ở xa bên ngoài.

Cái chai cần 12,8 mL ở 5 °C và 7,6 mL ở 30 °C. Con sông lạnh đưa qua mang nhiều oxygen hơn 69 phần trăm.

Trên núi, $8{,}36/9{,}09 = 0{,}920$ và $700/760 = 0{,}921$. Lượng oxygen đi theo áp suất của không khí, và đó là định luật Henry. Vẫn còn một chênh lệch nhỏ, vì hơi nước trong không khí chiếm một phần áp suất, và phần này không nhỏ đi ở trên núi.

Cảm biến không nhất thiết bị hỏng. Vào giữa trưa, cây xanh tạo ra oxygen nhanh hơn mức nó thoát ra được, và nước chứa 126 phần trăm giá trị trong bảng. Hãy trở lại trước lúc mặt trời mọc và nhìn lần nữa.

**Thay đổi một điều.** Hãy dùng một chai khác, 300 mL, và tìm nồng độ thiosulfate mà với nó, một mililít lại có nghĩa là 1 mg/L. (Bạn sẽ được 0,0375 mol/L.)

## Có phải là sáu? {#sec:rdx-six-section}

Bảng ở @sec:rdx-account nói rằng một ion dichromate lấy sáu electron. Làm sao người ta biết? Bạn có thể đếm riêng các electron, dưới dạng điện tích.

::: lab lab:rdx-is-it-six (Có phải là sáu?) {kind=data data=srm-certificates}

NIST đã thử dichromate trong chai của mình theo hai cách [@srm136f]. Ở cách thứ nhất, một dòng điện tạo ra sắt(II) trong bình, và sắt này nhường electron cho dichromate. Dòng điện và thời gian cho ra điện tích. Ở cách thứ hai, không có dòng điện nào chạy. Dichromate gặp arsenic(III) có dư, và cerium(IV) đếm phần còn lại. (Các hợp chất của arsenic là chất độc mạnh. Đây là lời kể từ một phòng thí nghiệm chuyên về chất chuẩn, không phải việc để làm lại.) Giấy chứng nhận gộp hai cách thành một giá trị: 99,9954 % ± 0,0044 %, tính theo potassium dichromate. Nó dùng $M = \qty{294.1846}{g/mol}$ và $F = \qty{96485.336}{C/mol}$.

1. Một phần 0,2500 g lấy bao nhiêu điện tích, nếu mỗi ion nhận sáu electron?
2. Giả sử có người tin là năm electron, và đọc *cùng* điện tích ấy. Họ sẽ viết bao nhiêu phần trăm lên giấy chứng nhận? Còn với bảy, và với ba?
3. Kết quả nào trong số này có thể bị loại ngay mà không cần phương pháp thứ hai?
4. Muối ấy phải ra sao thì bảy mới là con số đúng? Phương pháp thứ hai giúp thế nào?

:::

**So sánh.** Với sáu electron, điện tích là
$$ \frac{\qty{0.2500}{} \times \qty{0.999954}{}}{\qty{294.1846}{}} \times 6 \times \qty{96485.336}{} = \qty{491.9}{C}. $$
Với năm electron, cùng điện tích ấy sẽ đòi trong chai phải có 120,0 phần trăm dichromate, và với ba thì 200,0 phần trăm. Không cái chai nào chứa nhiều hơn chính nó, nên mọi con số nhỏ hơn sáu đều bị loại. Với bảy electron, muối sẽ tinh khiết 85,7 phần trăm. Về nguyên tắc thì có thể. Nhưng khi ấy, một phần bảy của một thứ muối kết tinh tốt và qua được mọi phép thử độ tinh khiết sẽ phải là một thứ khác, thứ không lấy một electron nào.

Bây giờ đến phương pháp thứ hai. Nó không có ampe kế và không có đồng hồ. Nó cân một chất khác và đếm bằng một chất khác nữa. Hai con đường chỉ có chung định luật của cuốn sổ mà phù hợp với nhau tốt đến mức NIST ghi độ không đảm bảo đo 0,0044 phần trăm cho trung bình của chúng. Một phép thử tốt cho @law:rdx-electron-count trông như thế.

**Thay đổi một điều.** Hãy làm câu 2 cho sắt(II). Nếu có người tin rằng nó nhường hai electron thì một muối sắt tinh khiết sẽ trông ra sao trên giấy chứng nhận? (Như một muối chỉ có 50 phần trăm sắt(II).)
