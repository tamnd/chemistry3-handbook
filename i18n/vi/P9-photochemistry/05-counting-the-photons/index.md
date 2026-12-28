---
title: Đếm photon
source: content/P9-photochemistry/05-counting-the-photons/index.md
source_hash: 50817176
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:qyd-opening {fig=p9-05-opening-three-answers width=1}
Ba bàn thí nghiệm, một phân tử, một bước sóng, ba con số. Các bàn được vẽ để ngắm, còn các con số lấy từ một kho dữ liệu mở [@link2025]. Ánh sáng tử ngoại và tia laser làm hại mắt và da. Chúng thuộc về một phòng thí nghiệm có người được đào tạo.
:::

Đây là một bình hơi acetone, trên giấy. Một ánh chớp tử ngoại 248 nm đi qua nó. Phân tử nào nhận một photon thì vỡ, và lúc đầu có hai mảnh:

$$\ce{CH3COCH3 ->[\text{ánh sáng}] CH3 + CH3CO}$$

Mảnh nhỏ hơn là một gốc methyl. Mảnh lớn hơn, $\ce{CH3CO}$, là một gốc acetyl. Nó thường vỡ tiếp ngay sau đó. Vậy ta có thể hỏi một câu đơn giản. *Cứ mỗi photon bị hấp thụ thì có bao nhiêu gốc acetyl còn nguyên, khi không có chất khí nào khác giúp chúng?*

Ba phòng thí nghiệm giỏi đều có câu trả lời. Phòng thứ nhất nói 0,37. Phòng thứ hai nói 0,45. Phòng thứ ba nói 0,535 [@link2025]. Phòng thứ tư nhìn vào mảnh kia, và từ con số của họ bạn tính ra 0,58 [@khamaganov2007].

Đây không phải là những phỏng đoán. Con số nào cũng đến từ những người thạo việc, đã kiểm tra máy móc của mình và viết một bài báo. Số lớn nhất hơn số nhỏ nhất quá một nửa. Không ai có thể đổ lỗi cho phân tử, vì ở đâu nó cũng như nhau.

*Làm sao một photon lại có nhiều câu trả lời đến thế?*

Bạn sẽ thấy rằng hiệu suất là một phân số, có một thứ khó ở trên vạch và một thứ còn khó hơn ở dưới vạch. Phân tử thì đếm được. Phần khó là các photon bị hấp thụ, và hầu như chẳng ai đếm chúng. Phần lớn mọi người so sánh. Họ đặt cái chưa biết bên cạnh một chất chuẩn, và chất chuẩn thì một người khác đã đo. Vậy một con số nhỏ trong một bài báo mới treo trên một con số cũ, và con số cũ lại treo trên một con số nữa, như những chiếc áo khoác treo chung một cái móc.

Nếu cái móc dịch đi thì sao? Chuyện này đã xảy ra. Trong khoảng năm mươi năm, người ta dùng một con số nhỏ hơn thực tế một phần mười. Bạn sẽ thấy nó đã làm gì với mọi chiếc áo.

## Mục tiêu

Sau chương này bạn có thể:

- viết một hiệu suất cho đầy đủ, với sự kiện, bước sóng, các photon và chất chuẩn của nó;
- phân biệt hiệu suất lượng tử với hiệu suất năng lượng, và tính cái này từ cái kia;
- tìm một hiệu suất chưa biết nhờ một chất chuẩn, trên giấy, có hiệu chỉnh cho phần ánh sáng không bị hấp thụ;
- nói điều gì xảy ra với các kết quả cũ khi chất chuẩn của chúng thay đổi, và điều gì không xảy ra;
- giải thích một hiệu suất bằng 2, bằng 0,0001 và bằng một triệu.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn điều.

*Hiệu suất của sự phát sáng.* Đó là số photon đi ra cho mỗi photon đi vào (@def:glw-quantum-yield).

*Độ hấp thụ.* Với độ hấp thụ $A$, phần $10^{-A}$ của ánh sáng đi qua, và phần còn lại ở trong bình (@def:sol-absorbance). Với $A = 1$, một phần mười đi qua.

*Năng lượng của ánh sáng.* Một mol photon có bước sóng $\lambda$ mang năng lượng $119\,627\ \mathrm{kJ\,nm/mol}$ chia cho $\lambda$ (@law:lin-photon).

*Độ dài của một dây chuyền.* Đó là số vòng cho mỗi lần khởi đầu (@def:whl-chain-length).

1. Một dung dịch có $A = 0{,}30$. Nó nhận phần nào của ánh sáng?
2. Một mol photon 450 nm có bao nhiêu năng lượng?
3. Trong một trăm phân tử kích thích, 30 phát sáng, 50 mất năng lượng dưới dạng nhiệt và số còn lại phản ứng. Hiệu suất của phản ứng là bao nhiêu?
4. Một dây chuyền chạy 200 vòng sau mỗi lần khởi đầu. Mười lần khởi đầu cho bao nhiêu phân tử sản phẩm, nếu mỗi vòng làm ra một phân tử?

Các câu trả lời là: một nửa, vì $10^{-0{,}30} = 0{,}50$; 266 kJ; 0,20; 2000.

## Dự đoán

Một chất chuẩn được dùng trong các phòng thí nghiệm khắp thế giới. Sau khoảng năm mươi năm, có người đo lại nó bằng những máy tốt hơn. Hiệu suất của nó lớn hơn 11 phần trăm so với con số mọi người vẫn nghĩ.

1. Năm 1975, một hiệu suất 0,80 được đo so với chất chuẩn này. Giá trị đúng hơn thì lớn hơn, nhỏ hơn hay vẫn thế?
2. Hai hiệu suất được đo so với nó trong cùng một bài báo, và cái thứ nhất lớn gấp đôi cái thứ hai. Chuyện gì xảy ra với hai chữ "gấp đôi"?

Hãy viết câu trả lời của bạn ra, và bạn chắc đến đâu, từ 0 đến 100. Mục 3 sẽ trở lại với chúng.
