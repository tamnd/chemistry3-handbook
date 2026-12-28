---
title: Từ cái bao đến cái thìa
source: content/A3-instrumental-analysis/12-sample-preparation/02-from-a-sack-to-a-spoon.md
source_hash: 70843007
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cái bao không phải là một thứ đồng đều {#sec:pre-sack}

Hãy mở bao ra nhìn. Có lá nguyên, lá vỡ, mẩu cọng và, ở tận dưới, bụi nâu. Cái bao đi xe tải đến đây, và mỗi lần xóc lại làm những phần nhỏ lọt qua khe giữa những phần lớn (@sec:qst-divide). Lượng caffeine trong các phần ấy có khác nhau không? Bạn không biết. Và chừng nào còn chưa biết thì một nắm lấy ở trên mặt chỉ là một lời đoán.

Vậy người ta làm cho cái bao nhỏ đi theo một cách công bằng với mọi phần của nó. @fig:pre-quarter vẽ cách làm cũ mà bạn đã gặp trong A1. Đống trà được ép dẹt rồi cắt như cắt bánh. Hai góc phần tư đối diện bỏ đi, hai góc kia trộn lại thành đống tiếp theo. Mỗi vòng, khối lượng còn một nửa.

::: figure fig:pre-quarter {fig=a3-12-quarter-the-heap width=1}
Một đống được chia hai lần. Hạt to và hạt nhỏ nằm thành vòng, và mỗi góc phần tư đi từ giữa ra đến mép. Vậy vòng nào nó cũng có phần.
:::

Từ 25 kg đến 500 g cần bao nhiêu vòng? Sau năm vòng còn 0,78 kg, sau sáu vòng còn 0,39 kg. Vậy hãy dừng sau năm vòng, trộn đống ấy thêm một lần nữa rồi lấy 500 g. Đó là một giờ làm việc với cái xẻng, và tính theo các hình vuông của @fig:pre-errors thì một giờ ấy đáng giá hơn cái máy mới.

## Trong một trăm hạt có một {#sec:pre-one-in-hundred}

Bây giờ hãy cho là trộn đã hoàn hảo. Thìa nào cũng như nhau chăng? Lấy một mô hình mà bạn đếm được. Trong một bao hạt sáng màu, cứ một trăm hạt có một hạt sẫm, và chỉ hạt sẫm chứa chất ta muốn tìm.

::: figure fig:pre-three-spoons {fig=a3-12-three-spoons-three-answers width=1}
Ba thìa, mỗi thìa 200 hạt, từ cùng một bao đã trộn hoàn hảo. Tính trung bình, mỗi thìa phải có hai hạt sẫm. Vị trí các hạt do máy tính rút thăm. Một mô hình.
:::

Ba thìa ở @fig:pre-three-spoons không khớp nhau, mà không ai làm sai gì. Đó là may rủi. A1 có công thức cho may rủi ấy: với $N$ hạt, trong đó hạt sẫm chiếm phần $p$, số đếm có độ phân tán $\sqrt{(1 - p)/(Np)}$ (@eq:qst-relative).

::: example ex:pre-grains (Một thìa có 1000 hạt)
Trong một trăm hạt có một hạt sẫm. Độ phân tán của một thìa 1000 hạt là bao nhiêu, và của một thìa 10 000 hạt?

Ở thìa thứ nhất ta dự đoán có mười hạt sẫm, và
$$ \sqrt{\frac{\qty{0.99}{}}{10}} = \qty{0.31}{} . $$
Ở thìa thứ hai ta dự đoán có một trăm, và $\sqrt{0{,}99/100} = 0{,}10$. Vậy thìa thứ nhất có sai số 31 phần trăm, thìa thứ hai 10 phần trăm.

*Có hợp lí không?* Số hạt gấp mười thì sai số nhỏ đi $\sqrt{10} = 3{,}2$ lần. Hãy so với những giọt mưa trên hai mái nhà, hay với các photon của một ngọn đèn yếu. Thứ gì đến thành từng cái một cũng phân tán theo căn bậc hai của số lượng.
:::

::: figure fig:pre-grains-scatter {fig=a3-12-number-of-grains width=1}
Sai số của một thìa theo số hạt trong thìa, khi trong một trăm hạt có một hạt sẫm. Cả hai trục đi theo luỹ thừa của mười. Số liệu do tính toán.
:::

Muốn có sai số 0,5 phần trăm, tốt bằng cái máy mới, phải cần 4 triệu hạt (@fig:pre-grains-scatter). Với hạt gạo nặng 20 mg thì đó là 80 kg. Không ai khiêng chừng ấy đến cái cân. Nhưng còn một cách khác để đưa bốn triệu hạt vào một cái thìa.

## Cối xay làm cho cái thìa lớn hơn {#sec:pre-mill}

Hãy nghiền cả bao. Chất sẫm không thêm cũng không bớt, nhưng một hạt thành nhiều hạt. Nếu một hạt hẹp đi một nửa thì chiều cao và chiều sâu của nó cũng còn một nửa. Vậy khối lượng của nó còn một phần tám, và cũng cái thìa ấy chứa số hạt gấp tám lần.

::: figure fig:pre-sack-and-spoon {fig=a3-12-sack-and-spoon width=1}
Cùng một tỉ lệ chất sẫm, bên trái hạt thô, bên phải đã nghiền. Vòng tròn là cùng một cái thìa. Ở bên trái, nó bắt được một hạt sẫm hoặc không bắt được hạt nào. Một mô hình, vị trí do rút thăm.
:::

::: law law:pre-grains (Sai số của một thìa) {evidence=lab:qst-two-colours lean="none: suy ra từ độ phân tán của một số đếm, đã được dẫn ra trong A1"}
Lấy một phần từ một thứ bột trộn kĩ thì sai số của nó giảm theo một chia cho căn bậc hai của số hạt trong phần ấy. Hạt hẹp hơn mười lần thì số hạt gấp một nghìn lần. Vậy với cùng một sai số, chỉ cần một phần nghìn khối lượng là đủ.
:::

Vì thế ở đầu rất nhiều phương pháp có một cái cối xay. Cũng vì thế mà thứ tự là quan trọng: nghiền trước, rồi mới lấy thìa. Một thìa lấy trước khi nghiền thì đã mắc sai số rồi, và cối xay chỉ nghiền cái sai số ấy cho mịn hơn.

Cối xay bắt ta trả giá gì? Nó nóng lên, và thứ gì dễ bay hơi thì bay mất. Nó mở phần bên trong của mỗi hạt ra cho không khí. Nó để lại trong bột một ít thép của chính nó. Phần mềm thành bụi, và bụi là thứ mất đi đầu tiên [@harveyac21prep]. Vậy người ta nghiền mịn vừa đủ cho câu hỏi, không mịn hơn.

## Một cái máy chỉ cần rất ít {#sec:pre-small-portion}

Máy đo mới ngày càng cần ít mẫu. Tờ quảng cáo nào cũng khen điều ấy, và phần lớn là tốt thật: ít thứ phải mang, ít thứ phải hoà tan, ít chất thải. Nhưng hãy nhìn nó bằng con mắt của mục này.

::: example ex:pre-smaller-portion (Từ hai gam xuống năm miligam)
Một thứ bột có hạt 0,1 mm, và trong một trăm hạt có một hạt sẫm. Một hạt nặng khoảng 0,0005 mg. Phương pháp cũ lấy 2,0 g, còn máy mới chỉ cần 5 mg. Sai số của mỗi phần là bao nhiêu?

Phần cũ có $2000/0{,}0005 = 4$ triệu hạt, trong đó 40 000 hạt sẫm. Sai số của nó là $\sqrt{0{,}99/40\,000} = 0{,}5$ phần trăm. Phần mới có $5/0{,}0005 = 10\,000$ hạt, trong đó 100 hạt sẫm. Sai số của nó là 10 phần trăm.

*Có hợp lí không?* Phần lấy ra nhỏ hơn 400 lần, và sai số lớn hơn $\sqrt{400} = 20$ lần.
:::

Cái máy tốt hơn đã làm cho kết quả kém đi hai mươi lần! Nó đọc 5 mg của nó một cách hoàn hảo. Nhưng 5 mg ấy không còn nói thay được cho cái bao. Lối thoát không phải là một cái máy lớn hơn. Bạn vẫn lấy 2,0 g như trước và hoà tan hết. Dung dịch không có hạt, và giọt nào của nó cũng giống giọt nào. Khi ấy máy muốn lấy một micrôlít thì cứ lấy.

Cái bẫy ấy cũng chờ sẵn ở mọi nơi có một chùm tia mảnh nhìn vào một chất rắn. Một đốm ánh sáng hay tia X rộng một phần mười milimét cho bạn biết về đúng đốm ấy. Muốn biết về cả đồng xu, bạn phải nhìn nhiều đốm, hoặc một đốm rộng.

::: check chk:pre-which-spoon
@fig:pre-check-spoon vẽ ba cái bao có cùng tỉ lệ chất sẫm, và trong mỗi bao là cùng một cái thìa.

1. Thìa nào được nói thay cho bao của nó?
2. Với bao A thì làm gì sẽ có ích, và với bao B thì sao?
3. Có người lấy hai mươi thìa từ cùng một chỗ của bao B và vui vì chúng khớp nhau. Bây giờ người ấy biết điều gì?
:::

::: figure fig:pre-check-spoon {fig=a3-12-check-which-spoon width=1}
Dùng cho @chk:pre-which-spoon. A: hạt thô, trộn kĩ. B: hạt mịn, và cái bao đã bị xóc trên xe tải. C: hạt mịn, trộn kĩ. Một mô hình.
:::
