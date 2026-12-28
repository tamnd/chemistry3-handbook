---
title: Năng lượng đi đâu
source: content/T3-green-chemistry/06-energy/01-where-the-energy-goes.md
source_hash: 04e37d8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy hỏi một nhà hoá học xem một phản ứng cần bao nhiêu năng lượng, và bạn sẽ nghe một nhiệt độ. "Nó chạy ở 60." Đó là câu trả lời cho một câu hỏi khác. Một bồn 60 °C có thể là một cái cốc hay một bể bơi.

## Bảng cân đối cho một kilôgam {#sec:nrj-account}

Vậy ta làm với năng lượng điều mà Chương 3 đã làm với khối lượng. Ta vẽ đường chấm quanh mọi thứ thuộc về công việc, rồi đếm những gì đi qua nó cho một kilôgam.

::: definition def:nrj-process-energy (Năng lượng cho một kilôgam sản phẩm) {lean="none: một định nghĩa"}
**Năng lượng cho một kilôgam sản phẩm** là toàn bộ năng lượng đi qua đường ranh giới của quy trình cho mỗi kilôgam sản phẩm khô rời khỏi nó. Có hai con số thuộc về nó, và chúng đứng riêng: nhiệt $Q$ và điện $W$, cả hai tính bằng megajun cho một kilôgam.
:::

Đường ranh giới đi quanh những gì? Bình phản ứng, máy bơm, cái lọc, nồi chưng cất và máy sấy. Cái gì ở bên ngoài? Lúc này là nhà máy điện và nhà lò hơi. Đến @sec:nrj-behind-the-plug sẽ tới lượt chúng.

Đây là bảng cân đối cho một nhà máy do chúng tôi đặt ra. Sản phẩm có trong nước ở mức 10 phần trăm. Hỗn hợp được giữ ở 50 °C trong tám giờ. Sau đó nước được đun cho bay đi đến khi một nửa khối lượng là sản phẩm, và phần còn lại đi qua một máy sấy.

::: example ex:nrj-one-kilogram (Một bảng cân đối có năm dòng)
*Câu hỏi.* Một kilôgam sản phẩm này tốn bao nhiêu năng lượng, và máy nào lấy phần lớn?

*Trước hết hãy đoán.* Phản ứng cần tám giờ, còn máy sấy chỉ chạy một giờ. Vậy là phản ứng chăng?

*Cơ sở tính.* 1 kg sản phẩm. Ở 10 phần trăm thì đó là 10 kg hỗn hợp, có 9 kg nước.

*Làm ấm.* Từ 20 đến 50 °C, tính như nước: $10\times 30\times 4{,}18$ kJ = 1,25 MJ.

*Khuấy.* Một oát cho mỗi kilôgam, trong tám giờ: $10\ \mathrm{W}\times 28\,800\ \mathrm{s}$ = 0,29 MJ.

*Bơm.* Chúng tôi lấy 0,1 MJ.

*Tách.* Từ 9 kg nước xuống 1 kg: 8 kg bị đun bay đi, mỗi kilôgam 2,59 MJ. Vậy là 20,7 MJ.

*Sấy.* Kilôgam nước cuối cùng: 2,59 MJ.

*Tổng.* 24,9 MJ. Hai dòng cuối chiếm 93 phần trăm.

*Nhìn lại.* Một oát cho một kilôgam và năng lượng của máy bơm là các số tròn của chúng tôi. Hãy tăng cả hai lên ba lần, và tổng tăng thêm 0,8 MJ. Câu trả lời vẫn giữ nguyên.
:::

::: figure fig:nrj-where-the-heat-goes {fig=t3-06-where-the-heat-goes width=1}
Bảng cân đối của @ex:nrj-one-kilogram vẽ thành các dải. Bề rộng là năng lượng cho một kilôgam. Mọi thứ liên quan đến phản ứng nằm trong ba dải mảnh.
:::

Còn chính phản ứng thì sao? Nhiều phản ứng toả nhiệt. Nếu phản ứng này cho 50 kJ mỗi mol và sản phẩm có 150 g/mol, thì một kilôgam cho 0,33 MJ. Chừng ấy làm 10 kg hỗn hợp ấm lên 8 độ. Trong nhà máy phải có người *làm nguội* cái bình. Vậy kết luận của @fig:nrj-where-the-heat-goes thật lạ: bước duy nhất làm ra sản phẩm thì không cần gì cả. Cái tốn là đưa nó ra khỏi nước.

## Làm ấm thì ít, đun sôi thì nhiều {#sec:nrj-warm-or-boil}

2,59 MJ ấy từ đâu ra? Từ một cái ấm đun nước, ít nhất là trong đầu.

Hãy lấy một kilôgam nước ở 20 °C và một cái ấm 2000 oát. Đưa nước lên 100 °C tốn 334 kJ, tức 2,8 phút. Giờ hãy để nó sôi đến khi ấm cạn. Việc ấy tốn thêm 2257 kJ [@iapws2012], tức 19 phút nữa. Chúng ta chỉ làm điều này bằng phép tính. Ấm đun cạn có thể chảy và cháy, nên không ai để nó cạn.

::: figure fig:nrj-heat-to-warm-heat-to-boil {fig=t3-06-heat-to-warm-heat-to-boil width=1}
Một kilôgam nước trong cái ấm 2000 oát, do chúng tôi tính ra. Đường này leo lên trong chưa đầy ba phút. Rồi nhiệt độ đứng yên gần mười chín phút, và suốt thời gian đó cái ấm vẫn lấy nhiều như trước.
:::

Phần nằm ngang của @fig:nrj-heat-to-warm-heat-to-boil dài gần bảy lần phần dốc. Vậy mà nhiệt kế của bạn không thấy gì cả! Nó chỉ 100 °C ở phút thứ ba và 100 °C ở phút thứ hai mươi. Ai đi tìm năng lượng bằng nhiệt kế thì chỉ tìm được phần nhỏ.

Cộng lại là $0{,}334 + 2{,}257 = 2{,}59$ MJ cho mỗi kilôgam nước, từ vòi đến hơi. Đây là con số có ích nhất của chương.

## Quy luật của nồi canh loãng {#sec:nrj-drying}

Bao nhiêu nước phải ra đi? Điều đó chỉ tuỳ vào một thứ: dung dịch đặc đến đâu.

::: theorem thm:nrj-drying (Nhiệt để sấy khô) {lean="none: cân bằng khối lượng nhân với một nhiệt lượng đã đo"}
Một hỗn hợp chứa phần $w$ là sản phẩm, tính theo khối lượng, còn lại là nước ở 20 °C. Nếu toàn bộ nước ra đi thành hơi ở 100 °C và không phần nhiệt nào được dùng lại, thì một kilôgam sản phẩm tốn
$$ Q_\text{sấy} = \frac{1-w}{w}\times \qty{2.59}{MJ/kg} . $$ {#eq:nrj-drying}
Nhiệt làm ấm sản phẩm thì không tính.
:::

*Vì sao?* Một kilôgam sản phẩm đến cùng $1/w$ kilôgam hỗn hợp. Bỏ sản phẩm ra thì còn lại $1/w - 1 = (1-w)/w$ kilôgam nước. Mỗi kilôgam ấy tốn 2,59 MJ.

Đi vào là một phần khối lượng và một nhiệt lượng. Đi ra là con số đầu tiên cho một máy sấy đơn giản. Máy thật còn làm nóng cả không khí và vách máy. Tập T2 đã xem xét một máy như thế và thấy 4,3 MJ cho mỗi kilôgam nước (@ex:scd-heat-account).

| Độ đặc | Nước đi cùng 1 kg | Nhiệt để sấy, MJ |
| ---: | ---: | ---: |
| 2 % | 49 kg | 127 |
| 5 % | 19 kg | 49 |
| 10 % | 9 kg | 23,3 |
| 20 % | 4 kg | 10,4 |
| 50 % | 1 kg | 2,6 |

::: figure fig:nrj-drying-against-strength {fig=t3-06-drying-against-strength width=1}
Quy luật ấy vẽ thành đường cong, do chúng tôi tính ra. Ở bên trái nó dựng lên như một bức tường. Những phần trăm đầu tiên đáng giá hơn tất cả các phần trăm khác.
:::

Hãy đi dọc đường cong của @fig:nrj-drying-against-strength từ phải sang trái. Từ 50 xuống 20 phần trăm gần như không có gì xảy ra. Dưới 5 phần trăm, mỗi bước tốn hơn cả quãng trước đó. Đặc gấp đôi thì chỉ còn tốn chưa đến một nửa nhiệt, ở mọi điểm của đường cong.

Vậy chữ "êm dịu" trong tên bài báo chẳng cho bạn biết gì. Con số đứng sau chữ "trong nước" thì đã cho bạn biết gần như mọi thứ.

## Bốn cách cắt dải dài nhất {#sec:nrj-longest-band}

Bạn đã tìm ra dải dài nhất. Làm sao cho nó ngắn lại? Theo thứ tự này:

1. *Cho ít nước vào hơn.* Đó là ý đầu tiên và cũng là ý rẻ nhất. Từ 10 lên 20 phần trăm tiết kiệm 13 MJ, và không phải mua máy nào.
2. *Để sản phẩm kết tủa.* Nếu nó tạo thành tinh thể thì một cái lọc lấy nước đi ở dạng lỏng. Máy ép cần 500 J để đẩy ra một lít, còn đun cho lít ấy bay hết thì tốn gấp 5000 lần (@ex:scd-one-litre). Chỉ phần bám vào tinh thể mới phải sấy. Trong @ex:nrj-one-kilogram đó sẽ là một kilôgam nước thay cho chín.
3. *Dùng lại hơi nước.* Hơi của nồi này có thể đun sôi nồi thứ hai (@sec:enf-second-pan). Với năm nồi, một nhà máy đường trả 0,45 MJ cho một kilôgam nước (@sec:scd-the-bill).
4. *Đừng sấy gì cả.* Bước sau có cần bột không? Nếu nó bắt đầu bằng "hoà tan trong nước", thì người ta sấy cho cái bao chứ không cho hoá học.

Hãy để ý những gì không có trong danh sách: một chất xúc tác tốt hơn, một nhiệt độ thấp hơn trong bình, một cách khuấy mới. Chúng tốt cho những việc khác.

Cách thứ hai có một cái bẫy nhỏ. Sản phẩm kết tủa từ nước thường để lại một phần của mình trong nước. Khi ấy bạn tiết kiệm nhiệt và mất khối lượng, và phải hỏi cả [[e-factor>|hệ số E]] nữa (@def:cta-e-factor).

## Bảng cân đối còn bỏ sót gì {#sec:nrj-left-out}

Năm dòng của chúng ta là các dòng của những máy chạm vào sản phẩm. Một nhà máy còn có nhiều thứ hơn.

Một nhóm ở Hà Lan đã tính năng lượng cho một kilôgam của từng loại trong sáu loại thuốc, bằng cách suy từ số liệu phòng thí nghiệm lên quy mô nhà máy. Với bốn loại, nhiệt ở dưới 310 MJ, và với hai loại thì hơn 1400 MJ [@ansar2025]. Tất cả đều theo mô hình chứ không phải đo được. Những khác biệt lớn nhất giữa sáu loại đến từ các thứ phụ giúp: làm lạnh, chân không, và làm sạch không khí của toà nhà. Sau nguyên liệu, không khí của toà nhà là phần lớn thứ hai của dấu chân khí hậu [@ansar2025].

Không ai thấy điều đó trong một cái bình. Nhưng nó thuộc về kilôgam ấy, vì không có sản phẩm thì chẳng ai thổi chỗ không khí đó.

::: figure fig:nrj-check-largest-band {fig=t3-06-check-largest-band width=1}
Cho câu hỏi 2. Ba bảng cân đối do chúng tôi đặt ra. Các dải là năng lượng cho một kilôgam sản phẩm, tất cả theo cùng một tỉ lệ.
:::

::: check chk:where-the-energy-goes
1. Một dung dịch 4 phần trăm được đun đến khô. Bao nhiêu nước ra đi cho một kilôgam, và tốn bao nhiêu nhiệt?
2. Hãy nhìn @fig:nrj-check-largest-band. Ở mỗi nhà máy, bạn sẽ xử lí dải nào trước? Bạn sẽ đến thăm nhà máy nào trước?
3. Một tờ quảng cáo nói: "Quy trình của chúng tôi chạy ở 25 °C, nên gần như không cần năng lượng." Hãy viết một câu hỏi đủ để giải quyết chuyện này.
:::
