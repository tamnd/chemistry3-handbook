---
title: Chậm thì khó thấy
source: content/A1-quantitative-analysis/14-quality/03-slow-is-hard-to-see.md
source_hash: c0c936cf
translator: agent:vi-2026-12
reviewed_by: ""
---

Một báo động ở ba độ lệch chuẩn tìm ra cái bình lấy nhầm và cái pipette bị quên. Đó là những sai lệch lớn, và chúng đến từ ngày này sang ngày kia. Nhưng một chai base không mất độ mạnh của nó trong một đêm. Biểu đồ làm được gì với một điều chậm chạp?

## Mười hai năm của một quả kilôgam {#sec:qua-kilogram}

@fig:qua-kilogram có đủ 217 giá trị của trang đầu. Mỗi điểm là hiệu giữa hai quả kilôgam chuẩn, như cái cân tìm thấy trong một ngày. Đường giữa và các giới hạn lấy từ 99 giá trị cho đến hết năm 1984, và sau đó không ai động đến chúng nữa.

::: figure fig:qua-kilogram {fig=a1-14-kilogram-twelve-years width=1}
Một phép kiểm tra trên quả kilôgam, 217 giá trị từ tháng 11 năm 1975 đến tháng 6 năm 1988, với các giới hạn từ những năm cho đến hết 1984. Số 0 là trung bình của những năm ấy. Số liệu: [@nistcontrol2012].
:::

Hãy nhìn phần bên phải. Bạn có dừng công việc không? Vào ngày nào? Bạn có thể tự thử mình trong @fig:qua-cover, nơi bạn mở dần từng năm.

::: figure fig:qua-cover {fig=a1-14-cover-the-years interactive=cover-the-years width=1}
Vẫn biểu đồ ấy, với tương lai bị che lại. Trên bản in, bạn thấy nó vào cuối các năm 1984, 1985, 1986 và 1987. Trên bản mạng, bạn mở ra từng năm một, và bạn nói khi nào thì mình dừng. Số liệu: [@nistcontrol2012].
:::

::: example ex:qua-kilogram (Biểu đồ đã thấy gì)
*Trước đó.* 99 giá trị cho đến hết năm 1984 có độ lệch chuẩn 0,0307 mg. Vậy các giới hạn nằm cách đường giữa 0,092 mg.

*Sau đó.* 118 giá trị từ năm 1985 trở đi có trung bình cao hơn 0,0257 mg. Tính theo đơn vị của độ phân tán, đó là $0{,}0257/0{,}0307 = 0{,}84$.

*Báo động.* Trong 118 giá trị này, chỉ có 2 giá trị nằm ngoài giới hạn, một vào tháng 7 năm 1986 và một vào tháng 1 năm 1987. Một độ dịch 0,84 độ lệch chuẩn làm cho cứ 65 giá trị có 1 giá trị vượt giới hạn trên, nên chúng ta chờ đợi $118/65 = 1{,}8$. Biểu đồ đã làm điều mà một biểu đồ làm được. Độ dịch quá nhỏ đối với nó.
:::

Một độ dịch như thế ẩn mình được bao lâu? Ví dụ tiếp theo có câu trả lời cho một độ dịch bằng đúng một độ lệch chuẩn.

::: example ex:qua-slow-to-see (Chờ báo động)
Hình chuông đã đi lên một $s$. Bây giờ giới hạn trên chỉ còn cách chỗ giữa mới hai $s$. Phía trên nó có 2,28 phần trăm các kết quả, hay 1 trong 44. Giới hạn dưới cách bốn $s$, và ở đó gần như không có gì.

Vậy tính trung bình, 44 ngày làm việc trôi qua cho đến điểm đầu tiên nằm ngoài. Đó là hai tháng với những kết quả đều quá cao, và đến lúc ấy tất cả đã rời phòng thí nghiệm.
:::

## Tất cả ở một bên {#sec:qua-one-side}

Mắt bạn đã thấy một điều khác trong @fig:qua-kilogram. Ở bên phải, các điểm không nằm ngoài, nhưng phần lớn chúng nằm phía trên. Một đồng xu ra mặt ngửa chín lần liền khiến bạn phải nhìn lại đồng xu.

::: figure fig:qua-run {fig=a1-14-run-on-one-side width=1}
Chín điểm liền nhau ở một bên. Bên trái là một phương pháp yên ổn, ở đó chuyện này hiếm. Bên phải vẫn là phương pháp ấy sau một độ dịch bằng một độ lệch chuẩn. Các con số do chúng tôi đặt ra.
:::

::: example ex:qua-nine-in-a-row (Chín lần mặt ngửa)
Khi yên ổn, một kết quả nằm phía trên đường giữa với xác suất ½, như một đồng xu. Xác suất để chín kết quả liền nhau đều nằm phía trên là $(1/2)^9 = 1/512$. Tất cả đều nằm phía dưới cũng có xác suất như thế. Gộp lại là $2/512 = 0{,}39$ phần trăm.

Sau một độ dịch bằng một $s$, một kết quả nằm phía trên đường giữa cũ với xác suất 84 phần trăm. Bây giờ chín lần liền nhau có $0{,}84^9 = 0{,}21$. Điều vốn hiếm đã thành một trong năm.
:::

Khi yên ổn, quy tắc này hiếm khi lên tiếng, cũng như các giới hạn ở ba $s$, và nó nghe thấy một độ dịch chậm rõ hơn nhiều. Còn có những quy tắc khác thuộc loại này. Hai trong ba kết quả vượt đường chấm ở cùng một bên là một quy tắc, và sáu kết quả liền nhau cứ tăng hoặc cứ giảm là một quy tắc khác. Cuốn sổ tay của NIST có sáu quy tắc, và nó đòi tám kết quả ở một bên trong khi chúng ta đòi chín [@nistcontrol2012]. Nhưng mỗi quy tắc mới cũng mang đến những báo động giả của riêng nó. Nếu các giới hạn ở ba $s$ có thêm ba quy tắc như thế làm phụ tá thì biểu đồ của một phương pháp yên ổn báo động trung bình cứ 92 kết quả một lần, chứ không còn là 371 [@nistcontrol2012]. Vậy hãy chọn hai hay ba quy tắc *trước khi* bạn thấy các điểm. Ai đi tìm quy tắc sau đó thì lúc nào cũng tìm ra một quy tắc báo động.

Quả kilôgam của chúng ta có chín điểm liền nhau khi nào? Vào đầu tháng 9 năm 1986. Nhưng nếu bạn trung thực và nhìn những năm tốt bằng cùng một quy tắc thì ở đó bạn cũng tìm thấy hai dãy như thế, một dãy cao vào đầu năm 1982 và một dãy thấp vào tháng 2 năm 1984. Với 99 kết quả độc lập, chúng ta chờ đợi 0,2 dãy như thế chứ không phải 2. Vậy những năm tốt cũng có những con sóng chậm của riêng chúng. Những kết quả được đo trong cùng vài tuần chung nhau không khí, bụi và những bàn tay, và điều đó làm chúng giống nhau. Định luật một trong 370 có điều kiện "không phụ thuộc vào nhau", và ở đây điều kiện ấy không được thoả hoàn toàn. Đó không phải là lí do để vứt biểu đồ đi. Đó là lí do để tìm nguyên nhân trước khi bạn nói "độ dịch".

## Một trung bình có trí nhớ {#sec:qua-memory}

Có một cách nhìn thứ ba, và nó dùng mọi điểm cùng một lúc. Hãy lấy trung bình của những kết quả gần đây nhất. Việc ấy làm độ phân tán nhỏ đi và để độ dịch y như cũ. Nhưng những kết quả nào? Hôm qua phải nặng kí hơn năm ngoái.

Vậy hãy cho mỗi kết quả mới một phần năm phiếu bầu, và để quá khứ giữ phần còn lại (@fig:qua-memory):
$$ z_\text{mới} = \qty{0.2}{}\,x + \qty{0.8}{}\,z_\text{cũ}. $$ {#eq:qua-memory}
Nó bắt đầu ở đường giữa, $z = \bar{x}$. Khi ấy kết quả của hôm qua có trọng số $0{,}2 \times 0{,}8 = 0{,}16$, kết quả của hai ngày trước có 0,128, và cứ thế. Sau hai tuần, một kết quả gần như không còn gì. Các nhà thống kê gọi nó là trung bình trượt có trọng số giảm theo hàm mũ, còn chúng ta gọi nó là trung bình có trí nhớ.

::: figure fig:qua-memory {fig=a1-14-mean-with-a-memory width=1}
Ai có phiếu trong trung bình có trí nhớ. Kết quả mới nhất có một phần năm, và mỗi kết quả cũ hơn có 0,8 lá phiếu của kết quả ngay sau nó. Tất cả các phiếu cộng lại bằng 1.
:::

Một trung bình như thế phân tán ít hơn một kết quả đơn lẻ, theo hệ số $\sqrt{0{,}2/1{,}8} = 1/3$. Bạn có thể tự suy ra điều này trong @exr:qua-memory-derive. Vậy các giới hạn của nó hẹp hơn ba lần: chúng cách đường giữa *một* $s$ chứ không phải ba. Còn một độ dịch kéo dài thì đi qua trọn vẹn.

@fig:qua-memory-step có quả kilôgam với trung bình này, bắt đầu ở đường giữa vào ngày đầu tiên của năm 1985. Trong 47 của 118 trường hợp, nó nằm ngoài các giới hạn của mình, chia thành năm đoạn, dài nhất là 15 phép đo.

::: figure fig:qua-memory-step {fig=a1-14-memory-finds-the-step width=1}
Quả kilôgam từ năm 1985 trở đi, và trung bình có trí nhớ. Các giới hạn của nó rộng bằng một phần ba các giới hạn cho một điểm đơn lẻ. Nó ra khỏi chúng lần đầu tiên vào tháng 7 năm 1986. Tính từ [@nistcontrol2012].
:::

Hãy cẩn thận với hình này, vì thật dễ kể một câu chuyện hay hơn câu chuyện thật. Trung bình có trí nhớ ra khỏi các giới hạn lần đầu tiên vào tháng 7 năm 1986. Đó là một phép đo sau khi điểm đơn lẻ đầu tiên nằm ngoài. Vậy nó không nhanh hơn. Thế thì được lợi gì? Một điểm đơn lẻ nằm ngoài hỏi: "Có phải đây là một ngày xấu không?" Người ta làm lại lần hiệu chuẩn, giá trị mới là tốt, và họ làm tiếp. Trung bình có trí nhớ thì ra ngoài, trở vào trong ba phép đo, rồi nằm ngoài mười một lần liền. Nó nói: "Đây không phải là một ngày. Chỗ giữa đã xê dịch."

Với một độ dịch bằng một $s$, ta cũng đếm được thời gian tiết kiệm. Tính trung bình, các điểm đơn lẻ cần 44 ngày, còn trung bình có trí nhớ cần 11. Và báo động giả của nó hiếm hơn, khoảng một lần trong 560 ngày.

Còn vì sao quả kilôgam xê dịch? Cuốn sổ tay nêu những gì có thể: một trong hai quả kilôgam chuẩn đã thay đổi, hoặc cái cân đã thay đổi [@nistcontrol2012]. Trang ấy không nói đó là cái nào. Một biểu đồ cho bạn biết *rằng có chuyện* và *khi nào*, chứ không bao giờ cho biết *vì sao*. Muốn biết vì sao, bạn cần những ghi chú ở lề.

## Bốn tín hiệu {#sec:qua-four-signals}

@fig:qua-signals gom lại những gì bây giờ bạn có. Hãy đọc từng biểu đồ với câu hỏi: cái gì có thể gây ra điều này?

::: figure fig:qua-signals {fig=a1-14-four-signals width=1}
Bốn tín hiệu và một nguyên nhân thường gặp cho mỗi tín hiệu. Các con số do chúng tôi đặt ra.
:::

- **Một điểm nằm ngoài, và sau đó yên ổn.** Một lần sơ suất trong một ngày: một cái bình lấy nhầm, một bọt khí, hai mẫu bị đổi chỗ.
- **Một bước nhảy.** Từ một ngày trở đi, mọi điểm nằm cao hơn hoặc thấp hơn. Ngày ấy có gì đó được thay: một chất chuẩn mới, một chai mới, một thiết bị vừa sửa. Hãy xem trong cuốn sổ.
- **Một con dốc.** Mỗi tuần thêm một chút. Có gì đó đang già đi: một base hấp thụ carbon dioxide (@sec:std-carbon-dioxide), một cái đèn, một mẫu kiểm soát đang khô dần. Đúng thế, chính mẫu kiểm soát cũng có thể là thứ thay đổi.
- **Phân tán rộng hơn, với cùng một đường giữa.** Có gì đó đã lỏng ra: một đầu hút bẩn, một bàn tay mới, một căn phòng không có máy điều hoà.

::: check chk:qua-which-signal
@fig:qua-check-signals có bốn biểu đồ và bốn câu chuyện.

1. Câu chuyện nào thuộc về biểu đồ nào?
2. Với câu chuyện về mẫu kiểm soát bị khô dần: biểu đồ đi lên hay đi xuống, nếu chất phân tích ở lại trong chai còn nước thì đi mất?
3. Một phòng thí nghiệm mỗi tháng dùng một chai kiểm soát mới và vẽ mọi tháng lên một biểu đồ. Việc đó có thể cho tín hiệu sai nào?
:::

::: figure fig:qua-check-signals {fig=a1-14-check-which-signal width=1}
Dùng cho phần kiểm tra. Bốn biểu đồ, và bốn câu chuyện theo một thứ tự khác. Các con số do chúng tôi đặt ra.
:::
