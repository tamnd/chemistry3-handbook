---
title: Lên hay xuống
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/01-up-or-down.md
source_hash: 99e556d8
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nam châm nhỏ ở nhà bên cạnh {#sec:cpl-next-door}

Một hạt nhân hydrogen cảm thấy gì? Trước hết là nam châm lớn quanh ống. Rồi đám mây electron lấy đi một phần nhỏ, và đó là độ chuyển dịch. Bây giờ có điều thứ ba. Hạt nhân ở nhà bên cạnh cũng là một nam châm nhỏ.

Trong từ trường, hạt nhân hydrogen có hai trạng thái. Ở trạng thái này, nó thêm một chút vào từ trường ở hạt nhân của ta, và hạt nhân của ta trả lời ở tần số hơi cao hơn. Ta nói láng giềng đang *lên*. Ở trạng thái kia, nó lấy đi đúng chừng ấy, và câu trả lời đến ở tần số hơi thấp hơn. Láng giềng đang *xuống*. (Hai từ này gọi tên điều láng giềng làm với ta. Chúng không nói nam châm nhỏ của láng giềng chỉ về phía nào.)

Vậy một hạt nhân trả lời ở hai tần số chăng? Không. Trong một phân tử, láng giềng hoặc lên hoặc xuống, và hạt nhân của ta cho một câu trả lời. Nhưng ống chứa hơn một tỉ tỉ phân tử. Trong một nửa số đó láng giềng lên, trong nửa kia láng giềng xuống. Phổ là tổng của tất cả, và nó có hai vạch cao bằng nhau. Cái lược không phải là hình ảnh của một phân tử. Nó là kết quả đếm của rất nhiều phân tử.

Hai nửa có bằng nhau không? Gần như bằng. Một trong hai trạng thái tốn ít năng lượng hơn một chút. Ở 500 MHz và nhiệt độ phòng, trong 100 000 láng giềng có 50 002 ở trạng thái này và 49 998 ở trạng thái kia. Bạn sẽ không bao giờ thấy điều đó qua chiều cao của hai vạch. Đồng xu này công bằng.

::: definition def:cpl-spin-spin-coupling (Tương tác spin-spin) {lean="none: tên gọi của một hiệu ứng"}
Trong **tương tác spin-spin**, tần số của một hạt nhân tuỳ một chút vào trạng thái của các hạt nhân ở gần nó trong cùng phân tử. Tín hiệu của nó tách ra thành một *cái lược* gồm nhiều vạch. Những hạt nhân làm việc đó được gọi là *láng giềng* hay *bạn cặp* của nó.
:::

## Ai chuyển tin? {#sec:cpl-through-bonds}

Có thể bạn nghĩ rằng nam châm nhỏ tác dụng qua khoảng không giữa hai hạt nhân. Tác dụng trực tiếp ấy có thật, và nó còn lớn hơn nhiều. Nhưng trong chất lỏng, các phân tử lộn nhào theo mọi hướng, hàng tỉ lần trong một giây. Lúc này láng giềng đứng bên cạnh hạt nhân của ta, lúc sau nó ở phía trên. Ở bên cạnh thì nó lấy bớt. Ở phía trên thì nó thêm vào. Lấy tổng trên mọi hướng thì được 0.

Phần còn lại đi đường khác. Nó đi qua các electron của liên kết (@fig:cpl-through-the-bonds). Electron cũng là một nam châm nhỏ. Cặp electron của một liên kết có mỗi hướng một electron. Nếu hạt nhân lên, electron có hướng ngược lại ở gần nó thường xuyên hơn một chút. Khi ấy electron kia ở đầu bên kia của liên kết thường xuyên hơn một chút, và ở đó nó gặp hạt nhân kế tiếp hoặc cặp electron kế tiếp. Cứ thế, tin truyền từ cặp này sang cặp khác, và qua mỗi bước nó yếu đi.

::: figure fig:cpl-through-the-bonds {fig=a2-08-through-the-bonds width=1}
Tin đi qua ba liên kết: H đến C, C đến C, C đến H. Trong mỗi liên kết, hai electron chỉ về hai hướng ngược nhau, nên tin được chuyển tiếp. Các mũi tên chỉ một sự thiên lệch nhỏ, không phải một trật tự cố định. Hình vẽ.
:::

Với hydrogen, điều này có một kết quả tiện dụng. Từ một hydrogen đến hydrogen trên *nguyên tử carbon bên cạnh* có ba liên kết, H-C-C-H, và ở đó bạn thấy một bước rõ ràng. Qua bốn liên kết đơn, bước nhỏ đến mức phần lớn nó lẩn vào trong bề rộng của vạch. Liên kết đôi hay vòng có thể đưa tin đi xa hơn, như @sec:cpl-ring-distances cho thấy.

Hãy để ý điều gì *không* quan trọng. Bước không tuỳ vào từ trường của nam châm lớn, vì nó đến từ láng giềng. Ta sẽ dùng đến điều này.

## Hai đồng xu {#sec:cpl-two-neighbours}

Trở lại với ba vạch. Nhóm $\ce{CH3}$ của 4-ethylphenol sống cạnh một nhóm $\ce{CH2}$. Vậy mỗi hydrogen của $\ce{CH3}$ có *hai* láng giềng, và mỗi láng giềng hoặc lên hoặc xuống. Như thế có bốn trường hợp (@fig:cpl-coins).

- Cả hai lên. Hai phần thêm nhỏ cộng lại, và vạch dời trọn một bước.
- Cả hai xuống. Vạch dời trọn một bước về phía kia.
- Láng giềng thứ nhất lên, láng giềng thứ hai xuống. Chúng triệt tiêu nhau, và vạch ở lại chính giữa.
- Láng giềng thứ nhất xuống, láng giềng thứ hai lên. Chúng cũng triệt tiêu nhau.

Cả bốn trường hợp thường gặp như nhau. Nhưng hai trong số đó dừng ở cùng một chỗ. Vậy có ba vạch, và vạch giữa cao gấp đôi: 1, 2, 1.

::: figure fig:cpl-coins {fig=a2-08-neighbours-as-coins width=1}
Hai láng giềng là hai đồng xu. Vòng tròn lớn là hydrogen có tín hiệu mà bạn đang xem, và nó không có đồng xu nào. Bốn trường hợp có khả năng như nhau, và chúng dừng ở ba chỗ. Hình vẽ.
:::

Bạn đã biết cách đếm này. Đó là cách đếm của hai đồng xu (@sec:cha-triangle). Không có lực nào làm cho vạch giữa cao lên. Nó cao vì có hai cách để đến đó.

::: figure fig:cpl-three-views {fig=a2-08-three-views-triplet width=1}
Một tín hiệu dưới ba góc nhìn: bạn thấy gì trên màn hình, hai láng giềng làm gì, và bạn đếm thế nào.
:::

Ba vạch cộng lại có diện tích của ba hydrogen, như trước. Các láng giềng chia tín hiệu ra ba chỗ. Chúng không thêm gì và không lấy đi gì. Vậy trước hết hãy lấy diện tích của cả cái lược, rồi mới đếm răng của nó.

## Chính nhóm ấy thì im lặng {#sec:cpl-own-group}

Bây giờ đến chỗ mà phần lớn lỗi sai bắt đầu. Nhóm $\ce{CH3}$ có ba hydrogen. Vì sao ta không đếm chúng?

Mỗi hydrogen trong ba hydrogen ấy có thêm hai hydrogen nữa trên chính nguyên tử carbon của mình, và chúng cũng là nam châm. Nhưng chúng *tương đương* với nó. Cả ba có cùng một độ chuyển dịch. Với những hạt nhân như vậy, tương tác vẫn có, thế mà không hiện ra. Lí do không dễ nói bằng lời, và chúng tôi không giấu điều đó. Trong @sec:cpl-two-spins bạn sẽ thấy nó xảy ra: khi hai tín hiệu tiến lại gần nhau cho đến khi có cùng độ chuyển dịch, các vạch ngoài của hai cái lược mờ dần, và các vạch trong nhập thành một vạch. Lúc này hãy cứ xem đó là một quy tắc.

- Cái lược kể về *những người khác*. Nó không bao giờ đếm chính nhóm đã cho tín hiệu.
- Tín hiệu chỉ có một vạch, tức *vạch đơn*, nói rằng "nhà bên cạnh không có ai", hoặc "chỉ có những hydrogen giống hệt tôi".

Benzene là một phép thử tốt. Cả sáu hydrogen của nó đều có hydrogen ở nhà bên cạnh, thế mà phổ chỉ có một vạch, vì cả sáu tương đương với nhau.

::: check chk:cpl-lines
@fig:cpl-check-lines có bốn phân tử. Chỉ xét các láng giềng trên nguyên tử carbon kế bên.

1. Cái lược của mỗi nhóm được đánh dấu có mấy vạch?
2. Hai nhóm được đánh dấu nào có cùng một cái lược, dù một nhóm là $\ce{CH3}$ và nhóm kia là $\ce{CH2}$?
3. Có người nói: "$\ce{CH2}$ của 4-ethylphenol có hai hydrogen, nên tín hiệu của nó có hai vạch." Người ấy đã đếm cái gì? Đáng lẽ phải đếm cái gì?
:::

::: figure fig:cpl-check-lines {fig=a2-08-check-number-of-lines width=1}
Cho bài tự kiểm tra. Trong mỗi phân tử, nhóm có vòng tròn cho tín hiệu.
:::
