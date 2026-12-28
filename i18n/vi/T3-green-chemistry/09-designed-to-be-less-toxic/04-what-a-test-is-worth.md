---
title: Một phép thử đáng giá bao nhiêu
source: content/T3-green-chemistry/09-designed-to-be-less-toxic/04-what-a-test-is-worth.md
source_hash: 0c1badf3
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đầu chương, một phép thử chỉ vào một phân tử và kêu "có hại". Phép thử ấy khá tốt: trong 100 phân tử có hại nó tìm ra 80, và trong 100 phân tử vô hại nó cho qua 80. Trong đống phân tử nó nhìn, cứ mười phân tử thì có một phân tử có hại. Bạn được hỏi khả năng để phân tử này rốt cuộc có hại là bao nhiêu. Nếu bạn đoán 80 phần trăm thì bạn có nhiều người đoán cùng, và bạn sai.

## Câu trả lời: một câu có đáng giá khoảng 31 phần trăm {#sec:dlt-worth}

Cách nhanh để thấy điều này là thôi nghĩ bằng tỉ lệ, và đếm một nghìn phân tử.

::: figure fig:dlt-thousand-dots {fig=t3-09-thousand-dots width=1}
Một nghìn phân tử. Một trăm phân tử có hại, chín trăm phân tử vô hại, vì cứ mười thì một có hại. Phép thử tìm ra 80 trong 100 phân tử có hại và khoanh tròn chúng. Nhưng nó cũng khoanh nhầm 180 trong 900 phân tử vô hại, vì một phép thử cho qua 80 trong 100 thì khoanh 20 phân tử còn lại, và 20 phần trăm của 900 là 180. Tổng cộng nó khoanh 260. Chỉ có 80 trong 260 phân tử ấy có hại. Số tròn tự nghĩ ra.
:::

Trong 1000 phân tử, 100 phân tử có hại và 900 phân tử thì không. Phép thử khoanh 80 trong 100 phân tử có hại: đó là các báo động đúng. Nhưng một phép thử chỉ cho qua 80 trong mỗi 100 phân tử vô hại thì khoanh nhầm 20 phân tử kia, và 20 trong mỗi 100 của 900 phân tử vô hại là 180 báo động giả. Vậy phép thử khoanh tổng cộng $80 + 180 = 260$ phân tử, và chỉ 80 trong số đó thật sự có hại. Giá trị của một câu "có hại" là

$$ \frac{80}{260} = \qty{0.308}{}, $$

khoảng 31 phần trăm. Phân tử mà phép thử kêu là có hại lại có khả năng vô hại nhiều hơn là có hại. Con số này có tên.

::: definition def:dlt-predictive-value (Giá trị dự báo của một câu có) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Giá trị dự báo của phép thử** cho câu *có* là phần thật sự có hại trong số các phân tử mà phép thử gọi là có hại. Viết $f$ cho mức phép thử *tìm ra* cái hại (phần các phân tử có hại mà nó gọi là có hại), $c$ cho mức nó *cho qua* chất vô hại (phần các phân tử vô hại mà nó gọi là vô hại), và $s$ cho mức phổ biến của cái hại (phần có hại trong tất cả các phân tử). Khi ấy giá trị dự báo của một câu có là số báo động đúng chia cho số tất cả các báo động.
:::

Đưa bốn số đếm vào kí hiệu thì được quy tắc mà lần nào bạn cũng sẽ cần đến.

::: theorem thm:dlt-value-of-a-yes (Giá trị của một câu có) {lean="none: số báo động đúng chia cho số tất cả các báo động"}
Với một phép thử tìm ra phần $f$ của các chất có hại, cho qua phần $c$ của các chất vô hại, trên một đống mà phần $s$ có hại,
$$ \text{giá trị của một câu có} = \frac{f\,s}{f\,s + (1 - c)(1 - s)}. $$ {#eq:dlt-value-of-a-yes}
:::

*Vì sao.* Trong tổng số là 1, phần $s$ có hại và phép thử khoanh $f\,s$ trong đó: các báo động đúng. Phần $1 - s$ vô hại và phép thử khoanh nhầm $(1 - c)(1 - s)$ trong đó: các báo động giả. Giá trị của một câu có là số thứ nhất chia cho tổng của hai số. Đặt $f = c = 0{,}8$ và $s = 0{,}1$, bạn được $0{,}08 / (0{,}08 + 0{,}18) = 0{,}308$, đúng 31 phần trăm từ một nghìn phân tử.

::: figure fig:dlt-check-four-fields {fig=t3-09-check-four-fields width=1}
Vẫn một nghìn phân tử ấy trong bốn ô của một phép thử có hay không (@fig:det-four-fields). Theo chiều ngang là sự thật; theo chiều dọc là điều phép thử đã nói. Hai ô đúng mang dấu kiểm, hai ô sai mang dấu chéo. Câu "có hại" đáng giá số đếm ở ô trên bên trái chia cho cả hàng trên: 80 trong 260. Câu "an toàn" đáng giá số ở ô dưới bên phải chia cho cả hàng dưới: 720 trong 740. Số tròn tự nghĩ ra.
:::

## Vì sao cái hại hiếm làm cho câu có yếu đi

Thủ phạm là chữ $s$ trong công thức, và nên xem kĩ nó làm thế nào. Khi cái hại hiếm, số phân tử có hại mà phép thử có thể khoanh đúng thì ít, còn số phân tử vô hại mà nó có thể khoanh nhầm thì nhiều. Các báo động giả nhấn chìm các báo động đúng, dù phép thử tốt đến đâu. Cái hại càng hiếm thì câu có của chính phép thử ấy càng yếu.

::: figure fig:dlt-rare-makes-weak {fig=t3-09-rare-makes-weak width=1}
Một phép thử cố định, tìm ra 80 và cho qua 80 trong 100, vẽ theo mức phổ biến của cái hại. Khi cứ mười phân tử có một phân tử có hại, một câu có đáng giá 31 phần trăm. Khi cứ năm mươi phân tử mới có một, câu có của chính phép thử ấy đáng giá khoảng 7,5 phần trăm. Cái hại càng hiếm, câu có càng yếu. Tính ra từ công thức.
:::

Đây là cái bẫy của cả chương. Trong một thư viện lớn gồm các phân tử mới, những phân tử thật sự có tác động thường là một phần nhỏ, nên câu có của một lá cờ hay một chương trình hầu như yếu từ bản chất, dù công cụ ấy trông khôn đến đâu. Đó là lí do @def:dlt-structural-alert gọi dấu hiệu cảnh báo là một câu hỏi: con số đứng sau câu hỏi thường nhỏ.

## Câu "không" đáng giá hơn, nhưng nó không phải là lời hứa

Hãy xoay một nghìn phân tử ấy theo chiều kia. Phép thử gọi $720 + 20 = 740$ phân tử là an toàn, và 720 trong số đó thật sự an toàn, vì 20 phân tử nó bỏ sót chìm trong 720 phân tử nó cho qua đúng. Câu "an toàn" đáng giá $720/740$, khoảng 97 phần trăm. Chính sự hiếm hoi làm cho câu "có" yếu lại làm cho câu "không" mạnh. Nhưng hãy nhìn xem phép thử đã thêm được gì. Khi chưa thử gì, 90 trong 100 đã an toàn. Câu "không" nâng con số này lên 97.

::: figure fig:dlt-value-of-a-yes {fig=t3-09-value-of-a-yes width=1 interactive=dlt-value-of-a-yes}
Đặt mức phép thử tìm ra cái hại, mức nó cho qua chất vô hại, và mức hiếm của cái hại, rồi đọc hai giá trị. Trong mỗi trăm phân tử nó gọi là có hại, bao nhiêu phân tử thật sự có hại; trong mỗi trăm phân tử nó gọi là an toàn, bao nhiêu phân tử thật sự an toàn. Trong sách, phép thử tìm ra 80, cho qua 80, và cứ mười phân tử có một phân tử có hại; khi ấy một câu "có" đáng giá 31 và một câu "không" đáng giá 97.
:::

Vậy phép thử sắp xếp một đống, và nó không khép lại hồ sơ nào. Sau một câu *có*, khả năng có hại tăng từ 10 lên 31 trong 100, và sau một câu *không*, nó giảm từ 10 xuống khoảng 3 trong 100. Câu "có" cho biết nên nhìn vào đâu trước. Câu "không" cho biết nên nhìn vào đâu sau. Nó không nói "an toàn", vì 20 trong 100 phân tử có hại đang nằm trong đống ấy.

## Một cái mốc không làm cho cả tìm ra lẫn cho qua cùng cao

Sao không làm luôn một phép thử vừa tìm ra 99 vừa cho qua 99 trong 100? Hiếm khi được, và không bao giờ được chỉ bằng cách vặn một cái núm. Phần lớn các phép thử có một cái mốc, vượt qua đó thì chúng kêu "có hại". Trượt cái mốc để phép thử bắt được nhiều chất có hại hơn, thì nó cũng báo động nhầm ở nhiều chất vô hại hơn. Tìm ra tăng lên và cho qua giảm xuống cùng một lúc. Bạn đặt mốc ở đâu là một lựa chọn xem bạn thà mắc cái sai nào, không phải là một cách thoát khỏi cả hai.

::: figure fig:dlt-where-to-set-the-mark {fig=t3-09-where-to-set-the-mark width=1}
Một phép thử, một cái mốc. Khi cái mốc đi từ dè dặt sang hăng hái, mức tìm ra tăng, vì phép thử hăng hái bắt được nhiều cái hại hơn, và mức cho qua giảm, vì nó cũng cắm cờ nhiều phân tử vô hại hơn. Hai đường cắt nhau. Không có một cái mốc nào làm cho cả hai cùng cao. Các đường cong tự nghĩ ra, có hình dạng thường gặp.
:::

## Hai phép thử nối tiếp không cộng vào nhau

Một cái bẫy cuối cùng. Nếu một phép thử tìm ra 80 trong 100, chắc hai phép thử phải tìm ra nhiều hơn chứ? Điều đó tuỳ vào cách bạn nối chúng, và cách nối trông có vẻ dè dặt lại làm điều ngược lại. Giả sử bạn chỉ hành động với phân tử mà *cả hai* phép thử gọi là có hại, để một lá cờ lẻ loi là chưa đủ. Khi ấy một phân tử có hại chỉ bị bắt khi cả hai phép thử cùng bắt được nó, và nếu hai phép thử sai độc lập với nhau thì các mức tìm ra nhân với nhau chứ không cộng.

::: figure fig:dlt-two-in-a-row {fig=t3-09-two-in-a-row width=1}
Hai phép thử, mỗi phép thử tìm ra 80 trong 100, nối với nhau sao cho một phân tử chỉ tính là bị bắt khi cả hai cùng bắt được. Phép thử thứ nhất bắt 80 trong 100 phân tử có hại và để lọt 20. Phép thử thứ hai bắt 80 phần trăm của 80 phân tử ấy, tức là 64, và để lọt thêm 16. Nối như thế, cả cặp bắt được 64 trong 100, ít hơn 80 mà mỗi phép thử tự bắt được. Tính ra bằng 0,80 nhân 0,80, cho các phép thử sai độc lập với nhau.
:::

Vậy $0{,}80 \times 0{,}80 = 0{,}64$: hai phép thử tốt nối tiếp nhau bắt được ít chất có hại hơn từng phép thử một mình, vì phân tử lọt đi ngay khi *một* phép thử bỏ sót nó. Thứ bạn mua được là một câu có chắc hơn. Số báo động giả giảm từ 180 xuống 36, và khi ấy cứ 100 báo động có 64 báo động đúng. Nối chúng theo cách kia, hành động mỗi khi *một trong hai* phép thử cắm cờ, thì bạn bắt được nhiều cái hại hơn, nhưng số báo động giả gần như gấp đôi. Cách nào thì việc chồng các phép thử lên nhau cũng không miễn phí, và số học của một chuỗi chính là số học của ba cái cổng ở đầu chương: một chữ *và* giữa mỗi cặp, và các tỉ lệ nhân với nhau.

::: check chk:dlt-four-fields
1. Một phép thử tìm ra 90 trong 100 và cho qua 90 trong 100. Cứ hai mươi phân tử thì có một phân tử có hại. Hãy dựng một nghìn phân tử, hoặc dùng @eq:dlt-value-of-a-yes, và tìm giá trị của một câu có. Nó trên hay dưới một nửa?
2. Với chính phép thử ấy, câu "an toàn" đáng giá hơn hay kém câu "có hại"? Nói trong một câu vì sao hai câu khác nhau nhiều đến thế.
3. Một phòng thí nghiệm chạy hai phép sàng lọc độc lập và chỉ giữ những phân tử qua được cả hai. Mỗi phép cho qua 70 trong 100 phân tử thật sự an toàn. Phần nào của các phân tử thật sự an toàn còn lại sau cả hai, và phòng thí nghiệm đã trả gì cho sự dè dặt của mình?
:::
