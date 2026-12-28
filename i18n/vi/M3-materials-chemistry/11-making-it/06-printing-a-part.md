---
title: In một chi tiết
source: content/M3-materials-chemistry/11-making-it/06-printing-a-part.md
source_hash: fb9cc701
translator: agent:vi-2026-12
reviewed_by: ""
---
Nhà điêu khắc bỏ đi những gì thừa. Xưởng đúc đổ đầy một cái khuôn rỗng. Trong bốn mươi năm qua đã có thêm cách thứ ba: chỉ đặt vật liệu vào chỗ mà chi tiết sẽ nằm, mỗi lần một ít.

## Một chi tiết gồm toàn những mặt {#sec:rte-part-of-faces}

::: definition def:rte-printing (Chế tạo đắp lớp) {concept=additive-manufacturing lean="none: một cái tên cho một nhóm quá trình, không có gì để chứng minh"}
**Chế tạo đắp lớp** dựng một chi tiết theo một bản vẽ trong máy tính bằng cách thêm vật liệu vào, thường là từng lớp mỏng chồng lên nhau. Tên thường gọi của nó là in 3D [@wikipedia3dprinting2026].
:::

Vật liệu đến chỗ của nó theo nhiều kiểu. Một đầu phun đặt xuống một sợi nhựa mềm. Một chùm sáng biến chất lỏng thành gel rồi thành chất rắn, từng điểm một (@def:gel-gel-point). Một tia laser mạnh làm nóng chảy một nét trong lớp bột kim loại, bột mới phủ lên trên, rồi nét tiếp theo nóng chảy. Với tất cả các kiểu ấy, hoá học là thứ bạn đã biết: một chỗ nóng chảy nhỏ đông đặc lại, hoặc một tấm lưới nhỏ khép kín. Chỉ có địa điểm là mới. Nó đi lang thang.

::: figure fig:rte-line-by-line {fig=m3-11-line-by-line width=1}
Một chi tiết được dựng lên từng nét một. Bên trái: các nét nằm cạnh nhau và tạo thành một lớp. Bên phải: một con dốc làm bằng các lớp thì có bậc. Hình vẽ, với các lớp dày hơn thật rất nhiều.
:::

Một bằng sáng chế năm 1971 đã mô tả một cỗ máy dựng vật bằng các giọt kim loại lỏng. Phần lớn các kiểu đang dùng bắt đầu từ những năm 1980. Năm 1980, Hideo Kodama viết ra cách ánh sáng dựng một vật từ chất lỏng, và Charles Hull nộp bằng sáng chế của mình năm 1984 [@wikipedia3dprinting2026]. Suốt một thời gian dài, người ta chỉ dùng những máy ấy để xem trước một hình dạng trước khi làm chi tiết thật. Ngày nay, một số chi tiết in *chính là* chi tiết thật.

::: example ex:rte-print (Sợi dài bao nhiêu?)
*Cho trước.* Một máy in đặt xuống những sợi rộng 0,1 mm và cao 0,05 mm. Chi tiết cao 50 mm và có thể tích 10 cm³. Nó có bao nhiêu lớp, và toàn bộ sợi của nó dài bao nhiêu?

*Các lớp.* $50/0{,}05 = 1000$.

*Sợi.* Tiết diện của nó là $0{,}1 \times 0{,}05 = \qty{0.005}{mm^2}$. Thể tích là $\qty{10000}{mm^3}$. Vậy chiều dài là $10\,000/0{,}005 = \qty{2e6}{mm}$, tức 2 km.

*Nhìn lại.* Bây giờ bạn thấy vì sao in thì chậm, và vì sao không ai in một triệu cái nắp chai. Và bạn thấy một điều quan trọng hơn. Hai kilômét sợi có hai kilômét đường nối, và 1000 lớp có 999 mặt nằm giữa chúng. Một khuyết tật chỉ cần một điểm xấu trong tất cả những thứ ấy.
:::

## Mặt yếu {#sec:rte-weak-face}

Một sợi đặt lên một sợi đã nguội phải dính liền với nó. Nếu lớp dưới đã cứng lại và quá nguội, hoặc nếu bột hơi nhiều quá so với chùm tia, thì một khe dẹt ở lại. Nó không nằm ở bất cứ chỗ nào. Nó nằm *giữa hai lớp*, dẹt như một tờ giấy trong quyển sách.

Điều đó có hại không? Hãy nhớ vết nứt của Chương 4. Một khe nằm *dọc theo* sức kéo thì ít gây hại. Các đường sức đi ngang qua nó. Cũng cái khe ấy mà nằm *cắt ngang* sức kéo thì là một vết nứt nhọn, và ứng suất dồn lại ở mép của nó (@def:tou-stress-concentration).

::: figure fig:rte-weak-between {fig=m3-11-weak-between-layers width=1}
Cùng một khe dẹt giữa hai lớp. Bên trái: sức kéo đi dọc các lớp, và cái khe hầu như không đáng kể. Bên phải: sức kéo đi cắt ngang các lớp, và cái khe là một vết nứt. Một mô hình.
:::

Vậy một chi tiết in có thể bền theo hướng này và yếu theo hướng khác, tuy công thức của nó ở chỗ nào cũng như nhau. Gỗ cũng như thế, và ta không vì vậy mà gọi gỗ là vật liệu tồi. Ta chỉ xoay nó cho đúng chiều. Ở đây cũng vậy: *hướng dựng thuộc về bản thiết kế của chi tiết.*

Tác động ấy lớn đến đâu? Với một hợp kim hay dùng của titanium cùng nhôm và vanadium, một bài tổng quan gom các con số của nhiều xưởng [@znidaric2026]. Ba bộ thanh làm từ hợp kim ấy, in ở ba tư thế rồi đem kéo:

| Thanh nằm thế nào khi được in | Ứng suất ở điểm cao nhất, MPa | Độ dãn lúc đứt, phần trăm |
| :---------------------------- | -------------------: | -------------------: |
| nằm nghiêng trên cạnh | 1143 | 11,8 |
| dựng đứng, kéo cắt ngang các lớp | 1117 | 8,9 |
| nằm phẳng | 1199 | 7,6 |

Table: Các thanh in từ một hợp kim titanium, đo được. Các thanh được kéo ngay như lúc ra khỏi máy.

Độ bền chênh nhau 7 phần trăm. Độ dãn chênh nhau một phần ba hoặc hơn. Và các con số của những thanh nằm phẳng tản ra đến 49 MPa, nên hãy cẩn thận với thứ tự trong cột giữa. Một kim loại in tốt không phải là một kim loại yếu. Thứ thiệt hại trước tiên là nó dãn được bao xa, và hơn nữa là bạn có thể đặt tải rồi bỏ tải bao nhiêu lần, vì mỗi khe dẹt là một chỗ mà vết nứt có thể bắt đầu.

Còn một thứ nữa ở lại, và bạn đã biết nó từ chất nóng chảy. Chùm tia tạo ra một vũng nhỏ. Nhiệt đi xuống phần đã xong, nên tinh thể lớn lên phía trên. Chúng nối tiếp trật tự của lớp dưới, và vì thế các hạt dài có thể đi qua nhiều lớp, theo hướng dựng [@wikipediaselectivelasermelting2026].

Có thể làm gì? Người ta có thể ép chi tiết đã xong từ mọi phía trong lúc nó nóng. Đó là một kiểu thiêu kết: các lỗ rỗng kín nhỏ lại rồi biến mất. Trong một bộ thanh dựng đứng bằng một loại tinh khiết của hợp kim ấy, ứng suất ở điểm cao nhất giảm từ 1296 xuống 996 MPa, và độ dãn tăng từ 4,6 lên 13,8 phần trăm [@znidaric2026]. Kim loại mất đi độ bền, vì cấu trúc mịn của nó thô ra. Nó được thêm sức chịu đựng. Điều nào tốt hơn thì công việc quyết định.

## Điều mà chỉ máy in làm được {#sec:rte-only-a-printer}

Vậy chi tiết in làm chậm hơn, có đường nối, và các mặt dốc của nó có bậc. Thế thì vì sao người ta vẫn in?

::: figure fig:rte-no-mould {fig=m3-11-shape-no-mould-gives width=1}
Bên trái: một khối có một kênh gấp khúc ở trong. Không mũi khoan nào đi vòng qua góc được, và một cái lõi khuôn thì sẽ bị kẹt lại. Bên phải: một vật có tấm lưới lỗ để xương mọc vào. Hình vẽ.
:::

*Hình dạng.* Khuôn thì phải mở ra được, và mũi khoan thì đi thẳng. Máy in không bận tâm bên trong có gì. Các kênh dẫn nước có thể đi vòng qua góc. Một chi tiết có thể rỗng ở chỗ không có gì kéo nó. Một miếng thay cho xương có thể có tấm lưới lỗ ở mặt ngoài, và xương mọc vào đó [@wikipedia3dprinting2026].

*Một chiếc duy nhất.* Khuôn thì đắt, còn mỗi chi tiết từ khuôn thì rẻ. Máy in không cần khuôn, và chi tiết nào cũng tốn như nhau. Giả sử một cái khuôn giá 4000 đồng xu, mỗi chi tiết từ khuôn giá 2, và một chi tiết in giá 40. Các giá này do chúng tôi nghĩ ra. Với $n$ chi tiết, hai cách tốn bằng nhau khi
$$ 4000 + 2n = 40n, \qquad n \approx 105 . $$
Với mười chi tiết thì bạn in. Với mười nghìn thì bạn đúc. Với một khớp háng phải vừa cho đúng một người, bạn cũng in.

Còn ở nhà? Một máy in nhỏ toả ra khói hơi và có những bộ phận nóng, nên nó đứng trong một phòng có cửa sổ mở, với một người lớn ở gần.

Bây giờ hãy nhìn lại bốn gói hàng, và bốn góc của bức hình. Cách làm không phải là một chi tiết phụ đến sau công thức. Nó quyết định các hạt kết thúc ở đâu, các lỗ rỗng nằm ở đâu, chi tiết yếu theo hướng nào, và cuối cùng phải bỏ đi bao nhiêu. Chương sau hỏi thêm một câu về mỗi vật đã được làm ra: chuyện gì xảy ra ở cái mặt nơi nó chạm vào phần còn lại của thế giới?

::: check chk:printing-a-part
1. Một chiếc nhẫn được in nằm phẳng trên bàn. Một cái móc cũng được in nằm phẳng. Rồi cũng hai vật ấy được in dựng đứng. Với mỗi vật, hãy nói ở tư thế nào thì sức kéo khi dùng đi cắt ngang các lớp.
2. Một chi tiết cao 30 mm, và mỗi lớp là 0,1 mm. Có bao nhiêu mặt nằm giữa các lớp? Có người dùng lớp 0,05 mm. Điều gì tốt lên, và cái giá là gì?
3. Có người cần 5000 cái nắp giống hệt nhau, và một cái nắp cho một chiếc nồi cũ. Cách nào cho việc nào, và vì sao?
4. Một quả cầu nhỏ rỗng ruột được in từ bột kim loại bằng một chùm tia. Sau đó trong ruột nó còn gì? Bản thiết kế của chi tiết phải có gì?
:::
