---
title: Ai trò chuyện với ai?
source: content/A2-structure-determination-by-spectroscopy/10-map-of-the-crime/01-who-talks-to-whom.md
source_hash: a4ecdf61
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một tờ phổ đối diện với chính nó {#sec:crs-square}

Ở Chương 8, bạn tìm các bạn cặp bằng một cây thước. Hai cái lược có khoảng cách giữa các răng như nhau thì thuộc về nhau. Cách này dùng được với một phân tử nhỏ. Bây giờ hãy nhìn linalool: tín hiệu b và d có những cái lược thuộc về a, và việc ấy dễ. Nhưng e và h là hai bụi rậm, và không ai đo được một cái răng trong bụi rậm.

Vậy hãy hỏi theo cách khác. Lấy phổ proton và đặt nó nằm ngang trên đầu tờ giấy. Lấy chính tờ phổ ấy lần nữa và đặt nó dọc bên trái. Bây giờ mỗi chỗ trên tờ giấy có hai độ chuyển dịch, một theo chiều ngang và một theo chiều dọc. Một cái máy phải viết gì vào đó?

Nói ngắn gọn, máy làm như sau. Nó đẩy các proton, chờ một lát, đẩy chúng lần thứ hai rồi lắng nghe. Trong lúc chờ, mỗi proton quay với tần số riêng. Sau cú đẩy thứ hai, máy nghe chúng. Máy làm lại việc này với thời gian chờ dài hơn, rồi dài hơn nữa, hơn một trăm lần. Từ cách tín hiệu thay đổi theo thời gian chờ, máy tính ra được mỗi phần của tín hiệu có tần số nào *trước* cú đẩy thứ hai. Vậy mỗi tín hiệu có hai con số: trước đó nó là gì, và bây giờ nó là gì. Một cú đẩy làm được việc ấy bằng cách nào thì tập P15 sẽ kể.

Với phần lớn proton, hai con số ấy giống nhau. Trước đó chúng quay ở 5,12 ppm, và bây giờ chúng cũng quay ở 5,12 ppm. Đốm của chúng nằm trên đường nối hai góc của tờ giấy, tức là đường chéo. Đường chéo dài bằng cả tờ phổ, và nó không nói điều gì mới.

Nhưng nếu hai proton tương tác với nhau, cú đẩy thứ hai có thể chuyển một phần tín hiệu của proton này sang proton kia. Trước đó phần ấy quay với tần số của một proton, còn bây giờ thì với tần số của bạn cặp. Nó có một đốm nằm ngoài đường chéo. Và vì bạn cặp cũng chuyển sang như vậy, có một đốm thứ hai ở phía bên kia đường chéo, với hai con số đổi chỗ cho nhau.

::: figure fig:crs-square {fig=a2-10-spectrum-against-itself width=1}
Hai tín hiệu làm thành bốn đốm, và bốn đốm làm thành một hình vuông. Hai góc nằm trên đường chéo và không nói gì. Hai góc kia nói: chúng tôi là bạn cặp. Vẽ cho trang này.
:::

::: definition def:crs-cosy (Bản đồ COSY) {lean="none: tên gọi của một hình đo được, không phải một mệnh đề"}
Một bản đồ **COSY** có độ chuyển dịch của proton trên cả hai trục. Một đốm nằm ngoài đường chéo đứng ở chỗ ta đọc một proton theo chiều ngang và một proton khác theo chiều dọc, và nó nói rằng hai proton ấy tương tác với nhau. Phần lớn các đốm loại này nối những proton cách nhau hai hoặc ba liên kết.
:::

Các chữ cái là viết tắt của *correlation spectroscopy*, và người ta đọc là "cô-di". Ta viết một đốm bằng cả hai địa chỉ, ngang trước, dọc sau: 5,22/5,91 là đốm ở bên dưới b và ngang hàng với a.

Từ đó suy ra ba điều, và chúng giúp bạn đỡ mất nhiều thời gian.

*Bạn chỉ cần một nửa.* Nửa kia là ảnh gương của nó. Nếu một đốm không có đốm sinh đôi ở phía bên kia, hãy cẩn thận với nó.

*Một vạch đơn không có bạn cặp.* Chỗ của nó ở trên đường chéo, và nó không có đốm nào ở nơi khác. Với tấm bảng thì đây cũng là một manh mối. Nhưng một vạch đơn cao có thể để lại những dấu giả bên cạnh đường chéo, và bạn sẽ gặp hai dấu như vậy trên trang này.

*Những proton như nhau thì im lặng.* Ba hydrogen của một $\ce{CH3}$ có cùng độ chuyển dịch. Hydrogen này có chuyển gì cho hydrogen kia thì cái ấy cũng rơi trên đường chéo.

## Đi dọc một mạch {#sec:crs-chain}

Giữa hai hydrogen trên hai nguyên tử carbon cạnh nhau có ba liên kết. Vì vậy một đốm trong COSY gần như luôn có nghĩa là: hai nguyên tử carbon này nối với nhau. Và vì nguyên tử carbon thứ hai có thể có thêm một láng giềng nữa, bạn đi tiếp được.

Đây là câu trả lời cho câu hỏi ở trang đầu. Trong butan-2-one, a và b ngồi ở hai nhà cạnh nhau, và chúng có một đốm. Từ b đến c, đường đi là H đến C, C đến C, C đến C, C đến H, tức là bốn liên kết. C=O ở giữa không có hydrogen, nên ở đó không ai chuyển được gì sang bên kia. Không có đốm của b với c, và cũng không có đốm của a với c, hai proton còn ở xa nhau hơn nữa.

::: figure fig:crs-cosy-chain {fig=a2-10-cosy-of-a-chain width=1}
Bản đồ COSY tính ra của butan-2-one với đường đi duy nhất của nó, từ đường chéo ở a đến đốm, rồi trở lại đường chéo ở b. Tín hiệu c có một chỗ trên đường chéo và không có đốm nào. Tính từ 2,45; 2,14 và 1,06 ppm.
:::

Một đường đi diễn ra như sau. Bắt đầu trên đường chéo, ở một tín hiệu mà bạn biết. Đi thẳng lên hoặc xuống cho đến khi gặp một đốm. Từ đốm ấy, đi ngang cho đến khi gặp lại đường chéo. Ở đó có bạn cặp. Nếu bạn cặp có đốm thứ hai, hãy đi tiếp.

Nguyên tử carbon không có hydrogen là một bức tường. COSY đi dọc một mạch đến bức tường, và không bao giờ thấy phía sau bức tường có gì.

::: figure fig:crs-three-views {fig=a2-10-three-views-map width=1}
Một sự thật theo ba cách nhìn: hai proton trò chuyện với nhau qua ba liên kết, một đốm trên bản đồ, và một mối nối giữa hai nguyên tử carbon trên tấm bảng. Ở giữa là độ chuyển dịch của a và b trong butan-2-one.
:::

## Tấm bản đồ đo được {#sec:crs-cosy-linalool}

Bây giờ đến thứ thật. @fig:crs-cosy-linalool là bản đồ COSY của linalool. Nó không được vẽ từ một danh sách, vì bản ghi không có danh sách đốm cho tấm bản đồ này. Chúng tôi lấy tệp số liệu thô, chia cho nhiễu, và vẽ các đường đồng mức, giống như đường đồng mức của một ngọn đồi trên bản đồ đi bộ.

::: figure fig:crs-cosy-linalool {fig=a2-10-cosy-linalool width=1 interactive=walk-the-map}
Bản đồ COSY của linalool, với ba đường đi. Chúng tôi chỉ giữ những gì có mặt ở cả hai phía của đường chéo. Đám đông ở phía trên bên phải là nơi chân của các tín hiệu $\ce{CH3}$ cao cắt nhau. Số đo: bản ghi 1138 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi vẽ các đường từ tệp số liệu thô. Trong bản web, bạn chọn một tín hiệu và thấy các bạn cặp của nó.
:::

::: example ex:crs-chain (Hai đường đi qua linalool)
Các đốm của @fig:crs-cosy-linalool nói gì về các tấm thẻ?

*Đường đi từ a.* Nó có hai đốm, 5,22/5,91 và 5,07/5,91. Vậy a trò chuyện với b và với d. Điều này khớp với tấm thẻ $\ce{CH2=CH}$, và những cái lược của Chương 8 đã nói như vậy: a tách ra 17,3 Hz và 10,7 Hz, b có con số thứ nhất và d có con số thứ hai. Và a không có đốm thứ ba. Hãy nhớ điều này.

*Đường đi từ c.* Có một đốm 2,03/5,12, nên c trò chuyện với e. Rồi có một đốm 1,57/2,03, nên e trò chuyện với h. Sau h thì hết đường. Các proton c, e và h ngồi trên ba nguyên tử carbon liền nhau.

Thế là ta có một tấm thẻ dài hơn. Hydrogen duy nhất của c ngồi trên $\ce{CH=C}$, còn e và h là hai nhóm $\ce{CH2}$:

$$ \ce{CH2-CH2-CH=C(CH3)2} $$

Manh mối này gạch bỏ mọi phân tử trong đó $\ce{CH2-CH2}$ không gắn vào CH của một liên kết đôi. Bốn tấm thẻ đã thành ba.

*Cái còn thừa.* Có hai đốm yếu 1,69/5,12 và 1,61/5,12. Chúng nối c với f và g, hai nhóm $\ce{CH3}$ ở đầu kia của liên kết đôi. Hãy đếm các liên kết: H, C, C, C, H là bốn. Những đốm yếu như vậy là một gợi ý và không hơn, như cuối mục này sẽ cho thấy. @sec:crs-four-bonds trở lại với chúng.

*Còn i?* Không đường đi nào dẫn đến nó. Trong danh sách proton, i là một vạch đơn, nên $\ce{CH3}$ ở 1,28 ngồi trên một nguyên tử carbon không có hydrogen. Dù vậy tấm bản đồ có hai dấu ngang hàng với i, và ta phải nói về chúng.
:::

Trước khi đi tiếp, hãy nhìn đám đông ở phía trên bên phải lần nữa. Giữa 1,3 và 1,7 ppm có ba tín hiệu $\ce{CH3}$ cao, cao gấp đến một trăm lần những đốm mà ta cần. Chúng toả sáng ra chung quanh, như một ngọn đèn đường trong bức ảnh chụp các vì sao. Chỗ nào ánh sáng của hai ngọn đèn cắt nhau thì có một đốm, và đốm ấy không có nghĩa gì. Trên tấm bản đồ này, không ai đọc được bạn cặp nào giữa f, g và h.

Bây giờ hãy nghiêm khắc với chính hình của chúng tôi. Nó có những dấu mà các đường đi bỏ qua, và chúng cũng có dấu sinh đôi ở phía bên kia.

| Dấu | Chỗ | Chiều cao |
| --- | --- | --- |
| i với g | 1,28/1,61 | 1488 |
| i với f | 1,28/1,69 | 1287 |
| f với e | 1,69/2,03 | 1430 |
| e với b | 2,03/5,20 | 547 |

Đốm yếu của c với f, mà ta đã tính là một sợi chỉ qua bốn liên kết, chỉ có 951. Vậy ba trong bốn dấu này cao hơn một đốm mà ta đã dùng. Trong phân tử hoàn chỉnh, f và e cách nhau năm liên kết, và các cặp kia còn xa nhau hơn. Các dấu ấy có thể là những chỗ mà chân của các vạch cao cắt nhau. Chúng tôi chưa chứng minh điều đó, và chúng tôi không dùng chúng. Điều cho bạn biết i không có láng giềng nào mang hydrogen là dạng của nó trong danh sách proton, một vạch đơn, chứ không phải một chỗ trống trên tấm bản đồ này.

::: figure fig:crs-check-cosy {fig=a2-10-check-cosy width=1}
Cho câu hỏi bên dưới. Một bản đồ COSY tính ra có ba tín hiệu, và ba ketone có công thức $\ce{C5H10O}$. Các độ chuyển dịch là tự đặt cho trang này.
:::

::: check chk:crs-cosy
1. Những tín hiệu nào trò chuyện với nhau, và tín hiệu nào không có ai?
2. Danh sách có ba nghi phạm: pentan-2-one, pentan-3-one và 3-methylbutan-2-one. Ai còn lại?
3. Với mỗi nghi phạm bị gạch bỏ, hãy nêu manh mối.
4. Hai $\ce{CH3}$ của nhóm propan-2-yl chỉ tương tác với CH. Vì sao chúng cho một đốm chứ không phải hai?
:::
