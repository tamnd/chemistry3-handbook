---
title: Động học Michaelis-Menten
source: content/B1-biochemistry/08-michaelis-menten-kinetics/index.md
source_hash: c77b2070
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một lọ nước đường và một nhúm enzyme biết cắt đường. Bạn cho vào nhiều đường gấp mười lần, và enzyme chỉ làm việc nhanh hơn một chút. Cho nhiều gấp một trăm lần thì chẳng thay đổi gì nữa. Túi có đó, đường cũng có đó. *Vậy enzyme còn chờ gì?*

Năm 1913, ở Berlin có một bài báo ra đời với một bảng số trả lời câu hỏi ấy [@johnson2011]. Leonor Michaelis và Maud Menten đã pha năm dung dịch đường, từ loãng đến sánh. Dung dịch nào cũng nhận cùng một lượng enzyme *invertase* lấy từ men. Rồi hai người lấy mẫu, hết phút này sang phút khác, và ghi lại bao nhiêu đường đã bị cắt (@fig:mmk-opening).

::: figure fig:mmk-opening {fig=b1-08-opening-five-runs width=0.97}
Năm lần đo của năm 1913, ở 25 °C. Đi lên là lượng đường đã bị cắt, và mỗi màu là một lượng đường lúc đầu. Trong giờ đầu, các điểm của ba lần đo nằm sát nhau.
:::

Hãy nhìn đầu bên trái. Hai dung dịch loãng nhất khởi đầu chậm. Ba dung dịch kia khởi đầu gần như cùng nhau, dù dung dịch đặc nhất có nhiều đường gấp bốn lần dung dịch ở giữa. Rồi nhìn xa hơn về bên phải. Các đường cong lại, đường của dung dịch loãng cong trước.

Vậy bảng số giữ hai câu đố. Vì sao lúc đầu thôi không nhanh thêm nữa? Và vì sao đường nào cũng cong? Một định luật trả lời trọn câu đố thứ nhất và một nửa câu thứ hai. Trong đó có hai con số, và gần như bài báo nào về enzyme cũng in chúng ra. Chương này nói về việc hai con số ấy *cho biết điều gì*, làm sao rút chúng ra từ một bảng số, và bạn được phép tin chúng đến đâu.

Có thể bạn đã gặp định luật này. @sec:cat-busy dựng nó lên bằng một hiệu cắt tóc chỉ có một ghế, còn @der:hel-briggs-haldane suy nó ra từng bước. Nếu chưa gặp thì bạn cứ ở lại đây. Mục đầu tiên có đủ những gì bạn cần.

::: figure fig:mmk-three-views {fig=b1-08-three-views-invertase width=1}
Thí nghiệm năm 1913 theo ba cách nhìn. Cái người ta đọc: trong lúc đường bị cắt, mặt phẳng của ánh sáng quay ngày càng ít, và cuối cùng quay sang phía bên kia. Việc các phân tử làm: sucrose ngồi vào một cái túi và ra đi thành hai phần. Cái người ta viết: một định luật có hai con số.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói bằng lời ý nghĩa của từng phần trong định luật của Michaelis và Menten, và đọc một tốc độ từ đó mà không cần máy tính;
- tìm hai con số từ một bảng số, và nói bạn chắc về mỗi con số đến đâu;
- nói xem một enzyme làm mười lượt trong một giây, hay một trăm nghìn lượt, nghĩa là gì;
- so sánh hai cơ chất của cùng một enzyme bằng đúng con số cần dùng;
- nhìn dữ liệu và nhận ra, khi định luật không đúng nữa, điều nào trong bốn điều đã hỏng.

## Bạn đã sẵn sàng chưa?

1. Phản ứng *a* nhanh gấp đôi khi bạn gấp đôi cơ chất. Phản ứng *b* không nhanh hơn chút nào. Mỗi phản ứng có bậc mấy?
2. Người ta viết một enzyme và cơ chất của nó là E + S ⇌ ES → E + P. Trong bốn thứ ấy, thứ nào vừa sinh ra đã mất đi, suốt từ đầu đến cuối?
3. Bạn kẻ một đường qua bảy điểm. Làm sao dùng một tổng để biết trong hai đường, đường nào khớp hơn?
4. Một cái túi giữ khách của nó quá chặt. Điều đó có làm enzyme nhanh hơn không?

Ở câu 1, *a* có bậc một và *b* có bậc không theo cơ chất. Ở câu 2, đó là ES, enzyme có túi đầy. Ở câu 3, bạn lấy khoảng cách từ mỗi điểm đến đường, bình phương lên rồi cộng lại. Đường khớp hơn có tổng nhỏ hơn (@eq:fit-sum-of-squares). Ở câu 4 thì không, vì hố càng sâu thì đồi càng cao. Đó là một ý của Chương 7 trong tập này. Nếu câu 3 khó, hãy đọc @sec:fit-by-machine trước khi làm bài thực hành với bảng số năm 1913.

## Dự đoán

Một enzyme đang đầy một nửa. Bây giờ bạn đổi cơ chất từ một nửa lượng ấy thành hai lần lượng ấy, tức là nhiều gấp bốn. Tốc độ tăng lên bao nhiêu lần? Hãy chọn một: 4, 2 hay 1,3. Viết ra lựa chọn của bạn cùng một lí do. Câu trả lời ở @sec:why-more-stops-helping.
