---
title: Chất kết tủa và phân tích khối lượng
source: content/A1-quantitative-analysis/09-precipitates-and-gravimetry/index.md
source_hash: c3e270db
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:grv-opening {fig=a1-09-opening-cloud-to-weight width=1}
Cùng một cái cốc, ba lần: lúc trộn, một ngày sau, và chất rắn lấy từ đó, đã rửa và đã khô. Hình vẽ.
:::

Trong một phòng thí nghiệm, hai cái cốc đứng cạnh nhau, và cả hai trông như nước. Một nhà hoá học rót cốc này vào cốc kia. Ngay trong giây ấy, chất lỏng trong hoá trắng, như thể có ai vừa pha sữa vào.

Rồi không có gì xảy ra nữa, hay ít ra trông có vẻ thế. Nhưng một ngày sau, chất trắng đã nằm dưới đáy, và chất lỏng ở trên lại trong. Người ta có thể hứng thứ bột ấy trên giấy lọc, rửa nó, sấy khô và cân (@fig:grv-opening).

Hãy nhìn xem điều này có nghĩa là gì. Cốc thứ nhất chứa các ion chloride trong nước. Không ai nhìn thấy được một ion như thế, không ai nhặt nó lên được, và không cái cân nào có đĩa cho nó. Bây giờ chúng nằm trong một thứ bột trắng, mỗi ion có một ion bạc đi cùng, và bột nằm trên đĩa cân. Nó nặng 9,62508 g. Đó là sáu chữ số, và không màu nào, không điện thế nào cho được như vậy.

Con số này là thật. Nó có từ năm 1905. Ở Harvard, Theodore Richards và Roger Wells biến những miếng bạc đã cân thành silver chloride, rồi cân cả chất ấy. Họ không muốn biết có bao nhiêu chloride. Họ muốn biết khối lượng của *nguyên tử chlorine*, và họ tìm ra nó bằng một cái cân, một cái lọc và một cái tủ sấy.

Họ làm thế nào? Cái cân đọc chất rắn, và chỉ đọc chất rắn thôi (@fig:grv-look-here). Nó không thể biết trong đó có gì. Vì vậy mọi chuyện tuỳ vào ba điều: tất cả ion ấy đã nằm trong chất rắn, trong đó không có gì khác, và bạn biết công thức của nó.

::: figure fig:grv-look-here {fig=a1-09-look-here-first width=1}
Hãy nhìn đĩa cân trước. Cái cân đọc khối lượng của một chất rắn. Ion mà bạn hỏi đến là một phần của nó, và chỉ công thức mới nói phần ấy là bao nhiêu. Trong dải bảy động từ, chương này đứng ở ô *đo*.
:::

Phương pháp cổ nhất của phân tích hoá học trông đơn giản, vậy mà điều nào trong ba điều ấy cũng có thể hỏng. Thứ bột có màu trắng, và những thứ màu trắng trông sạch sẽ. Chúng có sạch không?

## Mục tiêu

Sau chương này bạn có thể:

- đổi khối lượng của một chất rắn thành khối lượng của một ion, và nói kết quả ấy tốt đến đâu;
- nói vì sao trộn chậm, trong những dung dịch loãng và ấm, thì cho tinh thể lớn và sạch;
- kể tên ba loại khách trong một chất rắn màu trắng, và cách chữa cho từng loại;
- vẽ đường cong của một phép chuẩn độ bằng bạc, và nói iodide, bromide và chloride rơi xuống theo thứ tự nào;
- nói khi nào phương pháp cổ nhất vẫn là phương pháp tốt nhất, và khi nào thì không.

## Bạn đã sẵn sàng chưa?

Từ Tập P2 bạn biết tích số tan. Trong nước nằm trên silver chloride rắn, hai nồng độ có một tích giữ nguyên, $K_\mathrm{sp} = 1{,}8 \times 10^{-10}$ (@law:sto-ksp). Nếu có thêm chloride đi vào thì ít bạc hơn có thể ở lại dạng tan (@sec:sto-common).

Từ Tập F2 bạn biết giấy lọc (@def:cry-filtrate) và từ khối lượng không đổi (@def:cry-constant-mass). Bạn đã gặp những dung dịch giữ nhiều hơn mức phải giữ, rồi chờ (@def:cry-supersaturated).

Chương 2 của tập này đã kể một lớp màng dung dịch ở lại trong chất rắn ướt ra sao, và một lần rửa để lại những gì (@law:sep-n-washes).

1. Nồng độ ion bạc trong nước nằm trên silver chloride tinh khiết là bao nhiêu?
2. Trong một dung dịch có 0,010 mol/L chloride, bao nhiêu bạc có thể ở lại dạng tan?
3. Một chén nung có chất rắn nặng 21,5046 g; 21,5011 g và 21,5010 g, giữa hai lần cân là một giờ trong tủ sấy. Nó đạt khối lượng không đổi lúc nào?
4. Một chất rắn giữ lại 1 mL dung dịch và được rửa bằng 9 mL. Cần bao nhiêu lần rửa để những gì trong lớp màng giảm còn một phần nghìn?

Đáp số là: $1{,}3 \times 10^{-5}$ mol/L; $1{,}8 \times 10^{-8}$ mol/L; ở lần cân thứ hai, tuy bạn chỉ biết điều đó sau lần thứ ba; ba lần rửa.

## Dự đoán

Hai nhà hoá học trộn cùng hai dung dịch, với cùng những lượng ấy, và thu được cùng một khối lượng chất rắn trắng. Một người rót dung dịch thứ hai vào trong một lần. Người kia để nó rơi từng giọt chậm và khuấy. Rồi cả hai dùng cùng một loại giấy lọc.

Trong trường hợp nào có nhiều chất rắn chạy *xuyên qua* giấy lọc hơn? Hãy chọn một:

- sau khi trộn nhanh;
- sau khi trộn chậm;
- không khác gì nhau, vì khối lượng chất rắn như nhau.

Hãy viết ra lựa chọn của bạn, cùng một câu nói lí do. @sec:grv-slow có câu trả lời.
