---
title: Bài tập
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/exercises.md
source_hash: b85a549c
translator: agent:vi-2026-12
reviewed_by: ""
---

Số sao đếm số bước, như ở các chương khác. Để tìm $P$, hãy dùng bảng ở @sec:two-groups, hoặc bảng tính nếu bạn có. Trước khi tính, hãy nhìn các chấm hoặc các con số và nói bạn chờ đợi điều gì. Mọi con số không ghi nguồn đều do chúng tôi đặt ra.

## Những bước đầu tiên

::: exercise exr:two-titres {level=1 kind=computation}
Hai người chuẩn độ cùng một thứ giấm, mỗi người bốn lần. Người thứ nhất được trung bình 24,36 mL với $s = 0{,}05$ mL, và người thứ hai 24,47 mL với $s = 0{,}06$ mL. Hãy tìm chênh lệch, độ không đảm bảo của nó, $t$ và $\nu$. Bảng nói gì về $P$, và khoảng ở mức 95 phần trăm là bao nhiêu?
:::

::: exercise exr:two-read-ranges {level=1 kind=context views=true}
Người ta so nitrate trong bốn cặp giếng. Trong @fig:two-problem-read-ranges, một chênh lệch nằm trong vùng xám không đáng kể với ai. Khoảng nào ứng với câu nào?

- *Thứ nhất.* Có chênh lệch, và nó đáng kể.
- *Thứ hai.* Có chênh lệch, và nó quá nhỏ để đáng kể.
- *Thứ ba.* Xét về mọi mặt thực tế, hai giếng như nhau.
- *Thứ tư.* Chúng tôi chưa nói được gì.

Trong những câu nào thì $P$ dưới 0,05?
:::

::: figure fig:two-problem-read-ranges {fig=f3-08-problem-read-ranges width=0.8}
Cho @exr:two-read-ranges. Bốn chênh lệch với khoảng của chúng ở mức 95 phần trăm.
:::

::: exercise exr:two-crowds {level=1 kind=context views=true}
@fig:two-problem-crowds có bốn cặp nhóm. Một cặp có $t = 0{,}5$ và một cặp có $t = 8{,}1$. Hai cặp còn lại có cùng $t$. Đó là những cặp nào, và làm sao hai hình trông khác nhau đến thế lại cho cùng $t$?
:::

::: figure fig:two-problem-crowds {fig=f3-08-problem-crowds width=1}
Cho @exr:two-crowds. Bốn lần hai nhóm, mỗi nhóm năm số đọc. Các vạch ngắn là các trung bình.
:::

::: exercise exr:two-pair-or-not {level=1 kind=context}
Các cặp hay các nhóm? Hãy cho số bậc tự do lớn nhất của mỗi kế hoạch.

1. Mười hai quả táo được bổ đôi. Một nửa của mỗi quả được nhúng vào nước chanh, và một giờ sau người ta đo xem các nửa đã thâm đến mức nào.
2. Sáu viên thuốc của một hãng và tám viên của một hãng khác tan trong nước, và có đồng hồ bấm giờ.
3. Bảy mẻ thép được gửi đến hai phòng thí nghiệm. Phòng nào cũng phân tích cả bảy.
4. Mười bình phản ứng có chất xúc tác và mười bình không có. Một đồng nghiệp xếp cả hai danh sách theo độ lớn rồi trừ từng dòng cho nhau.
:::

::: exercise exr:two-five-readings {level=1 kind=computation}
Hai mẫu nước sông ở phía trên một trang trại có 3 và 5 mg/L nitrate. Ba mẫu ở phía dưới trang trại có 4, 7 và 8 mg/L (@fig:two-problem-five-readings). Hãy tìm chênh lệch cho mỗi cách chia năm con số thành một nhóm hai và một nhóm ba. $P$ bằng bao nhiêu? Một nghiên cứu nhỏ như thế có thể có kết quả nào với $P$ dưới 0,05 không?
:::

::: figure fig:two-problem-five-readings {fig=f3-08-problem-five-readings width=0.8}
Cho @exr:two-five-readings. Hai mẫu ở phía trên trang trại và ba mẫu ở phía dưới.
:::

## Hai ý cùng một lúc

::: exercise exr:two-gas-from-gas {level=2 kind=data}
Các hợp chất của Rayleigh không phải đều cho cùng một khối lượng. Bốn số đầu ở hàng trên của bảng mở đầu chương là nitơ từ nitrogen monoxide. Hai số cuối là từ ammonium nitrite. Hãy so hai nguồn ấy. Khí này có nặng hơn khí kia không? Rayleigh nên làm gì để biết?
:::

::: exercise exr:two-two-verdicts {level=2 kind=data}
Hãy thử từng thứ thuốc ở @sec:pairs so với số không, bằng mười con số của chính nó. Bạn sẽ thấy một thứ có $P$ nhỏ còn thứ kia thì không. Một người bạn nói: "Vậy hai thứ thuốc khác nhau." Kết luận ấy đúng. Lí do có tốt không?
:::

::: exercise exr:two-iron-methods {level=2 kind=computation}
Năm mẫu nước sông được chia đôi, và người ta đo sắt bằng hai phương pháp, tính bằng mg/L (@fig:two-problem-iron-methods).

| Mẫu | 1 | 2 | 3 | 4 | 5 |
| ------------------ | ------ | ------ | ------ | ------ | ------ |
| Phương pháp cũ | 2,1 | 3,8 | 5,2 | 6,9 | 8,4 |
| Phương pháp mới | 2,4 | 4,0 | 5,6 | 7,1 | 8,8 |

Hãy thử chênh lệch theo cặp. Rồi quên các mẫu đi và thử như hai nhóm. Hãy giải thích vì sao hai giá trị $t$ khác nhau đến thế, bằng lời của @der:two-pairs.
:::

::: figure fig:two-problem-iron-methods {fig=f3-08-problem-iron-methods width=0.8}
Cho @exr:two-iron-methods. Sắt trong năm mẫu theo hai phương pháp.
:::

::: exercise exr:two-little-argon {level=2 kind=estimation}
Giả sử có người để 1 phần trăm argon lọt vào thứ nitơ mà Rayleigh điều chế từ hợp chất. Quả cầu nặng thêm bao nhiêu miligam? Còn với 0,01 phần trăm? Loạt tốt hơn của ông phân tán 0,14 mg. Cần bao nhiêu lần nạp mỗi loại để thấy được phần nhỏ hơn ấy?
:::

::: exercise exr:two-highly-significant {level=2 kind=context}
"pH của con sông ở phía dưới thị trấn cao hơn ở phía trên. Chênh lệch 0,02 là rất có ý nghĩa ($P < 0{,}001$, 3000 số đọc ở mỗi nơi)." Phép thử đã cho thấy điều gì? Còn thiếu con số nào, và bạn hỏi hai câu nào trước khi đổ lỗi cho thị trấn?
:::

::: exercise exr:two-tea-bags {level=2 kind=estimation}
Một cái máy đóng mỗi túi trà 2,00 g, và từng túi phân tán 0,08 g. Nhà máy phải nhận ra khi cái máy cho thiếu 2 phần trăm. Họ phải cân bao nhiêu túi? Và phải cân bao nhiêu túi của mỗi máy, nếu muốn thấy một chênh lệch cỡ ấy giữa hai máy? Vì sao con số thứ hai lớn hơn nhiều như thế?
:::

::: exercise exr:two-four-metals {level=2 kind=computation}
Người ta thử một loại chai mới so với thuỷ tinh. Sau một tháng, nước trong cả hai được phân tích bốn kim loại, và mỗi kim loại có một phép thử riêng với giới hạn 0,05. Thật ra hai loại chai như nhau. Khả năng có ít nhất một lần báo động nhầm là bao nhiêu? Khả năng ấy là bao nhiêu nếu năm loại chai được so với nhau về một kim loại, loại nào cũng so với mọi loại khác? Hãy coi các phép thử là không liên quan đến nhau, và cho một giới hạn an toàn cho bốn kim loại.
:::

::: exercise exr:two-price-of-a-pair {level=2 kind=derivation}
Giả sử hai thứ trong một cặp không có gì chung: $s_p = 0$. Hãy chứng tỏ rằng khi đó $N$ cặp và hai nhóm $N$ cho cùng $u$. Trong trường hợp ấy, ghép cặp phải trả giá gì? Hãy tính khoảng dài thêm bao nhiêu với $N = 5$ và với $N = 20$, biết $t_{95} = 2{,}78$ và 2,31 cho trường hợp thứ nhất, 2,09 và 2,02 cho trường hợp thứ hai. Bạn làm gì khi không chắc hai thứ ấy có gì chung không?
:::

## Cho một buổi tối dài

::: exercise exr:two-milk-thirds {level=3 kind=data}
Hãy trở lại với sữa ở @ex:two-milk. 45 hiệu (phương pháp thứ nhất trừ Gerber), xếp theo lượng chất béo trong sữa, được chia ở đây thành ba phần, mỗi phần 15, tính bằng g trên 100 mL [@possolo2015, Exhibit 45].

| Phần | chất béo trung bình | trung bình của các hiệu | $s$ của các hiệu |
| ------------------ | ------------ | ------------------ | ------------------------ |
| 15 mẫu ít béo nhất | 1,48 | $+0{,}029$ | 0,058 |
| 15 mẫu ở giữa | 2,66 | $+0{,}011$ | 0,096 |
| 15 mẫu nhiều béo nhất | 4,27 | $-0{,}041$ | 0,092 |

Hãy thử từng phần so với số không. Rồi thử phần đầu so với phần cuối. Bạn nghĩ gì về bốn giá trị $P$? Một đồng nghiệp nói: "Bạn đã nhìn hình trước rồi mới chọn phép thử." Điều đó có quan trọng không, và cách làm sạch sẽ là gì?
:::

::: exercise exr:two-two-studies {level=3 kind=context}
Hai nhóm nhà hoá học thử cùng một chất thêm vào. Nhóm thứ nhất báo cáo rằng nó làm hiệu suất tăng $2{,}0 \pm 0{,}9$ phần trăm. Nhóm thứ hai tìm được $1{,}6 \pm 1{,}0$ phần trăm và viết: "Chúng tôi không xác nhận được tác dụng ấy" (@fig:two-problem-two-studies). Một tờ báo nói rằng hai nghiên cứu mâu thuẫn nhau. Có đúng không? Hãy thử, và tìm xem cả hai cùng nói lên điều gì. (Các số sau $\pm$ là độ không đảm bảo đo chuẩn từ nhiều số đọc, nên bạn được dùng hình chuông.)
:::

::: figure fig:two-problem-two-studies {fig=f3-08-problem-two-studies width=0.8}
Cho @exr:two-two-studies. Hai mức tăng với khoảng của chúng ở mức 95 phần trăm.
:::

::: exercise exr:two-smallest-p {level=3 kind=derivation}
Bạn so hai nhóm $N$ số đọc bằng cách tráo các nhãn. Hãy chứng tỏ rằng giá trị $P$ nhỏ nhất có thể có là $2 \cdot N!\,N!/(2N)!$. Từ $N$ nào trở đi thì nó có thể dưới 0,05? Còn với các cặp, khi chỉ các dấu có thể đổi? Bạn nói gì với một người bạn có ba số đọc trong mỗi nhóm và không tin đường cong Student?
:::

::: exercise exr:two-push-of-the-air {level=3 kind=estimation}
Rayleigh cân quả cầu trong không khí của căn phòng, và không khí đẩy một vật lên với lực bằng trọng lượng của phần không khí ở chỗ của vật. Hãy tìm thể tích quả cầu từ 2,30 g nitơ ở 0 °C và 1 atm. (Ở đó một mol chiếm 22,4 L.) Lực đẩy ứng với khối lượng bao nhiêu, và gấp mấy lần chênh lệch 10,6 mg? Nó thay đổi bao nhiêu khi khí áp kế đi từ 1013 xuống 1003 hPa? Vì sao chênh lệch không chìm mất trong đó? Hãy nghĩ đến một quả cầu thứ hai.
:::

::: exercise exr:two-hundred-dollars {level=3 kind=context}
Nhãn của một loại cà phê đã khử caffeine hứa rằng caffeine chiếm nhiều nhất 0,1 phần trăm khối lượng khô. Bạn muốn kiểm tra điều đó, và bạn có 100 đô la. Một gói giá 5 đô la và một lần phân tích giá 4 đô la. Các gói khác nhau với $s = 0{,}010$ phần trăm, và một lần phân tích cũng phân tán 0,010 phần trăm. Hãy so ba kế hoạch: phân tích mỗi gói một, hai hoặc ba lần, với nhiều gói nhất mà số tiền cho phép. Kế hoạch nào cho khoảng ngắn nhất? Một kế hoạch có 14 lần phân tích. Vì sao bạn không được nói $N = 14$?
:::
