---
title: Chiều dài, vị trí và màu sắc
source: content/F5-programming-and-data-for-chemists/04-plots/03-length-place-and-colour.md
source_hash: b20d89be
translator: agent:vi-2026-12
reviewed_by: ""
---

Thang đo cho bạn một vị trí. Bạn vẽ gì ở đó? Một cái cột, một điểm, một hình tròn, một mảng màu? Các con số vẫn thế, nhưng với mỗi thứ, mắt làm một việc khác.

## Bốn cách cho thấy số này gấp đôi số kia {#sec:plt-four-ways}

Hãy lấy tay che các con số trong @fig:plt-four-ways. Trong mỗi ô, thứ thứ hai lớn gấp mấy lần thứ thứ nhất?

::: figure fig:plt-four-ways {fig=f5-04-length-place-area width=1}
Hai số 1 và 2, vẽ bốn lần: thành chiều dài, thành vị trí trên trục, thành diện tích và thành độ đậm của màu.
:::

Với cột và điểm, bạn thấy ngay. Với hình tròn thì khó hơn, và có thể bạn đoán chưa tới hai lần. Với màu, bạn nói được màu thứ hai đậm hơn, nhưng ở đó chữ "gấp đôi" không có nghĩa.

Người ta đã đo chuyện này. Hai nhà nghiên cứu cho người xem những biểu đồ nhỏ và hỏi thứ nhỏ bằng bao nhiêu phần của thứ lớn. Mỗi biểu đồ có năm mươi người trả lời. Câu trả lời tốt nhất khi cả hai thứ là vị trí dọc theo cùng một trục. Chiều dài không có chung điểm đầu thì kém hơn, và diện tích là kém nhất [@heer2010]. Một phần của nghiên cứu ấy lặp lại một nghiên cứu cũ hơn, và ở đó vị trí cũng đứng trên chiều dài như vậy.

Thế là ta có quy tắc đầu tiên. Hãy cho con số quan trọng nhất một vị trí trên trục, và để dành diện tích với màu sắc cho những gì chỉ cần đọc áng chừng.

## Cột là một chiều dài {#sec:plt-bar}

Vì sao đồ thị của công ty kia đánh lừa ta, trong khi cột nào cũng dừng ở đúng con số? Vì không ai đọc một cái cột ở đỉnh của nó. Ta thấy cả cái cột, và ta so cả cột này với cả cột kia.

::: example ex:plt-cut-bar (Hai cái cột ở trang đầu)
Các con số là 102 và 100. Trục bên trái của @fig:plt-opening bắt đầu ở 98.

*Chiều dài:* $102 - 98 = 4$ và $100 - 98 = 2$. Vậy cột thứ nhất dài gấp $4/2 = 2$ lần.

*Con số:* $102/100 = 1{,}02$. Số thứ nhất lớn hơn 2 phần trăm.

Mực in nói 2, bảng số nói 1,02. Khi trục bắt đầu từ 0, hai chiều dài là 102 và 100, và cả hai nói cùng một điều.
:::

::: law law:plt-bar-from-zero (Cột bắt đầu từ số không) {lean="none: một quy tắc khi vẽ; bước lí luận phía sau là một phép chia"}
Một cái cột cho thấy con số của nó bằng chiều dài. Hai cột chỉ có cùng tỉ số với hai con số khi cả hai bắt đầu từ số không. Vậy trục của cột phải bắt đầu từ số không, nếu không thì đừng vẽ cột.
:::

Bạn có thể xem lời nói dối lớn lên ra sao. Với một trục bắt đầu ở $f$, tỉ số của hai chiều dài là $(102 - f)/(100 - f)$. Tại $f = 50$ nó là 1,04, tại 90 là 1,2, và tại 95 là 1,4. Tại 98 nó là 2, và tại 99 là 3. Càng gần 100 nó càng lớn, không có giới hạn.

::: figure fig:plt-lift {fig=f5-04-lift-the-floor width=1 interactive=lift-the-floor}
Cái sàn ở 95, và hai cột có tỉ số 7 trên 5. Trên trang mạng, bạn tự nâng cái sàn lên. Sàn ở đâu thì chất xúc tác mới trông nhanh gấp ba?
:::

Tập sách về đo lường có một vết cắt giống hệt, với hai hiệu suất (@fig:rep-columns-from-zero). Bạn gặp nó ở khắp nơi, và nhiều khi chẳng ai có ý gian dối. Một chương trình đã tự chọn trục sao cho các cột đầy khung, và không ai hỏi vì sao nó làm thế [@rougier2014, rule 5]. Nhưng người gửi đồ thị đi thì đã kí tên dưới nó.

## Điểm không cần số không {#sec:plt-point}

Giờ có người học định luật kia quá kĩ và vẽ mọi trục từ số không. Trong @fig:plt-room bạn thấy nhiệt độ của một căn phòng thành ra thế nào theo cách ấy.

::: figure fig:plt-room {fig=f5-04-points-need-no-zero width=1}
Một ngày trong một căn phòng, mười ba số đo bịa ra. Bên trái, trục bắt đầu ở 0 K. Bên phải, nó đi từ 18 °C đến 24 °C.
:::

Bên trái, mọi thứ như đứng yên. Bên phải, bạn thấy ban đêm mát và buổi chiều ấm, chênh nhau 3,5 độ. Cả hai đồ thị đều có các điểm đúng. Đồ thị bên trái trả lời một câu mà không ai hỏi, đó là căn phòng này so với một căn phòng ở độ không tuyệt đối thì ra sao.

Người ta đọc một *điểm* theo vị trí của nó giữa các vạch chia. Khoảng cách từ nó xuống trục bên dưới không có nghĩa gì, vì thế cửa sổ được phép nằm ở chỗ có dữ liệu. Các con số ở vạch chia nói cho mọi người biết chỗ ấy ở đâu.

Đó là tự do, và đi cùng với nó là một bổn phận. Bạn chọn cửa sổ thì hãy chọn theo câu hỏi. Ý nghĩ sau đây quên mất điều ấy.

::: misconception mis:plt-neutral (Đồ thị cho thấy dữ liệu đúng như nó vốn có)
*Người ta nghĩ:* con số là con số, đồ thị chỉ làm cho chúng hiện ra. Không ai cãi được với một đồ thị.

*Thật ra:* @fig:plt-neutral vẽ hai lần hiệu suất của cùng năm tuần: 71, 72, 71, 73 và 74 phần trăm. Trong cửa sổ này trông như không có gì thay đổi, trong cửa sổ kia lại như một bước tiến lớn. Cả hai đều đúng, vì cửa sổ là một lựa chọn (@sec:plt-window). Cái nào công bằng? Điều đó tuỳ vào một thứ không có trong cả hai: khi không ai làm gì thì hiệu suất thay đổi bao nhiêu? Nếu nó dao động 2 phần trăm từ tuần này sang tuần khác thì đồ thị bên trái tốt hơn. Nếu nó dao động 0,2 thì đồ thị bên phải tốt hơn. Vậy hãy cho biết độ phân tán cùng với đồ thị.

Chúng tôi đã tìm một nghiên cứu đếm xem bao nhiêu người nghĩ như thế, và không tìm được.
:::

::: figure fig:plt-neutral {fig=f5-04-error-plot-is-neutral width=1}
Năm hiệu suất bịa ra, trong hai cửa sổ. Giữa hai đồ thị không có con số nào khác nhau.
:::

## Khi chỉ có ít số đo, hãy vẽ ra tất cả {#sec:plt-few}

Ở đầu chương bạn đã phác hai đám vòng tròn. Chúng có giống nhau không? Đây là hai nhóm hợp với lời mô tả ấy.

::: example ex:plt-same-mean (Hai nhóm có cùng hai con số)
Tám số đo, tính bằng mg:

Nhóm A: 7, 8, 9, 10, 10, 11, 12, 13.

Nhóm B: 7,6; 7,8; 8,6; 8,8; 11,2; 11,4; 12,2; 12,4.

*Trung bình:* cả hai tổng đều là 80, và $80/8 = 10$.

*Độ phân tán:* trong nhóm A, các số đo cách trung bình −3, −2, −1, 0, 0, 1, 2, 3. Bình phương của chúng cộng lại được 28. Với nhóm B, các bình phương là 5,76; 4,84; 1,96 và 1,44, mỗi số có hai lần, và tổng cũng là 28. Vậy cả hai nhóm có độ lệch chuẩn $\sqrt{28/7} = 2{,}0$ mg (@eq:sca-standard-deviation).
:::

::: figure fig:plt-same-mean {fig=f5-04-same-mean-same-spread width=1}
Hai nhóm vẽ thành cột, có thanh dài một độ lệch chuẩn, và chính hai nhóm ấy vẽ thành vòng tròn. Gạch ngắn là trung bình.
:::

Vẽ thành cột, chúng là hai anh em sinh đôi. Vẽ thành vòng tròn, chúng là hai người xa lạ. Nhóm A là một đám quanh 10. Nhóm B có hai đám, và gần 10 thì hoàn toàn không có gì. Trung bình của B là một giá trị mà không mẫu nào có. Một nhà hoá học nhìn thấy B sẽ hỏi ngay: có hai chai, hai ngày, hay hai người làm? Hai cái cột không bao giờ khiến ai hỏi như thế.

::: misconception mis:plt-bar-is-group (Cái cột với vạch nhỏ của nó cho thấy cả nhóm)
*Người ta nghĩ:* cột là trung bình, vạch là độ phân tán, và có cả hai thì nhóm đã được mô tả xong.

*Thật ra:* những nhóm có hình dạng hoàn toàn khác nhau vẫn có chung hai con số ấy. Một cái cột có vạch giấu đi số lượng số đo, giấu đi việc chúng làm thành một đám hay hai, và việc có số nào nằm rất xa hay không. Bốn tác giả đã xem hết 703 bài báo trong nhóm một phần tư đứng đầu của các tạp chí sinh lí học, tất cả thuộc ba tháng đầu năm 2014. 85,6 phần trăm số bài ấy có ít nhất một đồ thị cột cho loại số liệu này. Trong ba phần tư số bài, nhóm nhỏ nhất chỉ có hai đến sáu số đo [@weissgerber2015]. Hai đến sáu vòng tròn không cần nhiều chỗ hơn một cái cột. Vậy hãy vẽ chúng ra, như ở @sec:plt-few.
:::

Còn những số đo bằng nhau thì sao? Trong nhóm A có hai số 10, và hai vòng tròn ở cùng một chỗ trông như một. Hãy dời chúng sang bên một chút, như trong @fig:plt-show-each. Ở đây vị trí theo chiều ngang không có nghĩa, nên không có gì bị làm sai lệch. Nếu có người có thể hiểu nhầm, hãy nói rõ trong chú thích.

::: figure fig:plt-show-each {fig=f5-04-show-each-point width=1}
Tám số đo, trong đó có hai số bằng nhau. Không có bước nhỏ sang bên thì bạn đếm được bảy.
:::

Còn đường nối? Một đường giữa các điểm nói rằng: "ở quãng giữa thì nó đi như thế này". Bạn được phép vẽ nó nếu bạn biết điều gì đó về quãng giữa, chẳng hạn một định luật mà bạn đã khớp.

::: misconception mis:plt-smooth-line (Đường cong mượt làm cho các điểm đẹp hơn)
*Người ta nghĩ:* sáu điểm trông nghèo nàn. Một đường cong mượt đi qua tất cả thì trông ra khoa học.

*Thật ra:* đường cong nào ghé qua mọi điểm thì cũng ghé qua mọi sai số. Trong @fig:plt-smooth, đường bên trái có hai ngọn đồi và hai thung lũng. Phẩm màu đã hai lần hiện màu trở lại dưới ánh đèn sao? Không, các số đo hơi tản ra, và chương trình đã vẽ sự tản ra ấy như thể nó là hoá học. Đường cong bên phải được tính cho một phẩm màu phai đi cùng một phần sau mỗi giây. Nó đi lệch các điểm một chút, và nó nói được một điều về phẩm màu. Nếu bạn không có một định luật như thế, hãy để các điểm như chúng vốn thế, và vẽ ra tất cả (@sec:plt-few).

Chúng tôi không tìm được nghiên cứu nào về ý nghĩ này.
:::

::: figure fig:plt-smooth {fig=f5-04-error-r-looks-good width=1}
Sáu số đo bịa ra, với một đường do chương trình vẽ gợi ý và với một đường cong được tính ra.
:::

## Ba cách để hét lên {#sec:plt-shout}

*Hai trục.* Hai đường cong trong một khung, đường này có số ở bên trái, đường kia có số ở bên phải. Mỗi thang đo được chọn tuỳ ý, vì thế muốn đặt hai đường chồng lên nhau thế nào cũng được. Trong @fig:plt-two-axes, bên trái hai đại lượng M và N đi cùng nhau như thể cái này sinh ra cái kia. Bên phải chúng tách nhau ra. Không con số nào bị đổi, chỉ một cửa sổ bị đổi. Nếu bạn muốn cho thấy hai đại lượng đi liền với nhau, hãy vẽ đại lượng này theo đại lượng kia.

::: figure fig:plt-two-axes {fig=f5-04-two-axes-one-story width=1}
Hai đại lượng bịa ra trong mười năm, vẽ hai lần. Số của M nằm ở trục bên trái, số của N ở trục bên phải.
:::

*Cái bánh.* Năm phần nằm trong khoảng từ 17 đến 23 phần trăm. Hãy nhìn cái bánh trong @fig:plt-pie rồi xếp chúng theo thứ tự. Việc này mất một lúc, vì bạn phải so các góc và các diện tích. Khi chúng là các điểm trên một đường thẳng thì thứ tự hiện ra ngay. Một cái bánh nói được "chỗ này gần bằng một nửa". Khi có hơn ba phần, hoặc khi các phần gần như nhau, nó không giúp được mấy.

::: figure fig:plt-pie {fig=f5-04-pie-against-points width=1}
Cùng năm phần ấy, vẽ thành cái bánh và vẽ thành các điểm xếp theo độ lớn.
:::

*Bức hình lớn lên.* Có người dùng giọt nước để cho thấy lượng nước đã dùng: năm ngoái 10 L, năm nay 20 L. Giọt mới cao gấp đôi, và vì giọt nước phải trông ra giọt nước nên nó cũng rộng gấp đôi. Diện tích của nó lớn gấp bốn, và đó là thứ ta nhìn thấy (@fig:plt-drops). Muốn diện tích gấp đôi thì chiều cao chỉ được tăng $\sqrt{2} = 1{,}41$ lần. Một giọt nước thật cao gấp đôi thậm chí chứa gấp tám lần. Với hình tròn cũng thế, khi chương trình lấy con số làm bán kính thay vì làm diện tích [@rougier2014, rule 7].

::: figure fig:plt-drops {fig=f5-04-area-that-shouts width=1}
Một giọt cho 10 L và hai giọt cho 20 L. Giọt đỏ có chiều cao gấp đôi, giọt xanh lục có diện tích gấp đôi.
:::

Màu sắc là cách cuối trong bốn cách, và nó có một mục riêng (@sec:plt-lightness). Trước đó ta phải nói về những cái vạch nhỏ.

::: figure fig:plt-check-which {fig=f5-04-check-which-plot width=1}
Dùng cho phần tự kiểm tra: một bảng có ba nhóm, mỗi nhóm năm số đo, và ba đồ thị của nó.
:::

::: check chk:length-place-and-colour
1. Trong ba đồ thị của @fig:plt-check-which, bạn sẽ gửi đồ thị nào, và nó cho thấy điều gì mà hai đồ thị kia giấu đi?
2. Một đồ thị vẽ pH của một con suối trong một năm thành các điểm, trên trục từ 6 đến 8. Một người bạn bảo: "Phải bắt đầu từ số không." Bạn trả lời thế nào?
3. Khối lượng của một mẫu giảm từ 50 g xuống 40 g, và được vẽ bằng cột trên một trục bắt đầu từ 30 g. Hai cột cho thấy tỉ số nào, và hai con số có tỉ số nào?
4. Một tấm bản đồ vẽ các thành phố thành hình tròn. Thành phố này đông dân gấp chín lần thành phố kia. Hình tròn của nó rộng gấp mấy lần?
:::
