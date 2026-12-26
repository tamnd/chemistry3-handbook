---
title: Một cầu thang bằng vôn
source: content/P7-electrochemistry/02-where-the-voltage-sits/02-a-staircase-of-volts.md
source_hash: ca975e4d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tưởng tượng bạn thu nhỏ lại bằng một electron và đi bộ qua một pin. Bạn xuất phát ở dây bên trái, băng qua lá kẽm, bơi qua nước rồi trèo ra bằng lá đồng. Trên tay bạn có một máy nhỏ cho biết điện thế ở đúng chỗ bạn đứng. Dọc đường bạn đọc được những gì?

Hãy thử vẽ ra trước khi đọc tiếp. Hầu hết những hình vẽ đầu tiên là một con dốc: đầu này cao, đầu kia thấp, ở giữa là một đường trơn.

## Phẳng, bậc, phẳng {#sec:sit-flat-step}

::: definition def:sit-inner-potential (Điện thế trong) {lean="none: một định nghĩa"}
*Điện thế trong* $\varphi$ của một pha là điện thế ở bên trong pha ấy, xa các chỗ giáp ranh so với cỡ nguyên tử. Nó là công điện để đưa một điện tích thử nhỏ từ rất xa vào trong pha, chia cho điện tích ấy. Không tính các lực giữa điện tích thử và những hạt hoá học đứng cạnh nó.
:::

Hai sự thật là đủ cho cả hình vẽ.

*Trong một kim loại đang nghỉ, $\varphi$ ở đâu cũng như nhau.* Nếu không thì sẽ có điện trường, và các electron tự do sẽ chạy. Chúng cứ chạy cho đến khi điện trường mất đi.

*Trong một chất lỏng có ion đang nghỉ, $\varphi$ cũng ở đâu cũng như nhau.* Ở đây các ion sẽ chạy. Chúng chậm hơn, nhưng kết cục thì giống hệt.

Vậy không có con dốc nào trong kẽm, trong nước hay trong đồng. Chỗ duy nhất còn lại cho điện áp là những chỗ giáp ranh, và ở đó điện thế chỉ có thể nhảy. @fig:sit-staircase-of-a-cell là hình vẽ ấy.

::: figure fig:sit-staircase-of-a-cell {fig=p7-02-staircase-of-a-cell width=1}
Điện thế trong, dọc đường đi qua một pin đang nghỉ. Hai dây đều bằng đồng. Nó phẳng trong mỗi pha và nhảy ở mỗi chỗ giáp ranh. Chỉ đo được khoảng cách giữa hai đầu, 1,10 V. Chiều cao của từng bậc là tự nghĩ ra.
:::

Đây là câu trả lời cho câu hỏi của mục trước. Điện áp của một pin *không* nằm trong kim loại nào và cũng *không* nằm trong chất lỏng nào. Nó ngồi ở những chỗ giáp ranh, và mỗi chỗ có một phần. Chỗ mà Volta chỉ cũng nằm trong số ấy. Ở nơi dây đồng chạm vào kẽm cũng có một bậc, vì hai kim loại giữ electron không giống nhau. Một ít electron chuyển sang, và thế là đủ để có một bậc. Nhưng lúc nghỉ, ở đó không có việc gì diễn ra để trả giá cho một dòng điện. Volta cầm trong tay một trong các bậc và tưởng nó là nguồn.

::: figure fig:sit-three-views-border {fig=p7-02-three-views-border width=1}
Chỗ giáp ranh của kẽm và nước, ba cách nhìn. Bạn thấy một lá xám trong nước trong. Các hạt: vài electron thừa ở lớp ngoài cùng của kim loại, và bấy nhiêu điện tích dương ở những lớp nước đầu tiên. Kí hiệu: một bậc $\Delta\varphi$. Chiều và chiều cao vẽ cho kẽm trong dung dịch loãng của ion kẽm, không theo tỉ lệ.
:::

## Một bậc cần bao nhiêu electron? {#sec:sit-few-electrons}

Muốn có một bậc điện thế thì phải có điện tích, dương ở bên này và âm ở bên kia. Vậy nó là một tụ điện rất mỏng. Bao nhiêu điện tích? Nếu là một phần đáng kể của một mol thì bạn cân được.

::: example ex:sit-how-many-electrons (Điện tích đứng sau nửa vôn)
Chỗ giáp ranh giữa một kim loại và nước mặn chứa khoảng 20 µC trên mỗi xentimét vuông cho mỗi vôn. Vậy nó có điện dung 20 µF/cm², tức là 0,2 F/m². Một mô hình đơn giản của lớp này cho 18 [@wikipediadoublelayer2026]. Chương 4 sẽ đo nó. Hãy lấy một bậc 0,5 V trên 1 cm² của một mặt đồng nhẵn.

*Điện tích.* $20\ \text{µF} \times \qty{0.5}{V} = 10\ \text{µC}$.

*Electron.* $1{,}0\times10^{-5}/1{,}602\times10^{-19} = 6{,}2\times10^{13}$ trên mỗi xentimét vuông.

*So với nguyên tử.* Ở mặt đồng xếp khít nhất, các nguyên tử chạm nhau, và mỗi xentimét vuông có $1{,}77\times10^{15}$ nguyên tử. Vậy cứ $1{,}77\times10^{15}/(6{,}2\times10^{13}) \approx 28$ nguyên tử thì có một electron thừa.

*Nếu ion kẽm làm ra nó.* Mỗi ion ra đi để lại hai electron. Đó là $1{,}0\times10^{-5}/(2 \times 96{\,}485) = 5{,}2\times10^{-11}$ mol kẽm, hay 3,4 ng.

*Cách thứ hai.* $6{,}2\times10^{13}/2 = 3{,}1\times10^{13}$ nguyên tử kẽm. Chia cho $9{,}2\times10^{21}$ nguyên tử kẽm trong một gam, ta lại được 3,4 ng.
:::

::: figure fig:sit-few-electrons {fig=p7-02-few-electrons width=0.8}
Hai mươi tám nguyên tử trên một mặt kim loại, và một electron thừa thuộc về chúng khi có một bậc nửa vôn. Electron không nằm ở một nguyên tử nào. Nó được vẽ ở đó để bạn đếm được.
:::

Bạn không tìm thấy 3,4 phần tỉ gam trên cái cân nhà bếp, và trên hầu hết cân của phòng thí nghiệm cũng không. Vôn kế thì thấy ngay. Vì thế điện hoá học nhìn được những thứ rất ít mà nhìn rất rõ. Đó cũng là lời nhắc: một chút xíu chất khác ở bề mặt cũng đủ làm thế điện cực xê dịch.

Và bậc này rất dốc. Nếu 0,5 V giảm trong khoảng 0,3 nm, cỡ một phân tử nước, thì điện trường là $0{,}5/(3\times10^{-10}) = \qty{1.7e9}{V/m}$. Một phân tử trong lớp ấy sống trong một điện trường mà không có hai bản kim loại nào trong không khí giữ nổi.

## Kéo một bậc {#sec:sit-pull}

Bạn không nhìn thấy các bậc, nhưng bạn thay đổi được một bậc. Hãy pha loãng dung dịch đồng mười lần. Ở kẽm không có gì mới, trong các dây cũng không có gì mới. Chỉ bậc giữa nước và đồng có chiều cao khác, lệch 30 mV, và cả đầu bên phải hạ xuống 30 mV. Số chỉ cũng vậy.

::: figure fig:sit-move-the-steps {fig=p7-02-move-the-steps width=1}
Bên trái: hai cầu thang có các bậc khác nhau mà hai đầu như nhau. Không đồng hồ nào phân biệt được chúng. Bên phải: một bậc thấp hơn 30 mV, vẽ to gấp năm lần, và đầu cuối đi theo. Đồng hồ thấy điều này. Chiều cao từng bậc là tự nghĩ ra.
:::

Hai ô của @fig:sit-move-the-steps chứa ý chính của cả chương. Ô bên trái nói điều ta không thể biết: 1,10 V chia cho các chỗ giáp ranh thế nào. Ô bên phải nói điều ta có thể biết: *một* chỗ giáp ranh thay đổi bao nhiêu khi ta thay đổi *một* thứ. Gần như cả môn điện hoá học được dựng từ ô thứ hai.

Nếu có dòng điện chạy thì sao? Khi ấy các đoạn phẳng hơi nghiêng đi. Chất lỏng có điện trở nên nó cần một điện trường, và @eq:mob-field cho biết điện trường ấy lớn bao nhiêu. Độ nghiêng này đáng nhớ cho sau này, vì ở Chương 13 nó lấy bớt vôn của một bình điện.

::: figure fig:sit-check-where-flat {fig=p7-02-check-where-flat width=1}
Cho câu hỏi 1. Bốn hình vẽ điện thế dọc đường đi qua một pin. Phần xám là kim loại, phần sáng là chất lỏng.
:::

::: check chk:a-staircase-of-volts
1. Hình nào trong @fig:sit-check-where-flat cho thấy một pin đang nghỉ? Với mỗi hình còn lại hãy nêu một lí do vì sao không phải.
2. Điện thế của dây bên phải cao hơn dây bên trái 1,10 V. Có người nói thêm: "Vậy đồng có 0,34 V và kẽm có −0,76 V." Đồng hồ xác nhận được phần nào của câu này?
3. Với một bậc 0,05 V và vẫn 20 µF/cm², có bao nhiêu electron thừa trên 1 cm²?
4. Một pin cho 10 mA. Bây giờ bạn nghĩ những phần nào của cầu thang có độ dốc, và phần nào dốc nhất?
:::

Còn thiếu một điều. Ta đã nói rằng vài ion rời khỏi kẽm rồi mọi thứ dừng lại. Vì sao nó dừng sau vài nanôgam chứ không phải sau vài miligam? Và vì sao nó lại bắt đầu?
