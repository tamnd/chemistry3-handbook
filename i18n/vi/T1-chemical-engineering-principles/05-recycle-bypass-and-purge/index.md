---
title: Dòng tuần hoàn, dòng đi tắt và dòng xả
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/index.md
source_hash: 0543c757
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rec-opening-loop-with-widths {fig=t1-05-opening-loop-with-widths width=1}
Khí của một nhà máy ammonia, vẽ thành các dải. Dải rộng bao nhiêu là lưu lượng lớn bấy nhiêu. Một dòng mảnh đi vào, vài dòng mảnh đi ra, và một dòng rộng vòng lên trên, chạy ngược trở lại.
:::

Một nhà máy làm ammonia từ nitơ và hydrogen. Mỗi lượt qua thiết bị phản ứng, nhà máy chỉ dùng được một phần năm lượng khí. Bốn phần năm còn lại vào thế nào thì ra thế ấy. Cuối ngày có người cộng sổ: trong toàn bộ khí đã qua cổng, chín phần mười đã thành ammonia. Một phần năm sao lại thành chín phần mười được?

Trước khi đọc tiếp, hãy nhìn @fig:rec-opening-loop-with-widths. Câu trả lời nằm sẵn ở đó, không cần một chữ nào. Mỗi dải rộng đúng theo lưu lượng của nó. Bạn có thấy dải rộng nhất đi đâu không? Nó không ra cổng. Nó quay đầu và trở lại.

Người nấu bếp vẫn làm thế mà không gọi tên. Nấu một nồi canh, đến tối còn nửa nồi. Chẳng ai đổ đi. Canh được cất vào tủ lạnh, hôm sau đun sôi lại và cho thêm rau tươi. Nhà máy nào đưa phần còn thừa về lại chỗ bắt đầu thì có thể dùng một thiết bị phản ứng kém mà vẫn lãng phí rất ít.

::: figure fig:rec-three-views-loop {fig=t1-05-three-views-loop width=1}
Một đường ống quay ngược lại, nhìn theo ba cách: điều bạn thấy trong nhà máy, thứ đi vòng bên trong, và điều ghi trong sổ tại chỗ hai dòng gặp nhau.
:::

Nhưng nồi canh ấy có một điều rắc rối. Mỗi lần cho thêm đồ tươi là thêm một ít muối, mà muối thì không đi đâu cả. Không ai nấu nối mãi như vậy, vì canh sẽ thiu. Còn nếu làm được thì sau lần thứ mười, nồi canh có vị ra sao? Nhà máy cũng gặp đúng chuyện này, và chính nó quyết định phải xây nhà máy thế nào. Vì vậy chương này có hai nửa: vòng tuần hoàn tiết kiệm ra sao, và vòng tuần hoàn gom lại những gì (@fig:rec-three-views-loop).

## Mục tiêu

Học xong chương này, bạn có thể:

- phân biệt phần dùng được trong một lượt với phần cả nhà máy dùng được, và tính phần này từ phần kia;
- giải một vòng tuần hoàn bằng đường bao quanh toàn bộ và đường bao ở điểm trộn;
- nói được thứ gì sẽ tích lại trong một vòng không có lối ra cho nó;
- tìm xem phải cho ra bao nhiêu để giữ được một giới hạn cho trước, và việc ấy làm mất bao nhiêu sản phẩm;
- cho một phần của dòng đi vòng qua bên cạnh một cái hộp, và nhờ đó đạt đúng con số mình muốn.

## Bạn đã sẵn sàng chưa?

1. Hai cái hộp đứng nối tiếp, và một dòng chạy từ hộp thứ nhất sang hộp thứ hai. Đường bao quanh cả hai hộp có cắt dòng ấy không?
2. Trong 200 phân tử có 80 phân tử đã phản ứng. Đó là phần bao nhiêu?
3. $1 + \tfrac12 + \tfrac14 + \tfrac18 + \dots$ bằng bao nhiêu, nếu bạn cứ cộng mãi không dừng?

Đây là các câu trả lời. Câu 1: không, vì dòng ấy nằm trọn bên trong. Chương 3 đã vẽ đường bao này. Câu 2: 0,40, tức là 40 phần trăm. Chương 4 gọi phần này là [[conversion>|độ chuyển hoá]], kí hiệu là $X$: lượng đã dùng, chia cho lượng đi vào. Câu 3: 2. Nếu bạn chưa biết điều này, hãy đọc khung sau.

> **Một tổng không bao giờ dừng.** Lấy $S = 1 + q + q^2 + q^3 + \dots$ với $q$ nằm giữa 0 và 1. Nhân nó với $q$: $qS = q + q^2 + q^3 + \dots$. Đây vẫn là tổng ấy, chỉ thiếu số hạng đầu. Vậy $S - qS = 1$, và $S = 1/(1-q)$. Với $q = \tfrac12$ thì tổng bằng 2. Tổng này không có số hạng cuối cùng, thế mà vẫn có một giá trị, vì các số hạng nhỏ đi đủ nhanh. Chương 12 của Tập F1 dựng cả những đường cong từ các tổng có thêm mãi số hạng (@sec:apx-taylor).

## Dự đoán

Trong khí mới của nhà máy có một phần trăm argon. Argon không phản ứng với thứ gì cả. Bây giờ có người khép kín hẳn vòng tuần hoàn: chỉ ammonia được đi ra, ngoài ra không gì hết. Sau một ngày, argon chiếm bao nhiêu trong khí của vòng: vẫn một phần trăm, chừng mười phần trăm, hay mỗi lúc một nhiều hơn? Hãy viết ra câu trả lời của bạn cùng một lí do. Lời giải nằm ở @ex:rec-no-purge.
