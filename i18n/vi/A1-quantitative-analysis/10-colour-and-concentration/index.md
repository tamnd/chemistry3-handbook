---
title: Màu và nồng độ
source: content/A1-quantitative-analysis/10-colour-and-concentration/index.md
source_hash: 9f63cb06
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:bee-opening {fig=a1-10-opening-two-glasses width=1}
Hai cái cốc bằng nhau đựng trà, trên giấy trắng. Bên trái, trà đậm đứng cao 30 mm, và bên phải, trà loãng đứng cao 48 mm. Nhìn từ bên hông thì ai cũng phân biệt được. Nhìn từ trên xuống thì hai cốc có cùng một màu. Màu của trà gần với màu thật, và được tính ra.
:::

Hai cái cốc bằng nhau đứng trên một tờ giấy trắng. Cốc bên trái đựng trà đậm, cao chừng bề ngang hai ngón tay. Cốc bên phải đựng trà loãng, và nó đứng cao hơn nhiều. Nhìn từ bên hông thì cốc bên trái sẫm hơn. Bây giờ hãy cúi xuống bàn và nhìn thẳng từ trên xuống. Hai cốc giống hệt nhau.

Đây không phải là trò đánh lừa mắt. Một cái máy nhìn từ trên xuống cũng không phân biệt được hai cốc ấy. Và nếu bạn đặt một cái thước vào hai cốc, bạn nói được trà loãng loãng hơn bao nhiêu: nó có 30/48 của trà đậm, tức là 62 hoặc 63 phần trong một trăm. Bạn không cân gì và không chuẩn độ gì. Bạn chỉ nói "bằng nhau".

Người ta đã đo bằng màu từ hơn 150 năm nay, và có lí do chính đáng. Cách này nhanh, chỉ tốn vài giọt, và nó thấy được một lượng mà không cái cân nào thấy nổi. Nhiều con số trong một bản báo cáo về máu, nước hay thức ăn đã bắt đầu như một ánh sáng. Nhưng có một câu hỏi phải trả lời trước đã, và phần lớn mọi người trả lời sai. Rót gấp đôi trà vào một cái cốc. Cốc trà sẫm hơn, nhưng không ai bảo là nó sẫm gấp đôi. Vậy trà ấy là gấp đôi của *một cái gì đó*, và cái đó không phải là độ sẫm mà bạn thấy. *Nó là gấp đôi của cái gì?*

Nếu biết câu trả lời, bạn có thể biến một ánh sáng thành một lượng chất. Bạn cũng nói được khi nào việc ấy hỏng, và phần cuối chương này chỉ bàn về điều đó: có ba kiểu hỏng, và chỉ hai trong số đó là lỗi của máy.

::: figure fig:bee-look-here {fig=a1-10-look-here-first width=1}
Dải hình của tập này. Chương này nói về ô *đo*, và về một lát mỏng trong ô ấy: ánh sáng đi vào, ít ánh sáng hơn đi ra, và lát ấy không thay đổi điều gì khác.
:::

## Mục tiêu

Sau chương này bạn có thể:

- đi từ ánh sáng đi qua được đến độ hấp thụ, và đi ngược lại;
- tính một nồng độ từ hai độ sâu trông bằng nhau, mà không biết gì khác về chất màu;
- chọn ánh sáng cho một phép đo, và bảo vệ lựa chọn ấy trước một chất bên cạnh có màu khác;
- nói được độ hấp thụ nào đo tốt nhất, và phải làm gì với một mẫu quá tối hoặc quá trong;
- tìm ra bằng một thí nghiệm nữa vì sao một đường thẳng bị cong: ánh sáng lạc, một dải màu rộng, hay một chất màu thay đổi khi bạn pha loãng nó.

## Bạn đã sẵn sàng chưa?

Từ Tập P2 bạn cần bốn cái cốc đứng thành hàng. Mỗi cốc lấy cùng một *phần* của ánh sáng mà nó nhận được, và [[absorbance>|độ hấp thụ]] đếm số cốc (@sec:sol-half-of-a-half). Với một chất lỏng có nồng độ $c$ và quãng đường $l$ đi qua nó, $A = \varepsilon c l$ (@eq:sol-beer-lambert). Bạn cũng cần nhớ rằng nước trông có màu xanh lam khi chất màu trong nó lấy ánh sáng *đỏ* (@sec:sol-phone). Từ Tập F1 bạn cần logarit: $\log_{10} x$ là số mũ của mười cho ra $x$ (@def:lgs-logarithm), và logarit của một tích là tổng các logarit.

1. $\log_{10} 100$ là bao nhiêu, và $\log_{10} 0{,}01$ là bao nhiêu?
2. $\log_{10} 2 = 0{,}301$. Vậy $\log_{10} 4$ và $\log_{10} 8$ là bao nhiêu?
3. Một chất màu vàng lấy ánh sáng nào, xanh lam hay vàng?
4. Một chất màu xanh lam có $\varepsilon = 130\,000$ L/(mol cm). Độ hấp thụ của nó trong một cuvette 1 cm ở $5 \times 10^{-6}$ mol/L là bao nhiêu?

Đáp số là: 2 và −2; 0,602 và 0,903; xanh lam; 0,65.

## Dự đoán

Một tấm lọc màu xám cho một nửa ánh sáng đi qua. Bạn đặt ba tấm lọc như thế nối tiếp nhau. Cái gì đi qua được: không gì cả, một phần sáu, hay một phần tám?

Và một câu hỏi thứ hai, ở đó còn nhiều người đi sai hơn. Một chất lỏng màu xanh lam cho 50 phần trăm ánh sáng đỏ đi qua. Bạn pha loãng nó bằng nước cho đến khi nó chỉ còn một nửa chất màu. Bây giờ nó cho 25, 71, 75 hay 100 phần trăm đi qua? Hãy viết ra các lựa chọn và lí do của bạn. Câu trả lời ở @sec:bee-share.
