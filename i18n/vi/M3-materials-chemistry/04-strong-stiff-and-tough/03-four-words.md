---
title: Bốn từ không cùng một nghĩa
source: content/M3-materials-chemistry/04-strong-stiff-and-tough/03-four-words.md
source_hash: 5172bfd9
translator: agent:vi-2026-12
reviewed_by: ""
---
"Chiếc ốp này cứng như thép. Vì vậy nó bảo vệ điện thoại của bạn khỏi mọi cú rơi." Trên nhiều hộp hàng, bạn đọc được những câu như thế. Câu ấy đúng không? Bạn không nói được, và lí do không phải là bạn biết quá ít về ốp. Câu ấy dùng một từ ở chỗ cần một từ khác.

## Ba từ trên một đường cong {#sec:tou-three-words}

Lời nói hằng ngày có bốn từ cho một chất rắn tốt: *bền*, *cứng vững*, *dai* và *cứng*. Ta trộn lẫn chúng thoải mái. Trong phòng thí nghiệm, mỗi từ có phép đo riêng, và ba từ trong số đó đọc được từ cùng một đường cong.

::: figure fig:tou-three-words {fig=m3-04-three-words-on-one-curve width=1}
Cứng vững là độ dốc ở đoạn đầu, bền là điểm cao nhất, dai là diện tích bên dưới. Số liệu lấy từ [@schuster2026].
:::

*Cứng vững* là câu hỏi về những tải nhỏ: nó nhượng bộ bao nhiêu? *Bền* là câu hỏi về tải lớn nhất: nó chịu được bao nhiêu? *Dai* hỏi một điều khác. Phải tốn bao nhiêu năng lượng thì nó mới đứt đôi?

Bây giờ hãy so hai đường cong ở @fig:tou-three-words. Thép cứng vững hơn, và bền hơn. Nhưng đồng thau đi được xa hơn, và diện tích dưới đường cong của nó lớn hơn một chút. Vậy đồng thau thắng ở từ thứ ba và thua ở hai từ kia. Nếu ba từ cùng một nghĩa thì không thể có chuyện này.

## Vì sao diện tích là một năng lượng {#sec:tou-area-is-energy}

::: derivation der:tou-area (Công trong mỗi mét khối)
Một thanh có tiết diện $A$ và chiều dài $L$. Lực $F$ kéo nó dài thêm một bước nhỏ $\mathrm{d}L$.

*Công của bước ấy* là $F\,\mathrm{d}L$.

*Chia cho thể tích* $AL$ của thanh, vì ta muốn một con số thuộc về vật liệu:
$$ \frac{F\,\mathrm{d}L}{A\,L} = \frac{F}{A}\cdot\frac{\mathrm{d}L}{L} = \sigma\,\mathrm{d}\varepsilon . $$

Đó là một dải mảnh dưới đường cong, cao bằng ứng suất và rộng bằng bước của biến dạng. *Cộng mọi dải lại.* Công trong mỗi mét khối là
$$ w = \int \sigma\,\mathrm{d}\varepsilon . $$ {#eq:tou-area}
:::

*Đọc nó.* Ứng suất 1 MPa trên một biến dạng bằng 1 là một megajun trong một mét khối. Vậy diện tích ra bằng MJ/m³ khi bạn lấy ứng suất bằng megapascal và biến dạng là con số thường, không phải phần trăm.

Trên đoạn thẳng, diện tích là một tam giác có đáy $\sigma/E$ và chiều cao $\sigma$:
$$ w_\text{lò xo} = \frac{\sigma^2}{2E} . $$ {#eq:tou-spring-energy}

Phần này trả lại khi bỏ tải. Phần còn lại thì không. Nó đã xê dịch những hàng nguyên tử và biến thành nhiệt.

::: example ex:tou-area (Đếm các dải)
*Câu hỏi.* Thanh thép 4130 thứ nhất nhận bao nhiêu năng lượng trước khi đứt, và bao nhiêu trong đó thuộc về phần lò xo?

*Các dải.* Hãy cắt đường cong ở @fig:tou-three-words thành những dải rộng 5 phần trăm. Đọc ứng suất ở giữa mỗi dải. Chúng tôi đọc được 404, 445, 452, 450, 442, 419 và 368 MPa. Tổng là 2980 MPa.

*Diện tích.* Mỗi dải rộng 0,05, nên tổng là $2980\times0{,}05 = \qty{149}{MJ/m^3}$. Dải cuối không đầy, vì đường cong hết ở 34 phần trăm chứ không phải 35. Điều đó bớt đi khoảng 4. Ta được 145 MJ/m³. Máy tính dùng mọi số đọc thì tìm được 144.

*Phần lò xo.* Với $E = \qty{200}{GPa}$ và giới hạn chảy 337 MPa, @eq:tou-spring-energy cho $337^2/(2\times200\,000) = \qty{0.28}{MJ/m^3}$.

*Nhìn lại.* Lò xo chỉ giữ một phần năm trăm của tất cả. Một thứ thép chỉ được phép làm lò xo thì hầu như không nhận năng lượng nào. Một thứ thép được phép cong thì nhận rất nhiều. Vì thế đầu xe hơi được làm để gấp lại.
:::

## Bốn vật liệu cạnh nhau {#sec:tou-four-materials}

::: figure fig:tou-four-materials {fig=m3-04-four-materials width=1}
Bốn chất rắn, mỗi chất có trục riêng. Hãy nhìn các số trên trục trước khi so sánh. Số ghi trong các vùng là công tính đến cuối đường cong. Số liệu lấy từ [@schuster2026; @holthusen2026; @su2026]; đường của kính là một mô hình có môđun 70 GPa và độ bền 41 MPa, hai giá trị lấy từ bảng để định hướng [@wikipediayoungsmodulus2026; @wikipediatensilestrength2026].
:::

Nếu vẽ cả bốn trên trục của thép, cao su sẽ là một vạch nằm sát sàn, còn kính là một vạch dựng sát tường. Vậy hãy đọc @fig:tou-four-materials cho cẩn thận.

*Thép* có mỗi thứ một ít.

*Kính* đi lên thẳng như kẻ bằng thước rồi dừng lại. Không gãy khúc, không đỉnh, không chỗ thắt. Nó là lò xo đến khoảnh khắc cuối, rồi thành từng mảnh. Nó cứng vững ngang nhôm, mà nhận năng lượng ít hơn thép mười nghìn lần. Chất rắn như thế gọi là *giòn*.

*Polyethylene* có câu chuyện riêng. Sau đỉnh thứ nhất ở 10 MPa, ứng suất gần như đứng yên trong khi sợi dây dài ra gấp bốn lần. Ở đây cũng có một chỗ thắt, nhưng nó không đứt. Trong chỗ thắt, các mạch đã quay theo hướng kéo, và một bó mạch như thế bền hơn phần còn lại. Vậy là chỗ thắt ăn dần dọc theo dây. Khi cả sợi dây đã thành chỗ thắt, đường cong lại đi lên.

*Cao su* đạt biến dạng 625 phần trăm mà vẫn chưa đứt. Nó kém cứng vững nhất trong bốn thứ, kém rất xa, và ứng suất của nó luôn nhỏ nhất. Nhưng nó đi xa đến mức diện tích của nó không nhỏ. Điều đặc biệt ở nó thì không có trong hình. Hãy thả nó ra đủ sớm, và gần như toàn bộ độ dãn trở về.

::: note {for=teachers}
Cao su ở đây là một mẫu của năm 1944. Polyethylene là một sợi dây dùng cho kẹp làm vườn, và bài báo không nói đó là loại nào. Với cả hai, số đọc cuối cùng không được đánh dấu là chỗ đứt, nên các diện tích là giới hạn dưới. Cuốn sách này không có đường cong đo được nào của kính mà ai cũng mở được, và hình nói điều đó bằng một đường đứt nét.
:::

## Từ thứ tư {#sec:tou-hard}

*Cứng* hoàn toàn không nằm trên đường cong. Nó thuộc về một thí nghiệm khác. Người ta ấn vật này vào vật kia, hoặc kéo ngang qua, rồi nhìn vết để lại.

::: definition def:tou-hardness (Độ cứng) {lean="none: định nghĩa bằng một phép thử"}
**Độ cứng** của một chất rắn là sức chống lại vết trên bề mặt của nó, do một mũi nhọn ấn vào hoặc kéo ngang qua. Mỗi phép thử độ cứng có thang riêng.
:::

Thang lâu đời nhất là thang Mohs. Nó chỉ hỏi ai làm xước ai. Kim cương được 10, vì nó làm xước mọi thứ khác.

::: figure fig:tou-hard-is-not-strong {fig=m3-04-hard-is-not-strong width=1}
Hai phép thử cho hai thứ hạng. Các số bên trái là vị trí trên thang Mohs [@wikipediamohs2026]. Bên phải là độ bền của các thanh của lớp học và của một tấm kính [@schuster2026; @wikipediatensilestrength2026].
:::

Hãy nhìn kính ở @fig:tou-hard-is-not-strong. Trong phép thử bên trái, nó thắng thép. Trong phép thử bên phải, đồng thắng nó gấp năm lần. Cả hai kết quả đều đúng. Khi bị cào, kính bị ép lại và không có đường nào để tránh. Khi bị kéo thì điều khác quyết định, và ta chưa tìm ra điều ấy.

Với *kim loại*, hai thứ hạng thường khớp nhau. Hàng nguyên tử nào không chịu trượt dưới một mũi nhọn thì cũng không trượt khi bị kéo. Đó là cái lõi đúng của sự nhầm lẫn, và vì thế nó sống dai đến vậy.

Vậy hãy trở lại chiếc hộp ở đầu mục. *Cứng* cho biết chiếc ốp không bị xước. Với một cú rơi, bạn muốn biết nó nhận được bao nhiêu năng lượng. Một câu trung thực sẽ nói về từ *dai*.

::: figure fig:tou-check-right-word {fig=m3-04-check-right-word width=1}
Cho câu tự kiểm tra 1. Bốn từ cho năm chỗ trống. Có một từ dùng hai lần.
:::

::: check chk:tou-four-words
1. Hãy điền các chỗ trống ở @fig:tou-check-right-word.
2. Trong @fig:tou-four-materials, vật liệu nào bền nhất, vật liệu nào cứng vững nhất, và vật liệu nào nhận nhiều năng lượng nhất? Hãy nêu những con số bạn đã dùng.
3. Lò xo trong đồng hồ phải trả lại năng lượng mà bạn đưa vào. Nó dùng phần nào của đường cong? Bạn sẽ chọn thép có giới hạn chảy cao hay thép có đường cong dài?
:::
