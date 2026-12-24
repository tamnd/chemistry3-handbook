---
title: Khi đại số bó tay
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/index.md
source_hash: 42e6c543
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:num-lemon {fig=f1-13-lemon width=1}
Nước chanh sau một thìa baking soda. Bọt là carbon dioxide. Mẩu giấy chỉ thị có màu cam, tức là pH gần 2. Sau thìa tiếp theo nó sẽ có màu gì, và sau thìa kế đó nữa?
:::

Một người nấu bếp đã vắt hai quả chanh vàng để làm nước xốt, và nước xốt chua quá. Thế là cho một ít baking soda vào cái cốc cao trong @fig:num-lemon. Nước chanh sủi bọt rồi lắng xuống, và bớt chua hơn trước. Thìa thứ hai theo sau, rồi thìa thứ ba. Thìa nào cũng có cùng một lượng baking soda. Vậy thìa nào cũng nâng pH lên như nhau chăng?

Mọi điều hoá học cần cho câu trả lời đều đã có trong tập P2. Citric acid cho đi ba proton, mỗi proton có $\mathrm{p}K_\mathrm{a}$ riêng. Baking soda nhận proton rồi biến thành carbon dioxide và nước, còn sodium của nó ở lại. Cuối cùng, trong dung dịch có bao nhiêu điện tích dương thì có bấy nhiêu điện tích âm. Đó là một phương trình với một ẩn, nồng độ của ion oxonium. Trông như chỉ còn thiếu một chút đại số.

Nhưng đó là phương trình bậc năm. Với bậc hai, bạn biết một công thức có dấu căn. Với bậc ba và bậc bốn cũng có công thức, dài hơn. Năm học cuối ở trường phổ thông tại Na Uy, Niels Henrik Abel tin rằng mình đã tìm ra công thức cho bậc năm. Người ta yêu cầu anh cho một ví dụ bằng số, và trong lúc làm, anh tự tìm ra chỗ sai của mình. Năm 1824, anh chứng minh rằng sẽ không bao giờ có ai tìm ra nó: không có công thức nào dùng dấu căn mà giải được mọi phương trình bậc năm [@mactutorabel].

Vậy là nước chanh không có pH ư? Có chứ: một mẩu giấy chỉ thị nhúng vào cốc vẫn đổi sang một màu nào đó. Một đáp số có thể tồn tại, chỉ có một, và biết được đến bao nhiêu chữ số tuỳ bạn muốn, mà không công thức tổng quát nào cho bạn đáp số ấy. Cái bạn cần là đoán và thử: giá trị tôi đoán quá cao hay quá thấp? Với câu hỏi này, một cây bút chì và một chiếc máy tính bỏ túi, bạn sẽ tìm ra pH sau mỗi thìa. Đáp số kiểu này, là con số chứ không phải công thức, gọi là **nghiệm số**.

Nửa sau của chương làm điều tương tự với thời gian. Phần lớn các phương trình tốc độ của hoá học ngoài đời không có nghiệm nào viết ra được, nhưng người ta vẫn tính chúng, từng bước nhỏ nối tiếp nhau. Thời tiết, động cơ, không khí trên một thành phố và liều của một thứ thuốc đều được tính như thế. Bạn sẽ tự tay đi những bước như vậy, thấy chúng đi chệch, và học cách biết một con số tính ra có đáng tin không.

## Mục tiêu

Sau chương này bạn có thể:

- chỉ ra rằng một phương trình có đúng một nghiệm, trước khi đi tìm nghiệm ấy;
- tìm nghiệm bằng cách chia đôi, và nói trước sẽ cần bao nhiêu lần đoán;
- tìm nghiệm nhanh hơn dọc theo tiếp tuyến, và kể ra những điểm xuất phát khiến cách này hỏng;
- đi theo một phương trình tốc độ bằng những bước nhỏ, và dùng nửa bước để thấy sai số;
- nói vì sao một bước có thể quá dài, và bước lùi chữa điều đó ra sao;
- thử một con số mà chương trình đưa cho bạn.

## Bạn đã sẵn sàng chưa?

1. Độ dốc của $x^2$ tại điểm $x = 3$ là bao nhiêu? @sec:slo-square có câu trả lời.
2. Một acid có $\mathrm{p}K_\mathrm{a} = 4{,}76$. $K_\mathrm{a}$ của nó là bao nhiêu?
3. Đại lượng nào giảm khi pH tăng, và giảm mấy lần khi thang tăng một bậc?
4. Một dung dịch chứa các ion sodium, chloride, oxonium và hydroxide, ngoài ra không có gì mang điện. Hãy viết cân bằng điện tích của nó.
5. Một cái hồ ấm lên 0,02 °C mỗi giờ. Trong 90 phút nó ấm lên bao nhiêu, nếu tốc độ giữ nguyên?

Các câu trả lời là 6; $10^{-4{,}76} = 1{,}74\times10^{-5}$; nồng độ của oxonium, mười lần; $[\ce{Na+}] + [\ce{H3O+}] = [\ce{Cl-}] + [\ce{OH-}]$; 0,03 °C.

## Dự đoán

Citric acid có ba proton để cho. Baking soda được thêm từng chút một vào nước chanh, cho đến khi mỗi phân tử acid đã mất cả ba. Trước khi đọc tiếp, hãy chọn một đường cong trong @fig:num-three-guesses, hoặc tự vẽ đường của bạn, và viết ra lí do.

::: figure fig:num-three-guesses {fig=f1-13-three-guesses width=1}
Ba dự đoán về pH của nước chanh khi thêm baking soda. Ở A, đường cong nhảy vọt sau mỗi proton. Ở B, nó lên từ từ và chỉ nhảy một lần, sau proton cuối cùng. Ở C, nó đi thẳng lên.
:::

Hãy giữ lại tờ giấy. Các con số có ở cuối @sec:too-high-or-too-low.
