---
title: Phân bố Flory
source: content/M1-polymer-chemistry/05-the-flory-distribution/index.md
source_hash: d12bea16
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:flr-opening-cake-and-flask {fig=m1-05-opening-cake-and-flask width=1}
Hai đám đông. Bao nhiêu người trong thị trấn 37 tuổi? Bao nhiêu mạch trong bình có 37 đơn vị? Một trong hai con số ấy có thể nói trước, sai không quá một phần trong một trăm triệu.
:::

Một thị trấn có 100 000 người. Năm nay bao nhiêu người trong số đó có 37 ngọn nến trên bánh sinh nhật? Bạn không nói được. Có thể 1200, có thể 1500. Đã có một cuộc chiến tranh, hoặc một nhà máy đã đến thị trấn, và mỗi biến cố như thế để lại dấu vết trên các độ tuổi.

Một cái bình chứa một gam nylon. Các mạch của nó đã hình thành một cách ngẫu nhiên. Không ai chọn đầu nào gặp đầu nào. Bao nhiêu mạch có 37 đơn vị?

Điều này thì bạn nói được. Bạn chỉ cần một con số, phần các đầu đã phản ứng. Trong cái bình này đó là 99 phần trăm. Khi ấy 0,696 phần trăm số mạch có 37 đơn vị. Đó là $3{,}7\times10^{17}$ mạch, và nếu con số 99 phần trăm là chính xác thì số đếm này sai chưa đến một phần trong một trăm triệu.

Làm sao sự ngẫu nhiên thuần tuý lại có thể chính xác đến thế?

Trong Chương 4 bạn đã tìm ra độ dài *trung bình*. Bây giờ bạn tìm xem có bao nhiêu mạch cho mỗi độ dài. Bạn cần một bảng chữ số ngẫu nhiên, một phương trình nhỏ và hình vẽ một cái ô vuông.

## Mục tiêu

Sau chương này bạn có thể:

- làm ra một mẫu các mạch bằng những chữ số ngẫu nhiên, và tìm các trung bình của nó;
- tính phần các mạch có $x$ đơn vị, với mỗi độ chuyển hoá;
- nói khối lượng nằm ở đâu, và vì sao hai đường cong có hai đỉnh khác nhau;
- chứng minh rằng độ đa phân tán đi về 2;
- nói một độ đa phân tán đo được là 2,9 cho biết điều gì và không cho biết điều gì.

## Bạn đã sẵn sàng chưa?

1. Mỗi lần, một biến cố có khả năng xảy ra là $\frac12$, và không biến cố nào biết về các biến cố khác. Khả năng để nó xảy ra 46 lần liền là bao nhiêu? Xem @der:tru-signs.
2. Trong một polyester, 98 trong 100 đầu đã phản ứng. Trung bình một mạch có bao nhiêu đơn vị? Xem @der:stg-count-the-molecules.
3. Ba mạch có 10, 20 và 60 đơn vị cùng khối lượng. Trung bình số của độ dài là bao nhiêu? Trung bình khối là bao nhiêu?
4. $0{,}98^{50}$ là bao nhiêu? Được dùng máy tính.

Các câu trả lời là: (1) Một phần $2^{46}$. (2) 50. (3) 30 đơn vị, và $(10^2 + 20^2 + 60^2)/90 = 45{,}6$ đơn vị. (4) 0,364.

## Dự đoán

Trong một mẻ, 98 trong 100 đầu đã phản ứng. Bạn lấy ra một mạch mà không nhìn. Độ dài nào dễ gặp nhất?

- **A.** Khoảng 50 đơn vị, độ dài trung bình.
- **B.** Khoảng 100 đơn vị.
- **C.** Một đơn vị.

Hãy viết ra chữ cái của bạn và một lí do. @sec:flr-every-length sẽ trở lại với nó.
