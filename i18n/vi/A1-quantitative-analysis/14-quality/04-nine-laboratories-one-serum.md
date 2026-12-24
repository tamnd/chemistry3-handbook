---
title: Chín phòng thí nghiệm, một huyết thanh
source: content/A1-quantitative-analysis/14-quality/04-nine-laboratories-one-serum.md
source_hash: 1e6c2ab2
translator: agent:vi-2026-12
reviewed_by: ""
---

Biểu đồ của bạn yên lặng. Nó đã yên lặng suốt một năm. Như thế có nghĩa là các kết quả của bạn đúng không? Như thế có nghĩa là chúng vẫn như một năm trước. Nếu ngay ngày đầu phương pháp đã cao hơn 5 phần trăm thì đường giữa của biểu đồ cũng cao hơn 5 phần trăm, và biểu đồ bằng lòng với điều đó. Muốn thấy sai lệch này, bạn phải ra khỏi nhà.

## Cùng những chai đông lạnh {#sec:qua-one-serum}

Mùa đông năm 2013, NIST gửi huyết thanh đông lạnh có vitamin C cho những phòng thí nghiệm đo vitamin trong máu [@duewer2014]. Phòng nào cũng nhận sáu mẫu giống hệt nhau, phòng nào dùng phương pháp của phòng ấy, và phòng nào cũng gửi lại các con số của mình. Trong báo cáo có chín phòng thí nghiệm. Họ mang mã bằng chữ cái chứ không mang tên, vì không ai phải bị chê trách. Mục đích là để học hỏi.

@fig:qua-nine cho thấy họ tìm được gì trong một trong các mẫu ấy, mẫu S38:4. Cả chín phòng đo cùng một chất lỏng.

::: figure fig:qua-nine {fig=a1-14-nine-results-one-bottle width=1}
Vitamin C trong một huyết thanh, như chín phòng thí nghiệm tìm được. Đường kẻ là trung vị của cả chín. Số liệu: [@duewer2014].
:::

Trung bình là 58,4 µmol/L, và các kết quả phân tán quanh nó 6,3, hay 10,8 phần trăm. Như thế có tệ không? Trong Tập F3 bạn đã gặp một quy tắc kinh nghiệm cho việc này, cái kèn của Horwitz (@mod:man-horwitz). Huyết thanh có 10 mg vitamin này trong một lít, vậy phần khối lượng khoảng $10^{-5}$, và quy tắc chờ đợi 11 phần trăm. Chín phòng ấy làm đúng điều mà các phòng thí nghiệm thường làm (@fig:qua-horn).

::: figure fig:qua-horn {fig=a1-14-horn-with-three-points width=1}
Cái kèn của Horwitz để nhớ lại, với ba câu hỏi của mục đầu tiên trên đó. Càng ít chất thì các phòng thí nghiệm tốt càng cách xa nhau. Dấu chấm là điều chín phòng thí nghiệm đã làm. Tính từ @eq:man-horwitz và từ [@duewer2014].
:::

Nhưng có hai phòng nổi bật lên. MI có 73,3 và MJ có 62,2. Họ có cẩu thả không? Hay có gì đó trong nhà họ đẩy mọi con số về cùng một phía? Một mẫu không thể cho bạn biết. Báo cáo có một cách khôn khéo cho việc này.

## Bị dịch, bị nghiêng, bị phân tán {#sec:qua-three-errors}

Giả sử một phòng thí nghiệm đo vài mẫu có hàm lượng đã biết, và bạn vẽ điều nó tìm được theo điều có thật ở đó. Một phòng hoàn hảo nằm trên đường chéo. @fig:qua-errors có ba phòng không hoàn hảo.

::: figure fig:qua-errors {fig=a1-14-shifted-tilted-scattered width=1}
Ba phòng thí nghiệm so với sự thật. Phòng thứ nhất cộng cùng một lượng vào mọi thứ. Phòng thứ hai nhân mọi thứ với cùng một hệ số. Phòng thứ ba đúng tính trung bình và sai trong từng lần. Các con số do chúng tôi đặt ra.
:::

- *Bị dịch.* Mọi kết quả đều quá cao, hoặc đều quá thấp, với cùng một lượng. Một mẫu trắng mà không ai trừ đi làm chúng quá cao.
- *Bị nghiêng.* Mọi kết quả đều quá cao, hoặc đều quá thấp, theo cùng một *hệ số*. Một chất chuẩn yếu hơn nhãn của nó làm chúng quá cao, và một độ thu hồi dưới 100 phần trăm làm chúng quá thấp.
- *Bị phân tán.* Các kết quả chỗ này quá cao và chỗ kia quá thấp. Không có một nguyên nhân duy nhất nào đứng sau.

Hai loại đầu có một công thức. Điều tìm được, $x$, và điều có thật, $x_0$, được nối với nhau bằng một đường thẳng:
$$ x = a + b\,x_0. $$ {#eq:qua-shift-tilt}
Độ dịch là $a$, và độ nghiêng là $b$. Với một phòng thí nghiệm hoàn hảo, $a$ bằng 0 và $b$ bằng 1. Sai lệch thứ ba không có công thức nào, và đó là lí do không ai hiệu chỉnh được nó.

## Hai mẫu đã biết chữa được hai sai lệch {#sec:qua-two-controls}

Một đường thẳng có hai ẩn số, vậy hai điểm là đủ. Hai trong sáu mẫu có hàm lượng đã biết, 15,4 và 46,2 µmol/L. Chúng là các mẫu kiểm soát của cuộc so sánh. Từ đó mỗi phòng thí nghiệm có $a$ và $b$ của riêng mình, và với chúng bạn có thể đảo ngược @eq:qua-shift-tilt: $x_0 = (x - a)/b$.

::: example ex:qua-two-controls (Phòng thí nghiệm MI trở về nhà)
Với hai mẫu kiểm soát, MI tìm được 14,6 và 58,8.

*Độ nghiêng.* Điều tìm được tăng $58{,}8 - 14{,}6 = 44{,}2$. Điều có thật tăng $46{,}2 - 15{,}4 = 30{,}8$. Vậy $b = 44{,}2/30{,}8 = 1{,}435$.

*Độ dịch.* $a = 14{,}6 - 1{,}435\times15{,}4 = -7{,}5$ µmol/L.

*Mẫu.* MI tìm được 73,3. Sau khi hiệu chỉnh, đó là $(73{,}3 + 7{,}5)/1{,}435 = 56{,}3$ µmol/L. Trung vị của chín phòng là 57,2.

Con số lớn nhất trong tất cả thuộc về chỗ giữa. MI không hề cẩu thả. Phòng ấy có một phương pháp với độ nghiêng 1,44, và độ phân tán của nó nhỏ.
:::

Báo cáo đã làm điều này cho cả chín phòng (@fig:qua-mend). Trước khi hiệu chỉnh, chín phòng phân tán 10,8 phần trăm, và sau đó là 4,2 phần trăm. Trung bình đi từ 58,4 đến 56,5. (Báo cáo đã tính với nhiều chữ số hơn những gì nó in ra. Trong các hình và trong đoạn dưới đây, các giá trị đã hiệu chỉnh là của báo cáo. Trong ví dụ bên trên và trong bảng của bài thực hành số liệu, chúng tôi tính với các con số đã in, vì vậy các chữ số cuối khác nhau: 61,6 và 61,8 cho MN, hay 56,5 và 56,7 cho trung bình của cả chín.)

::: figure fig:qua-mend {fig=a1-14-two-controls-mend width=1}
Chín kết quả trước và sau khi hiệu chỉnh bằng hai mẫu đã biết. MI và MJ trở về nhà. MN thì đi xa ra. Số liệu: [@duewer2014].
:::

Bạn có thể tự tay làm việc đó trong @fig:qua-knobs. Ở đó bạn có hai núm vặn, một cho độ dịch và một cho độ nghiêng. Phòng MJ chỉ cần một trong hai: báo cáo có $a = 8{,}7$ và $b = 0{,}97$, còn các con số đã in cho 9,0 và 0,96. Mọi thứ MJ đo đều cao hơn sự thật gần như cùng một lượng, bảy đến chín đơn vị. Điều này trông giống cái gì đối với bạn?

::: figure fig:qua-knobs {fig=a1-14-turn-the-knobs interactive=turn-the-knobs width=1}
Một phòng thí nghiệm, hai mẫu kiểm soát và mẫu. Trên bản in, bạn thấy MJ trước và sau khi độ dịch được lấy đi. Trên bản mạng, bạn vặn hai núm cho đến khi cả hai mẫu kiểm soát nằm trên đường chéo, và khi ấy mẫu cho bạn biết nó là bao nhiêu. Số liệu: [@duewer2014].
:::

## Điều nó không chữa được {#sec:qua-cannot-mend}

Hãy nhìn MN trong @fig:qua-mend. Kết quả đầu của phòng này là 57,7, gần với tất cả các phòng kia. Sau khi hiệu chỉnh, nó là 61,6. Thuốc chữa đã làm nó phát bệnh. Vì sao?

Có hai lí do, và @fig:qua-cannot có cả hai. Lí do thứ nhất là ta không biết a và b rõ hơn hai kết quả kiểm soát đã sinh ra chúng. Nếu MN gặp xui với chỉ một chai kiểm soát thì sự hiệu chỉnh mang cái xui ấy vào mọi mẫu. Lí do thứ hai là vị trí của mẫu. Nó có 57, còn mẫu kiểm soát cao có 46. Vậy đường thẳng được dùng ở *ngoài* hai điểm đã định ra nó. Ở đó, một sai lệch nhỏ của độ nghiêng lớn lên. Với một mẫu ở 57, kết quả đã hiệu chỉnh phân tán gấp 1,7 lần một kết quả đơn lẻ (@exr:qua-mending-costs cho thấy cách tính). Với một phòng thí nghiệm có độ nghiêng thật thì đó là một cuộc đổi chác có lời. Với một phòng vốn đã đúng thì đó là mất mát.

::: figure fig:qua-cannot {fig=a1-14-what-two-controls-cannot width=1}
Hai trường hợp mà hai mẫu đã biết không giúp được. Bên trái là một mẫu nằm xa ngoài hai mẫu kiểm soát. Bên phải là một phòng thí nghiệm mà các kết quả là một đám mây. Các con số do chúng tôi đặt ra.
:::

Vì vậy lá thư gửi các phòng thí nghiệm đòi một điều tốt hơn sự hiệu chỉnh. Nó nói hai mẫu kiểm soát phải ra trong khoảng nào, chừng 10 phần trăm quanh giá trị đã biết. Ai nằm ngoài thì không được làm tiếp với các mẫu mà phải gọi cho viện trước [@duewer2014]. MI, MJ và NM nằm ngoài với ít nhất một mẫu kiểm soát. *Sự hiệu chỉnh là để cho một sai lệch mà bạn biết nguyên nhân và không loại bỏ được.* Mọi sai lệch khác thì bạn nên loại bỏ.

## "0,0" hay "nhỏ hơn 5"? {#sec:qua-not-found}

Một trong sáu mẫu không hề được thêm vitamin. Bạn viết gì khi không tìm thấy gì? Chín phòng làm việc đó theo ba cách (@fig:qua-not-found).

::: figure fig:qua-not-found {fig=a1-14-not-found-in-a-table width=1}
Tám phòng thí nghiệm đã viết gì về một huyết thanh không thêm vitamin, tính bằng µmol/L. Phòng thứ chín không đo nó. Hai phòng viết "0,0", và sáu phòng viết "nhỏ hơn" kèm một con số. Số liệu: [@duewer2014].
:::

Bạn muốn có câu nào trên bàn mình? "0,0" trông có vẻ nhiều hơn. Nó có một chữ số sau dấu phẩy. Nhưng không phương pháp nào có thể nói rằng ở đó không có gì. Nó chỉ có thể nói rằng ở đó có ít hơn mức nó nhìn thấy được. "Nhỏ hơn 5,2" cho bạn biết mắt của phòng thí nghiệm này tinh đến đâu, còn "0,0" thì giấu điều đó. Các tác giả của báo cáo nói một cách lịch sự: họ xem "nhỏ hơn x" là cách làm cho nhiều thông tin hơn [@duewer2014].

::: check chk:qua-who-is-who
@fig:qua-check-who có ba phòng thí nghiệm, mỗi phòng với bốn mẫu đã biết.

1. Hãy gọi tên phòng bị dịch, phòng bị nghiêng và phòng bị phân tán.
2. Với phòng nào trong ba phòng thì bạn chấp nhận một sự hiệu chỉnh từ hai mẫu kiểm soát?
3. Một phòng thứ tư dùng một chất chuẩn mà chai ghi 0,1000 mol/L, trong khi giá trị thật là 0,0950 mol/L. Nó bị dịch hay bị nghiêng? Các kết quả của nó quá cao hay quá thấp?
:::

::: figure fig:qua-check-who {fig=a1-14-check-who-is-who width=1}
Dùng cho phần kiểm tra. Điều tìm được theo điều có thật ở đó. Đường chéo là sự thật. Các con số do chúng tôi đặt ra.
:::
