---
title: Hằng số bền
source: content/I2-coordination-chemistry/10-stability-constants/index.md
source_hash: efa3baa1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:stb-opening {fig=i2-10-opening-seven-glasses width=1}
Bảy dung dịch của đồng(II) trong nước, từ trái sang phải càng lúc càng nhiều ammonia. Các màu được tính từ ánh sáng mà Jannik Bjerrum đã đo năm 1932, với cùng một lượng đồng trong mỗi cốc. Các cốc là hình vẽ. Con số bên dưới cho biết trung bình một ion đồng giữ mấy phân tử ammonia.
:::

Đồng trong nước có màu xanh lam nhạt. Đồng với nhiều ammonia có màu xanh lam thẫm. Ở giữa hai màu ấy, muốn màu lam nào cũng có, và không chỗ nào màu nhảy vọt.

Nhà hoá học viết điều này trên một dòng:

$$\ce{Cu^2+ + 4 NH3 <=> [Cu(NH3)4]^2+}$$

Đọc chậm lại, bạn sẽ thấy dòng này nói một điều lạ. Một ion nhạt và bốn phân tử ammonia biến thành một ion thẫm. Vậy cốc ở giữa hàng chỉ có ion nhạt và ion thẫm, ngoài ra không có gì khác. Nó sẽ là hỗn hợp của cốc đầu và cốc cuối.

Không phải thế. Hỗn hợp của cốc đầu và cốc cuối có cùng một *sắc* lam với cốc cuối, chỉ yếu hơn. Còn cốc ở giữa có một màu lam khác. Người ta đã đo ánh sáng của nó, và không cách trộn nào của hai đầu cho ra ánh sáng ấy. Trong đó có một thứ mà cả hai đầu đều không có.

*Ở giữa đường, trong cốc có gì?*

Năm 1931 ở Copenhagen, một nhà hoá học trẻ tên là Jannik Bjerrum hỏi đồng câu này, và câu trả lời của ông tốn rất nhiều kiên nhẫn [@bjerrum1931]. Ông tìm ra trong một dung dịch như thế có bao nhiêu ammonia tự do. Từ đó ông tính được bốn con số, mỗi phân tử ammonia đi vào ứng với một số. Một năm sau, ông cho ánh sáng đi qua mười hai cốc và dùng ánh sáng để thử lại bốn con số ấy [@bjerrum1932]. Đến năm 1945, ông có những con số như vậy cho cả nickel, cobalt và kẽm [@bjerrum1945]. Chương này dựng trên các bảng của ông.

Ở đây chúng là những con số trên giấy, và bạn chỉ cần giấy. Không ai phải pha gì cả. Dung dịch ammonia đặc làm bỏng da và mắt (H314), và khí bay ra từ nó làm hại mắt và phổi. Các hợp chất tan được của nickel và của cobalt có thể gây dị ứng và có thể gây ung thư, còn của đồng thì có hại khi nuốt phải và độc đối với sinh vật trong nước [@pubchem2026]. Danh sách đầy đủ ở @sec:stb-hazards.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một phức chất có sáu phối tử thành sáu bước, mỗi bước có một hằng số, và đi từ các bước đến toàn bộ rồi đi ngược lại;
- nói được trong chỗ giảm từ bước này sang bước sau, bao nhiêu phần chỉ là chuyện đếm;
- tính xem trong cốc có gì, khi biết có bao nhiêu phối tử tự do;
- tìm lượng phối tử tự do, khi chỉ biết người ta đã cho vào những gì;
- xếp các kim loại từ manganese đến kẽm thành một hàng, và đoán một con số mà bạn không có.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn thứ.

*Hằng số cân bằng.* Với $\ce{M + L <=> ML}$ trong nước, $K = [\ce{ML}]/([\ce{M}][\ce{L}])$, trong đó mỗi nồng độ đã chia cho 1 mol/L, nên $K$ không có đơn vị. $\Delta G^\circ = -RT\ln K$ (@der:far-k-gibbs).

*Logarit thì cộng lại.* Tích của hai hằng số có logarit bằng tổng hai logarit.

*Phần.* Một chất có thể nằm trong nước ở nhiều dạng cùng lúc. Phần của một dạng là chỗ nó chiếm trong toàn bộ, và mọi phần cộng lại bằng 1 (@def:spc-speciation). Nếu bạn đã biết điều này từ các acid thì bạn đã biết một nửa chương này: ở đó ta đếm proton, còn ở đây ta đếm phối tử.

*Số phối trí.* Số nguyên tử giữ lấy kim loại (@def:wer-coordination-number). Trong nước, nickel(II) có sáu phân tử nước.

1. $\log K$ của hai bước là 2,8 và 2,2. Logarit của hằng số cho cả hai bước gộp lại là bao nhiêu?
2. Hằng số nào lớn hơn, $10^{1{,}7}$ hay 100?
3. Trong một cốc có 20 ion mang một ammonia, 50 ion mang hai và 30 ion mang ba. Trung bình một ion giữ mấy phân tử ammonia?
4. Khi một phân tử ammonia vào một chỗ ở ion nickel thì cái gì phải ra đi?

Các câu trả lời là: 5,0; 100, vì $10^{1{,}7}$ bằng 50; 2,1; một phân tử nước.

## Dự đoán

Trong cốc có mười ion nickel, mỗi ion có sáu chỗ. Ammonia đi vào, cho đến khi mười ion giữ cả thảy ba mươi phân tử ammonia.

- Trong mười ion nickel, bao nhiêu ion mang *đúng* ba phân tử: cả mười, chừng bốn, hay không ion nào?
- Viết ra bao nhiêu ion mang không, một, hai, ba, bốn, năm và sáu phân tử. Các số phải cộng lại thành mười.

Giữ lấy bảy con số của bạn. Ở @sec:stb-ten-ions, chúng sẽ gặp những con số đo được.
