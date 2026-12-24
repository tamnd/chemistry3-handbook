---
title: Sợi chỉ trên tấm bảng
source: content/A2-structure-determination-by-spectroscopy/10-map-of-the-crime/04-string-on-a-board.md
source_hash: 96a518f6
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hãy đếm các mối nối trước {#sec:crs-count-joints}

Trở lại với tấm bảng. Trên đó treo bốn tấm thẻ, và tấm nào cũng có đầu tự do. Trước khi cầm sợi chỉ đầu tiên, hãy đếm.

::: figure fig:crs-four-cards {fig=a2-10-four-cards width=1 interactive=string-board}
Bốn tấm thẻ của linalool với các đầu tự do. Một vòng tròn nhỏ ở mép là chỗ cho một mối nối. Trong bản web, bạn lần lượt gắn từng sợi chỉ, và một mối nối sai thì không có sợi chỉ nào.
:::

::: example ex:crs-count-joints (Sáu đầu)
Linalool cần bao nhiêu mối nối, và có vòng nào không?

Các tấm thẻ có $1 + 2 + 1 + 2 = 6$ đầu tự do. Một mối nối dùng hai đầu, nên có ba mối nối. Bốn tấm thẻ với ba mối nối làm thành một mạch, và một mạch thì không khép kín. Bây giờ hãy hỏi công thức: $D = 2$, và hai liên kết đôi đã có sẵn trên các tấm thẻ. Vậy không còn vòng nào phải tìm. Hai phép đếm khớp nhau.

Nếu chúng không khớp, bạn dừng lại ở đây. Có một tấm thẻ sai, hoặc thiếu một tấm thẻ.
:::

Ba mối nối thì không nhiều. Nhưng sáu đầu có thể ghép cặp theo 15 cách, như @exr:crs-pair-the-ends cho thấy, và danh sách nghi phạm là thứ mà một thám tử muốn thấy trước tiên. Nhiều cách trong 15 cách ấy không cho một phân tử trọn vẹn. Chúng tách thành hai phần, chẳng hạn khi hai đầu của $\ce{CH2-CH2}$ nắm lấy nhau. Phổ khối lượng loại chúng: ion của cả phân tử có 154 u, và không phần nào trong hai phần có khối lượng ấy. Còn lại 8 cách, và chúng chỉ cho hai phân tử khác nhau.

::: figure fig:crs-other-ways {fig=a2-10-other-ways-to-join width=1}
Bốn tấm thẻ có thể cho những gì. Phân tử thứ nhất là linalool. Phân tử thứ hai có cùng các tấm thẻ theo thứ tự khác, và đó là 2,4-dimethylocta-2,7-dien-4-ol. Ở hàng thứ ba, các đầu ghép cặp sao cho ra hai phân tử. Mũi tên nét đứt là sợi chỉ mà phân tử thứ hai không giải thích được.
:::

Vậy câu hỏi nhỏ và sắc: tấm thẻ nào đứng cạnh C-OH, và ở phía nào?

## Ba mối nối, lần lượt từng mối {#sec:crs-three-joints}

Chúng ta viết một dòng cho mỗi mối nối, và trong dòng ấy ghi các sợi chỉ. Một sợi chỉ là một đốm mà mối nối này giải thích được. Một sợi chỉ là một gợi ý. Hai sợi chỉ từ những proton khác nhau thì tốt. Nếu bạn không tìm được sợi nào, hãy nói ra.

*Mối nối 1: $\ce{CH2=CH}$ với C-OH.* Trong HMBC, b và d, hai hydrogen của $\ce{CH2}$, đều thấy E, qua ba liên kết. Proton a thấy E qua hai liên kết. Từ phía bên kia, i thấy A. Bốn sợi chỉ, từ bốn proton khác nhau, và ba trong số đó cao hơn 500 lần nhiễu.

*Mối nối 2: C-OH với $\ce{CH2-CH2}$.* Tín hiệu proton i thấy F, qua ba liên kết. Các proton h của $\ce{CH2}$ thấy E qua hai liên kết và G qua ba. Vậy nguyên tử carbon chạm vào E là F chứ không phải I.

*Mối nối 3: $\ce{CH2-CH2}$ với $\ce{CH=C(CH3)2}$.* Mối này đã tìm được trong COSY: c với e. Trong HMBC, c thấy I, còn e thấy cả C lẫn B.

| Mối nối | COSY | HMBC |
| --- | --- | --- |
| A với E | không có, ở đó là một bức tường | a, b, d đến E; i và h đến A |
| E với F | không có, ở đó là một bức tường | i đến F; h đến E và G; e đến E |
| I với C | c với e | c đến I; e đến C và B; h đến C |

::: figure fig:crs-solved {fig=a2-10-linalool-solved width=1}
Linalool với các sợi chỉ của nó. Chữ cái của các vạch carbon đứng ở các nguyên tử. Màu xanh lam: COSY. Nét đứt: HMBC, từ các hydrogen ở đầu mũi tên đến nguyên tử carbon ở ngọn mũi tên.
:::

Bây giờ hãy xét nghi phạm thứ hai của @fig:crs-other-ways một cách nghiêm túc, như một luật sư. Trong phân tử ấy, $\ce{CH2-CH2}$ đứng giữa $\ce{CH2=CH}$ và C-OH. Khi đó các proton i của $\ce{CH3}$ cách A năm liên kết. Nhưng đốm của i với A có chiều cao 5308, cao bằng hai đốm anh em của nó. Một đốm qua năm liên kết mà cao như vậy thì bị loại. Và có một manh mối thứ hai từ một nhân chứng khác: hydrogen a khi ấy có một $\ce{CH2}$ làm láng giềng. Cái lược của nó phải có nhiều răng hơn, và COSY phải cho thấy một đốm thứ ba. Thế mà nó có bốn cái răng của hai bạn cặp. Nghi phạm này bị gạch bỏ, và bởi hai manh mối không phụ thuộc vào nhau.

Còn lại một phân tử trong danh sách của chúng ta. Hãy để ý câu này nói gì và không nói gì. Nó nói về *danh sách của chúng ta*. Danh sách đến từ bốn tấm thẻ, và các tấm thẻ đến từ suy nghĩ. Nếu có một tấm thẻ cắt sai, mọi sợi chỉ sẽ cùng nhau giữ một bức tranh sai.

## Đối chiếu chỗ cuối với chỗ đầu {#sec:crs-check-the-end}

David Cartrette và George Bodner đưa các phổ cho 15 người đã học hoá học nhiều năm, rồi quan sát họ tìm ra cấu trúc. Những người thành công hơn đã làm gì? Họ vẽ các mảnh của phân tử, họ lấy được nhiều hơn từ các phổ, và cuối cùng họ đặt cấu trúc hoàn chỉnh bên cạnh các phổ một lần nữa [@cartrette2010]. Chúng tôi biết nghiên cứu này qua bản tóm tắt của nó.

Vậy hãy làm như thế. Hãy đi qua các danh sách một lần nữa, lần này từ cấu trúc đến các vạch, chứ không từ các vạch đến cấu trúc.

- *Công thức.* Mười C, mười tám H, một O. $D = 2$, hai liên kết đôi. Tốt.
- *Danh sách carbon.* Mười chỗ khác nhau, mười vạch. Hai trong số đó không mang hydrogen, B và E. Tốt.
- *Danh sách proton.* Chín tín hiệu với 1, 1, 1, 1, 2, 3, 3, 2 và 3 hydrogen cộng lại là 17. Hydrogen thứ mười tám là của OH, và danh sách không có nó.
- *Các tấm bản đồ.* Có đốm cao nào mà cấu trúc không giải thích được không? Chúng tôi không tìm thấy đốm nào. Có đốm yếu nào không? Có: f và g thấy F với chiều cao 172 và 120, và như thế là cách năm liên kết. Chúng tôi không giải thích được, và điều đó phải ghi vào bản báo cáo.
- *Bàn tay.* C-OH có bốn láng giềng khác nhau, nên có hai ảnh gương. Không tấm bản đồ nào trong chương này nói được trong ống là ảnh nào.

Hai ảnh gương của linalool có mùi khác nhau, và hoa oải hương chủ yếu có một trong hai [@wikipedialinalool2026]. Chương 12 xét các manh mối về hình dạng.
