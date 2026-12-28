---
title: Không phải ion nào cũng tự do
source: content/E4-geochemistry/11-water-underground/03-not-every-ion-is-free.md
source_hash: 9ad2da13
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các ion có bạn {#sec:gwt-company}

Bản phân tích ghi "calcium 636 mg/L". Phòng thí nghiệm đã đếm mọi nguyên tử calcium. Nó không nói được từng nguyên tử đang làm gì.

Một ion calcium có hai điện tích. Nó trôi giữa những ion sulfate cũng có hai điện tích, nhưng trái dấu. Thỉnh thoảng hai ion gặp nhau và ở bên nhau một lúc, thành một cặp $\ce{CaSO4}$ ở trong nước. Cặp ấy không mang điện. Nó vẫn là chất tan, và bản phân tích vẫn đếm nó. Nhưng chừng nào cặp còn đó, ion calcium này không góp gì vào việc dựng hay nuôi một tinh thể. Với hydrogencarbonate cũng xảy ra chuyện như vậy, chỉ là yếu hơn.

::: figure fig:gwt-company {fig=e4-11-ions-in-company width=1}
Calcium trong một thứ nước có nhiều sulfate. Trong mười ion calcium, bảy ion tự do và ba ion đi thành cặp. Phòng thí nghiệm đếm được mười.
:::

Bao nhiêu ion bị giữ lại như thế? Đó là một cân bằng bình thường, có hằng số của nó. Với $\ce{Ca^2+ + SO4^2- <=> CaSO4}$ trong nước, logarit của hằng số là 2,30; với calcium và hydrogencarbonate là 1,11; với calcium và carbonate là 3,22 [@ball1991]. Điện tích lớn thì thích có bạn.

Còn một tác dụng thứ hai, tác động lên cả những ion tự do. Quanh mỗi ion có một đám mây mang điện tích trái dấu, và đám mây ấy làm cho các ion có vẻ ít hơn số thật (@def:act-ionic-strength). Hoạt độ lo phần này. Các cặp ion là phần cộng thêm.

## Một mạch nước từ thạch cao {#sec:gwt-gypsum}

Tất cả những điều ấy có đáng kể không? Hãy thử với một thứ nước thật. Jumping Springs ở New Mexico chảy ra từ các lớp thạch cao. Bản phân tích có từ năm 1949 [@hem1985, Table 15].

::: example ex:gwt-gypsum-spring (Mạch nước này đã bão hoà thạch cao chưa?)
Bản phân tích ghi 636 mg/L calcium và 1570 mg/L sulfate. Hằng số của thạch cao là $10^{-4{,}58}$. Nhiệt độ và pH không được ghi lại, nên chúng ta lấy 25 °C và pH 7.

*Lần thử đầu: chỉ có số mol.* $636/40{,}08 = 15{,}9$ và $1570/96{,}06 = 16{,}3$ mmol/L. Tích là $2{,}59 \times 10^{-4}$, logarit của nó là −3,59, và chỉ số là $-3{,}59 + 4{,}58 = +0{,}99$. Quá mức bão hoà mười lần. Ở một mạch nước đã chảy qua thạch cao từ bao đời nay ư? Khó mà tin được.

*Lần thử thứ hai: đám đông.* Nếu mọi ion trên giấy đều tự do, lực ion sẽ là 0,070 mol/L. Các cặp ở lần thử thứ ba lấy bớt đi một phần, và còn lại khoảng 0,047. Với giá trị này, @eq:act-davies cho hệ số hoạt độ 0,463 đối với các ion có hai điện tích. Cả hai ion đều có hệ số ấy, nên logarit giảm đi $2 \times 0{,}334$, và chỉ số là +0,32.

*Lần thử thứ ba: các cặp.* Bây giờ hãy đếm các cặp, một bên là calcium và magnesium, bên kia là sulfate, hydrogencarbonate và carbonate. Một chương trình nhỏ tìm ra 67,9 phần trăm calcium tự do, và 65,9 phần trăm sulfate. Hệ số $0{,}679 \times 0{,}659 = 0{,}447$ lấy đi thêm 0,35. Chỉ số là −0,02.

*Điều này có nghĩa là:* mạch nước đã bão hoà thạch cao, chính xác đến mức ta nói được. Cứ một mol calcium thì có một mol sulfate đi cùng, cũng chính xác đến mức ta nói được. Đá và bản phân tích nói khớp nhau, sau khi ta đã hỏi từng ion xem nó có tự do không.
:::

Vậy lần thử đầu sai mười lần, dù bản phân tích chẳng có gì sai.

Trong nước biển, các ion còn nhiều bạn hơn nữa. Sách hướng dẫn của một chương trình được dùng rộng rãi đã tính sẵn [@parkhurst2013]. 90 phần trăm calcium là tự do. Trong mười phần còn lại, chín phần đi với sulfate. Với ion carbonate, cứ một trăm ion chỉ có 22 ion tự do. Số còn lại đi với magnesium, calcium và natri.

::: figure fig:gwt-free {fig=e4-11-free-and-total width=1}
Calcium tự do và calcium trong các cặp, tính theo phần của số mà phòng thí nghiệm đếm được. Nước biển lấy từ sách hướng dẫn [@parkhurst2013]. Các mạch nước được tính từ những bản phân tích trong [@hem1985].
:::

## Chương trình làm gì {#sec:gwt-program}

Mười loại ion và cả chục loại cặp: làm sao tìm được tất cả cùng một lúc? Các cặp phụ thuộc vào ion tự do, ion tự do phụ thuộc vào các cặp, còn hệ số hoạt độ thì phụ thuộc vào cả hai. Ta làm theo từng vòng, như khi thử dần pH của một acid yếu.

1. Giả sử mọi ion đều tự do.
2. Tính lực ion và các hệ số hoạt độ.
3. Tính từng cặp từ hằng số của nó.
4. Lấy tổng trừ đi các cặp. Phần còn lại là tự do.
5. Quay lại bước 2, cho đến khi không còn gì thay đổi.

Chừng mười hai vòng là đủ. Cục Khảo sát Địa chất Hoa Kỳ cho dùng miễn phí những chương trình như thế, và các hằng số của chúng nằm trong những bảng ai cũng mở được [@parkhurst2013; @ball1991]. Kết quả có một dòng cho mỗi khoáng vật mà bảng biết, kèm chỉ số của nó. Nước biển được +0,68 với calcite, −0,64 với thạch cao và −2,48 với muối ăn.

::: figure fig:gwt-program {fig=e4-11-what-the-program-asks width=1}
Cái gì đi vào, chương trình có sẵn gì, và cái gì đi ra. Hai trong số các dữ liệu đưa vào là yếu.
:::

## Hai con số yếu {#sec:gwt-weak-inputs}

Chương trình không hỏi các con số của bạn có đúng không. Con số nào gây hại nhiều nhất khi nó sai?

Hãy lấy Big Spring ở Huntsville, bang Alabama. Nó chảy ra từ đá vôi, ở 16,1 °C, với pH 7,5, 48 mg/L calcium và 152 mg/L hydrogencarbonate. Chương trình của chúng tôi cho chỉ số −0,18, còn bản báo cáo ghi −0,21 [@hem1985]. Vậy mạch nước gần bão hoà. Bây giờ hãy làm hỏng bản phân tích, mỗi lần một con số.

| cái gì sai | chỉ số mới | thay đổi |
|:--|--:|--:|
| không có gì | −0,18 | |
| calcium cao hơn 5 phần trăm | −0,16 | +0,02 |
| nhiệt độ cao hơn 5 °C | −0,10 | +0,08 |
| lấy 25 °C, vì không ai ghi nhiệt độ | −0,05 | +0,13 |
| pH cao hơn 0,3 | +0,12 | +0,30 |

Table: Một mạch nước, và bốn chỗ sai.

Phòng thí nghiệm đo calcium rất tốt. Nó không có lỗi. Còn pH và nhiệt độ thì thuộc về *nơi có mạch nước*. Cái chai ấm lên trong xe, khí thoát ra qua bọt khí nhỏ nhất, và pH tăng dần. Vì thế người làm cẩn thận đo cả hai ngay tại mạch nước. Ở Cục Khảo sát Địa chất Hoa Kỳ, mãi đến cuối những năm 1960 điều này mới thành thông lệ [@hem1985]. Nhiều bản phân tích cũ có pH đo trong phòng thí nghiệm, và chỉ số tính từ một bản như thế là một số đoán có hai chữ số thập phân.

Có một nhân chứng rất hay cho chuyện này. Mạch nước Blackbird Creek ở California được đo ngay tại chỗ vào tháng 1 năm 1967, với pH 7,54. Phần nước còn lại nằm trong chai sáu tháng. Rồi phòng thí nghiệm đo lại, và pH là 8,40 [@hem1985, Table 11]. Nếu ghép calcium của ngày đầu với pH của ngày cuối, bạn được chỉ số +1,24. Riêng ngày đầu thì cho +0,42.

Nhưng cái chai còn nhiều điều để kể hơn là một pH sai. Đó là chuyện của mục sau.

::: check chk:gwt-worst-error
@fig:gwt-check-error cho thấy chỉ số của một thứ nước với ba chỗ sai có thể có.

1. Chỗ sai nào đẩy điểm qua khỏi số không?
2. Một người bạn có máy mới đo được calcium đến 0,1 phần trăm, và một pH đo bằng giấy thử, chính xác đến 0,3. Người bạn ấy biết chỉ số chính xác đến đâu?
3. Nếu chỉ được đề nghị cải thiện một thứ, bạn chọn thứ nào?
:::

::: figure fig:gwt-check-error {fig=e4-11-check-which-error-is-worst width=1}
Cho câu tự kiểm tra ở trên. Chỉ số của Big Spring, và mỗi chỗ sai đẩy nó đi bao xa.
:::
