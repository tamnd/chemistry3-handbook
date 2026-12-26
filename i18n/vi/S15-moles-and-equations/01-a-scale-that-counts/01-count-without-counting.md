---
title: Đếm mà không đếm
source: content/S15-moles-and-equations/01-a-scale-that-counts/01-count-without-counting.md
source_hash: 80063b79
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy lại con số bạn vừa đoán. Trước khi tìm con số thật, bạn đánh dấu nó lên đường thẳng ở @fig:gra-guess-line. Mỗi bậc sang phải làm con số lớn gấp mười. Nhiều người đoán lệch một hoặc hai bậc, và chuyện đó chẳng có gì đáng xấu hổ. Không ai có sẵn cảm giác về những con số như thế.

::: figure fig:gra-guess-line {fig=s15-01-guess-line width=1}
Đường thẳng cho con số bạn đoán. Từ vạch này sang vạch kế tiếp, con số lớn gấp mười.
:::

## Cân một ít, cân tất cả, rồi chia {#sec:gra-three-steps}

Một trăm hạt gạo có khối lượng 2,0 g. Túi gạo có 1000 g. Trong túi có bao nhiêu nhúm 2,0 g? Có $1000 / 2{,}0 = 500$ nhúm, và mỗi nhúm có 100 hạt. Vậy trong túi có khoảng 50 000 hạt.

Bạn đã đếm 50 000 vật, mà chỉ có 100 hạt đi qua tay bạn. @fig:gra-three-steps vẽ con đường ấy trong ba bước.

::: figure fig:gra-three-steps {fig=s15-01-three-steps width=1}
Đếm một ít, cân chỗ đó, cân tất cả. Ô cuối cùng là một phép chia.
:::

Có một cách thứ hai để nói cùng một điều. Trước hết, hãy tìm khối lượng của một hạt:
$$ \frac{\qty{2.0}{}\ \text{g}}{100} = \qty{0.020}{}\ \text{g}. $$
Rồi hỏi xem khối lượng ấy nằm trong túi bao nhiêu lần: $1000 / 0{,}020 = 50\,000$. Bạn thích cách nào thì dùng cách đó. Từ đây trở đi, chúng ta dùng cách thứ hai, vì nó viết gọn được trong một dòng.

::: law law:gra-count-by-weight (Đếm bằng cách cân) {evidence=lab:gra-two-thousand-coins lean="none: chỉ là một phép chia; còn việc các vật giống nhau là điều ta biết qua kinh nghiệm"}
Số vật bằng khối lượng của tất cả chia cho khối lượng của một vật:
$$ N = \frac{m}{m_1}. $$ {#eq:gra-count-by-weight}
Ở đây $N$ là số vật, $m$ là khối lượng của tất cả, và $m_1$ là khối lượng của một vật.
:::

Trong tập này, $N$ luôn đếm các vật: hạt gạo, đồng xu, và sau này là phân tử. (Tập *Nguyên tử và bảng tuần hoàn* dùng cùng chữ cái ấy cho số neutron trong một nguyên tử. Việc đó đã xong rồi.)

::: example ex:gra-bag-of-coins (Một túi đồng xu)
Một cái túi buộc kín chứa những đồng xu giống nhau. Túi cùng với đồng xu có 1519 g. Một cái túi rỗng cùng loại có 15 g. Một đồng xu có 7,52 g. Trong túi có bao nhiêu đồng xu?

*Đoán.* Một đồng xu có gần 8 g, và $1600 / 8 = 200$. Vậy có khoảng 200 đồng.

*Giải.* Trước hết, hãy trừ cái túi đi: $1519 - 15 = 1504$ g. Đó chỉ là đồng xu. Rồi chia:
$$ N = \frac{1504\ \text{g}}{\qty{7.52}{}\ \text{g}} = 200. $$

*Nhìn lại.* Gam triệt tiêu với gam, còn lại một số không có đơn vị. Đếm thì phải như thế. Nếu quên trừ cái túi, bạn được 202, thừa hai đồng.
:::

::: figure fig:gra-coins-in-a-bag {fig=s15-01-coins-in-a-bag width=0.95}
Cái túi trong ví dụ. Không ai mở nó ra, mà chúng ta vẫn biết bên trong có gì.
:::

## Hãy nhìn độ chia của cân {#sec:gra-scale-step}

Vì sao chúng ta cân 100 hạt mà không cân một hạt? Hãy đặt một hạt lên cái cân ở hình mở đầu và xem chuyện gì xảy ra.

::: example ex:gra-one-grain-on-a-scale (Một hạt trên cân: hãy tìm chỗ sai)
Một bạn đọc có cái cân nhà bếp chỉ hiện gam nguyên. Bạn ấy đặt một hạt gạo lên, và cân hiện 0 g. Bạn ấy viết: "Một hạt gạo không có khối lượng. Vậy tôi cần $1000 / 0$ hạt cho một túi, và máy tính báo *lỗi*. Quy tắc này sai."

*Sai ở đâu?* Cái cân không nói rằng hạt gạo không có khối lượng. Nó nói rằng khối lượng ấy nhỏ hơn khoảng nửa gam. Cái cân không thấy hạt gạo, cũng như đứng trên tháp cao thì bạn không thấy một hạt bụi.

*Sửa lại.* Hãy cân nhiều hạt đến mức độ chia của cân không còn quan trọng. Với 1000 hạt, cân này hiện 20 g. Khi đó một hạt có $20 / 1000 = 0{,}020$ g. Muốn tìm khối lượng của một hạt thì đừng bao giờ cân một hạt.
:::

Càng nhiều hạt trên cân, con số càng tốt. @fig:gra-weigh-a-handful cho thấy điều đó với cái cân ở hình mở đầu, có độ chia 0,1 g.

::: figure fig:gra-weigh-a-handful {fig=s15-01-weigh-a-handful width=1 interactive=weigh-a-handful}
Một hạt, mười hạt và một trăm hạt trên cùng một cái cân, và điều mỗi lần cân nói về túi gạo. Trên web, bạn cho thêm hạt lên cân, và dải hẹp lại.
:::

Với 100 hạt, cân hiện 2,0 g. Khối lượng thật có thể nằm ở bất cứ đâu từ 1,95 g đến 2,05 g, vì cái cân làm tròn. Với cả túi, điều đó có nghĩa là từ 48 800 đến 51 300 hạt. Vậy "khoảng 50 000" là câu trả lời trung thực, còn "đúng 50 000" thì không.

Còn một lí do nữa để cẩn thận. Loại gạo này không giống loại gạo kia. Trong một nghiên cứu, 1000 hạt của tám loại gạo ở một khu chợ tại Kyrgyzstan có từ 19,7 g đến 27,2 g [@nadvornikova2018]. Với loại nặng nhất, một túi 1 kg chỉ có 36 800 hạt. Vậy hãy đếm và cân thứ gạo trong túi *của bạn*.

## Đi thêm một bước: khi các vật không giống hệt nhau {#sec:gra-spread}

Không có hai hạt gạo nào giống hệt nhau. @fig:gra-not-all-the-same cho thấy sáu mươi hạt. Hạt nhẹ nhất có 14 mg, và hạt nặng nhất có 26 mg. Một miligam, 1 mg, là một phần nghìn gam.

::: figure fig:gra-not-all-the-same {fig=s15-01-not-all-the-same width=0.95}
Khối lượng của sáu mươi hạt riêng lẻ, mỗi hạt một chấm. Chúng tôi dùng máy tính để tạo ra các con số này, với độ phân tán giống như độ phân tán đã đo được cho kích thước hạt gạo [@nadvornikova2018]. Đường kẻ là trung bình, 20 mg.
:::

Giả sử bạn cân một hạt trên một cái cân tinh, và tình cờ nó có 16 mg. Khi đó bạn tính ra 62 500 hạt cho cả túi. Con số ấy lệch xa. Với nhiều hạt thì hạt nhẹ và hạt nặng gần như bù trừ nhau. @fig:gra-spread-gets-small cho thấy chuyện đó diễn ra nhanh đến đâu.

::: figure fig:gra-spread-gets-small {fig=s15-01-spread-gets-small width=1}
Khối lượng trung bình của một hạt, tìm từ 1 hạt, từ 10 hạt và từ 100 hạt. Mỗi chấm là một lần thử, và mỗi cột có bốn mươi lần. Máy tính đã chọn các hạt.
:::

Trong hình có một quy luật. Khi số hạt nhiều gấp 100 lần, độ phân tán của trung bình nhỏ đi khoảng 10 lần. Quy luật này đúng khi bạn bốc từng hạt mà không nhìn. Nếu bạn chỉ chọn những hạt dài và đẹp, thì một triệu hạt cũng không giúp gì.

::: check chk:count-without-counting
1. @fig:gra-check-nails có một hộp đinh. Trong hộp có bao nhiêu cái đinh?
2. Một túi có những viên bi giống nhau, nặng 480 g, không kể túi. Bốn viên bi có 24 g. Trong túi có bao nhiêu viên bi?
3. Hãy kể hai điều phải đúng thì bạn mới được đếm bằng cách cân.
4. Một cái cân thư hiện 0 g cho một cái lông vũ. Bạn có thể tìm khối lượng của cái lông vũ bằng cân này không? Bạn có cả một cái gối đầy lông vũ.
:::

::: figure fig:gra-check-nails {fig=s15-01-check-nails width=0.85}
Dùng cho câu 1. Trước hết là hộp rỗng trên cân, rồi mười cái đinh, rồi cả hộp đầy.
:::
