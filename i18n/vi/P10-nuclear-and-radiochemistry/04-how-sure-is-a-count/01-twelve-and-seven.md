---
title: Mười hai và bảy
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/01-twelve-and-seven.md
source_hash: 5b06d276
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta hãy đếm lâu hơn hai phút. Ta để một chương trình làm việc ấy, vì một chương trình hứa được điều mà không hòn đá nào hứa được. Đằng sau mọi phút của nó là cùng một trung bình, 9,5 tiếng lách tách. Không có gì trôi dần, không có pin nào yếu đi, và không ai đi ngang qua.

::: figure fig:sur-hundred-minutes {fig=p10-04-hundred-minutes-of-the-same width=1}
Một trăm phút từ một nguồn đều đặn, được mô phỏng. Đường kẻ là trung bình mà chương trình được cho, 9,5. Dải đi từ 6,4 đến 12,6.
:::

## Tìm một thay đổi không hề có {#sec:sur-nothing-moved}

Hãy nhìn @fig:sur-hundred-minutes một lúc. Ở phút 16, nguồn dường như ngủ gật, chỉ có 3 tiếng. Từ phút 81 trở đi nó dường như tỉnh dậy: 4, 8, 9, 11, 13, 13. Mắt ta tìm thấy một câu chuyện trong mọi dãy số. *Nhưng ta biết là không có câu chuyện nào.* Số đếm nhỏ nhất là 3, lớn nhất là 17, và tất cả đều đến từ cùng một con số 9,5 đều đặn.

Vậy một máy đếm hiện 12 rồi hiện 7 thì không hỏng. Nếu nó *không* làm thế thì mới đáng ngờ. Một nguồn cho 9, 10, 9, 10, 9 hết phút này đến phút khác thì không phải là nguồn phóng xạ. Nó là một chiếc đồng hồ.

Cái giữ nguyên là *độ dao động*. Trong 100 phút thì có 64 phút mà số đếm nằm trong dải xám, và dải ấy rộng khoảng ba bậc về mỗi phía. Nếu bạn đếm thêm một trăm phút nữa, từng con số sẽ khác, còn dải thì vẫn thế. Sự ngẫu nhiên có một độ lớn, và độ lớn ấy tính được.

::: definition def:sur-counting-statistics (Thống kê đếm) {lean="none: tên của một ngành thống kê"}
**Thống kê đếm** là phần của thống kê cho biết số biến cố ngẫu nhiên có thể nằm cách trung bình của nó bao xa, khi mỗi biến cố đến riêng rẽ và với một xác suất không đổi.
:::

## Căn bậc hai của số đếm {#sec:sur-count-doubt}

Độ dao động lớn đến đâu? Hãy cắt phút ấy thành những lát mỏng, mỏng đến mức một lát chứa một tiếng lách tách hoặc không có tiếng nào. Một phần nghìn giây là đủ. Với mỗi lát, xác suất có một tiếng là một số rất nhỏ $p$.

::: derivation der:sur-root (Vì sao là căn bậc hai) {lean="none: một tổng trên các lát, nói bằng lời; trường hợp chính xác là của F1"}
*Ta cần:* những lát không biết gì về nhau, và một xác suất $p$ như nhau trong mọi lát.

1. Trong một lát, số đếm là 1 với xác suất $p$, và là 0 trong các trường hợp còn lại. Trung bình là $p$.
2. Một lát nằm cách trung bình của nó bao xa? Khi có tiếng, khoảng cách là $1 - p$; khi không có, là $p$. Trung bình của các bình phương là $p(1-p)^2 + (1-p)p^2 = p(1-p)$. Với $p$ rất nhỏ, đó là $p$.
3. Trong $N$ lát, các trung bình cộng lại, và số đếm trung bình là $m = Np$. Bình phương của các độ phân tán cũng cộng lại, vì các lát độc lập với nhau (@eq:sca-squares-add). Tổng của chúng cũng là $Np$.
4. Vậy bình phương của độ phân tán bằng trung bình, và độ phân tán là $\sqrt{m}$.

*Nó nói gì.* Số đếm có trung bình 9 thì dao động 3, có trung bình 10 000 thì dao động 100. Độ dao động có tăng, nhưng tăng chậm hơn số đếm.
:::

Còn một chỗ hở. Quy tắc này cần trung bình $m$, mà không ai biết nó. Tất cả những gì bạn có là một số đếm $n$. Nhưng $n$ nằm gần $m$, và khi lấy số này thay cho số kia thì căn bậc hai thay đổi rất ít. Với $m = 100$, các số đếm từ 90 đến 110 có căn từ 9,5 đến 10,5. Vậy hãy lấy căn của số mà bạn có.

::: law law:sur-square-root (Độ không chắc của một số đếm) {evidence=xp:cha-rutherford-geiger lean="none: một ước lượng từ một số đếm"}
Một số đếm gồm $n$ biến cố ngẫu nhiên có độ không đảm bảo đo chuẩn là
$$ u(n) = \sqrt{n} . $$ {#eq:sur-root}
Nó đúng cho chính số tiếng lách tách, trước khi bạn chia cho thời gian hay trừ đi bất cứ thứ gì.
:::

Điều ấy có đúng với nguyên tử thật, chứ không chỉ với một chương trình? Tập F1 có phép thử. Rutherford và Geiger nhờ hai người đếm những chớp sáng của các hạt alpha trong 2608 khoảng, mỗi khoảng 7,5 giây [@rutherford1910]. Trung bình là 3,87, và các khoảng có 0, 1, 2, 3 chớp xuất hiện đúng với tần số mà phép tính xác suất cho (@xp:cha-rutherford-geiger).

Bạn cũng có thể thử quy tắc này với một trăm phút của chúng ta. Trung bình của chúng là 9,39. Trung bình của các bình phương khoảng cách là 9,32. Hai số ấy phải bằng nhau, và chúng gần như bằng nhau.

::: example ex:sur-ten-percent (Một trăm và mười nghìn)
*Câu hỏi.* Số đếm 100 chắc đến đâu, và số đếm 10 000 chắc đến đâu?

*Một trăm.* Căn bậc hai là 10. Ta viết $100 \pm 10$. Độ không chắc là mười phần trăm.

*Mười nghìn.* Căn bậc hai là 100. Ta viết $10\,000 \pm 100$. Tính bằng số tiếng thì độ không chắc lớn gấp mười, nhưng nó chỉ là một phần trăm của số đếm.

*Nhìn lại.* Số tiếng lách tách gấp một trăm lần cho một độ không chắc nhỏ đi mười lần, tính theo phần trăm. Nếu một trăm tiếng mất một phút thì mười nghìn tiếng mất một trăm phút.
:::

Đó là câu trả lời cho phần "Dự đoán": một trăm phút. Nói chung,
$$ \frac{u(n)}{n} = \frac{1}{\sqrt{n}} . $$ {#eq:sur-relative}
Thời gian gấp bốn lần thì độ không chắc còn một nửa. *Chút chắc chắn cuối cùng bao giờ cũng đắt nhất.*

::: figure fig:sur-longer {fig=p10-04-longer-is-surer width=1 interactive=longer-is-surer}
Độ không chắc tính bằng phần trăm theo số tiếng lách tách, tính bằng @eq:sur-relative. Trong hình động, bạn chọn tốc độ đếm và thời gian. Cả hai trục đi theo luỹ thừa của mười.
:::

::: pitfall pit:sur-root-of-a-rate (Lấy căn của số tiếng, đừng bao giờ lấy căn của một tốc độ đếm)
Một nguồn cho 1000 tiếng trong 10 phút. Tốc độ đếm là 100 mỗi phút. Độ không chắc của nó có phải là $\sqrt{100} = 10$ mỗi phút không?

Không. Máy đếm đã ghi 1000 tiếng, và căn của số ấy là 32. Hãy chia cả hai cho thời gian: $100 \pm 3{,}2$ mỗi phút. Căn bậc hai cần con số trần trụi của những thứ đã được đếm. Một tốc độ đếm đã quên mất bạn đợi bao lâu, nên nó không thể biết bạn chắc đến đâu. Vì vậy một bản báo cáo tốt cho cả số đếm lẫn thời gian, chứ không chỉ cho tốc độ.
:::

## Hai số ấy có khác nhau không? {#sec:sur-same-or-not}

Trở lại với hòn đá. Ta có $12 \pm 3{,}5$ và $7 \pm 2{,}6$. Hiệu là 5, và độ không chắc của nó là $\sqrt{12 + 7} = 4{,}4$. Một hiệu cỡ bằng độ không chắc của nó thì chẳng nói lên điều gì. Hai phút ấy khớp với nhau.

Vậy phút nào đúng? Không phút nào, mà cũng không phút nào sai. Điều tốt nhất bạn làm được là dùng cả hai. Trong hai phút có 19 tiếng, nên tốc độ đếm là $9{,}5 \pm 2{,}2$ mỗi phút. Phút thứ hai không làm hỏng phút thứ nhất. Nó làm cho phút ấy tốt hơn.

Một hiệu phải lớn đến đâu? Người làm vật lí và hoá học muốn thấy ít nhất hai lần độ không chắc rồi mới nhướng mày, và ba lần rồi mới nói đến một phát hiện. Hãy nhớ "hai lần" nghĩa là gì. Khi không có gì thay đổi, cứ khoảng hai mươi cặp vẫn có một cặp chênh nhau nhiều hơn thế. *Ai so một trăm cặp thì sẽ gặp chừng năm cặp như vậy, và cả năm đều là may rủi.* Ta sẽ trở lại chuyện này trong phần bài tập.

::: figure fig:sur-check-same {fig=p10-04-check-same-or-changed width=1}
Dùng cho các câu hỏi tự kiểm tra. Hai cặp số đếm kèm độ không chắc, tự nghĩ ra.
:::

::: check chk:sur-twelve-and-seven
1. Trong @fig:sur-check-same, cặp thứ nhất là 25 và 36, cặp thứ hai là 400 và 520. Với cặp nào thì bạn nói rằng có gì đó đã thay đổi? Hãy dùng các độ không chắc.
2. Một máy đếm hiện 400 sau 5 phút. Hãy cho số đếm kèm độ không chắc, rồi cho tốc độ đếm kèm độ không chắc.
3. Một người bạn đếm cùng một nguồn trong mười phút. Phút nào cũng ra đúng 50. Bạn nghĩ gì về máy đếm ấy?
4. Bạn muốn độ không chắc chỉ còn một nửa so với sau một giờ. Bạn phải đếm tất cả bao lâu?
:::
