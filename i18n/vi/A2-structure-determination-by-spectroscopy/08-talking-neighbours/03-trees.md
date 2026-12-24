---
title: Những cái cây
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/03-trees.md
source_hash: 2e217a90
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai loại láng giềng {#sec:cpl-tree}

Linalool là một trong những chất làm cho hoa oải hương có mùi oải hương. Ở cuối mạch của nó có một nhóm mà nhà hoá học gọi là vinyl: $\ce{-CH=CH2}$. Hydrogen đơn lẻ ở giữa có hai láng giềng ở đầu mạch. Hai láng giềng, vậy ba vạch, 1, 2, 1?

Phổ có *bốn* vạch, và chúng cao gần bằng nhau. Vậy $n + 1$ đã sai. Sai ở đâu? Hãy nhìn nhóm ấy (@fig:cpl-vinyl-three). Liên kết đôi không quay. Trong hai hydrogen ở đầu mạch, một ngồi cùng phía với hydrogen của ta, một ngồi ở phía đối diện. Chúng không giống nhau, và chúng không tương tác bằng cùng một bước.

::: figure fig:cpl-vinyl-three {fig=a2-08-three-hydrogens-of-vinyl width=1}
Đầu mạch của phân tử linalool. Hydrogen X có hai láng giềng, một ở cùng phía với nó của liên kết đôi và một ở phía bên kia. Ba cặp có ba bước khác nhau, tính bằng héc.
:::

Có hai láng giềng khác nhau thì bạn không thể đếm mặt ngửa. Bạn phải hỏi họ lần lượt. Trước hết hãy lấy láng giềng có bước lớn hơn. Nó tách vạch làm hai. Rồi lấy láng giềng kia. Nó lại tách *mỗi* vạch trong hai vạch ấy làm hai. Hình vẽ này gọi là *cái cây* (@fig:cpl-tree).

::: figure fig:cpl-tree {fig=a2-08-tree-two-kinds width=1}
Một cái cây. Một vạch, rồi hai nhánh với bước lớn, rồi bốn nhánh với bước nhỏ. Dưới cùng là điều mà phổ cho thấy: một vạch đôi của vạch đôi, dd. Tính với 17,4 và 10,8 Hz.
:::

Cái lược này là một *vạch đôi của vạch đôi*, và ta viết dd. Cả bốn vạch cao bằng nhau, vì mỗi vạch chỉ có đúng một cách: lên và lên, lên và xuống, xuống và lên, xuống và xuống. Bây giờ hai trường hợp ở giữa không triệt tiêu, vì hai bước không bằng nhau.

Hỏi ai trước thì có khác gì không? Hãy thử trên giấy. Bắt đầu với bước nhỏ, rồi đến bước lớn. Bốn vạch ở dưới cùng đứng ở đúng những chỗ cũ. Thứ tự chỉ để cho mắt bạn dễ nhìn, và nếu lấy bước lớn trước thì các nhánh không cắt nhau.

## Leo cây từ dưới lên {#sec:cpl-open-a-tree}

Trên phổ, bạn thấy gốc cây, và bạn muốn biết ngọn. Với bốn vạch thì dễ. Hãy đánh số chúng từ trái sang, 1 đến 4.

- Từ vạch 1 đến vạch 2 là bước *nhỏ*.
- Từ vạch 1 đến vạch 3 là bước *lớn*.
- Từ vạch 1 đến vạch 4 là tổng của hai bước. Đây là một phép thử, vì bạn chưa dùng đến vạch 4.

Còn khoảng cách giữa vạch 2 và vạch 3? Đó là hiệu của hai bước, và nó *không phải là một tương tác*. Nhiều người đọc đã ghi nó thành một tương tác.

::: example ex:cpl-vinyl (Bốn vạch của linalool)
*Danh sách, ở 500 MHz:* 5,9419; 5,9204; 5,9072 và 5,8857 ppm [@bmrb2026].

*Bước nhỏ.* $(5{,}9419 - 5{,}9204) \times 500 = 10{,}75$ Hz.

*Bước lớn.* $(5{,}9419 - 5{,}9072) \times 500 = 17{,}35$ Hz.

*Phép thử.* Tổng là 28,1 Hz. Từ vạch 1 đến vạch 4 là $(5{,}9419 - 5{,}8857) \times 500 = 28{,}1$ Hz. Cái cây đứng vững.

*Ta viết gì.* 5,91 (dd, 17,4 và 10,8 Hz, 1H).

*Các bạn cặp.* Gần 5,22 ppm có một tín hiệu với bước 17,35 Hz, và gần 5,07 ppm có một tín hiệu với bước 10,8 Hz. Mỗi tín hiệu có một hydrogen. Vậy hai hydrogen ở đầu mạch có hai độ chuyển dịch khác nhau, và mỗi hydrogen cho thấy một bước của cái cây. Ở cả hai còn thừa một bước nữa: 1,2 Hz. Đó là tương tác giữa hai hydrogen ấy với nhau, trên cùng một nguyên tử carbon. Chúng không giống nhau, nên ở đây một cặp trên *cùng một* carbon cho thấy bước của mình.
:::

::: figure fig:cpl-linalool-vinyl {fig=a2-08-linalool-vinyl width=1}
Tín hiệu của X trong linalool, đo được, với cái cây của nó ở phía trên. Số đo: bản ghi 1138 của BMRB, do Nesterova, Clos, Stancic, Anderson và Markley làm, 500 MHz, trong CDCl₃ [@bmrb2026]; chúng tôi cắt lấy một đoạn. Cái cây là của chúng tôi.
:::

Những dòng cuối của ví dụ cần được đọc cẩn thận. Trong @sec:cpl-own-group bạn đã đọc rằng một nhóm im lặng về chính nó. Điều này đúng với các hydrogen *giống nhau*. Trong nhóm $\ce{CH3}$ chúng luôn giống nhau, vì nhóm này quay. Trong nhóm $\ce{CH2}$ chúng thường giống nhau, nhưng không phải lúc nào cũng vậy. Ở đầu một liên kết đôi, trong một vòng, hoặc gần một carbon mang bốn nhóm khác nhau, hai hydrogen có thể khác nhau. Khi ấy chúng có hai độ chuyển dịch, và chúng nhìn thấy nhau.

## Bốn vạch thành ba {#sec:cpl-tree-melts}

Khi hai bước tiến lại gần nhau thì sao? Khi ấy vạch 2 và vạch 3 xích lại gần nhau. Khi hai bước bằng nhau, chúng gặp nhau, và chiều cao cộng lại: 1, 2, 1. Vạch ba đã trở lại. Vậy Pascal không phải là một định luật thứ hai bên cạnh cái cây. Nó là cái cây của những láng giềng có bước bằng nhau (@fig:cpl-tree-slider).

::: figure fig:cpl-tree-slider {fig=a2-08-tree-slider width=1 interactive=tree-slider}
Một cái cây mà bạn thay đổi được hai bước. Với hai bước không bằng nhau có bốn vạch, với hai bước bằng nhau có ba. Ở khoảng giữa, hai vạch gần nhau đến mức màn hình cho thấy một vạch rộng. Trang này có ba vị trí. Hình tính ra.
:::

Ở khoảng giữa có một cái bẫy. Với hai bước 8,5 và 8,0 Hz, hai vạch giữa cách nhau 0,5 Hz, mà bản thân vạch còn rộng hơn thế. Bạn thấy "một vạch ba", còn nó là một vạch đôi của vạch đôi. Đó có phải là lỗi không? Trong phần lớn trường hợp thì không, và người ta viết t. Nhưng đừng dùng nó làm manh mối rằng hai láng giềng giống nhau.

Có nhiều láng giềng hơn thì cây có nhiều nhánh hơn. $n$ láng giềng loại này và $m$ láng giềng loại kia cho $(n + 1)(m + 1)$ vạch, nếu mọi bước khác nhau đủ nhiều. Một láng giềng loại này và hai láng giềng loại kia: một vạch đôi của vạch ba, dt, có sáu vạch. Nếu các bước gần bằng nhau, các vạch rơi chồng lên nhau, và chỉ còn $n + m + 1$ vạch.

::: example ex:cpl-nine-lines (Bảy vạch trong danh sách, tám láng giềng trong phân tử)
3-Methylbutanal là $\ce{(CH3)2CH-CH2-CHO}$. Danh sách của bản ghi 1181 có bảy vạch cho hydrogen của nhóm CH: 2,247; 2,233; 2,220; 2,207; 2,193; 2,179 và 2,166 ppm [@bmrb2026]. Bảy vạch, vậy sáu láng giềng?

*Đếm trong phân tử.* Hai nhóm $\ce{CH3}$ có sáu hydrogen, và $\ce{CH2}$ có hai. Đó là *tám*.

*Các bước.* Tín hiệu của $\ce{CH3}$ có bước 6,7 Hz, và tín hiệu của $\ce{CH2}$ có bước 6,9 Hz. Cái cây có $7 \times 3 = 21$ nhánh, nhưng hai bước gần nhau đến mức các nhánh rơi vào $8 + 1 = 9$ vạch.

*Hai vạch kia ở đâu?* Trong chín vạch, vạch ngoài cùng cao bằng $1/70$ vạch giữa, tức 1,4 %. Trong đường cong đo được, chúng tôi tìm thấy chúng ở 2,260 và 2,153 ppm, với 3 % và 2 %, vì chân của các vạch lớn cộng thêm vào. Danh sách đã bỏ chúng ra.

*Điều gì còn lại.* Số vạch đếm trong một danh sách nói rằng "ít nhất chừng này". Đó là một manh mối còn để ngỏ một đầu.
:::

Một bước nhỏ cũng có thể là manh mối. Trong cùng phân tử ấy, hydrogen của nhóm CHO đứng ở 9,76 ppm thành một vạch ba với bước chỉ 2,3 Hz. Nó có hai láng giềng, là hai hydrogen của $\ce{CH2}$. $\ce{CH2}$ cũng biết điều đó. Tín hiệu của $\ce{CH2}$ ở 2,30 ppm là một vạch đôi của vạch đôi với 6,9 và 2,3 Hz. Vậy 2,3 Hz có mặt ở cả hai phía, và hai nhóm ấy là bạn cặp.

::: check chk:cpl-tree
@fig:cpl-check-tree có một cái cây còn trống.

1. Một hydrogen có một láng giềng với bước 12 Hz và hai láng giềng giống nhau với bước 4 Hz. Hãy vẽ cái cây. Có mấy vạch, và chúng cao bao nhiêu?
2. Bây giờ cả hai bước là 6 Hz. Còn lại mấy vạch, và chúng cao bao nhiêu?
3. Bốn vạch cao bằng nhau đứng ở 0, 3, 11 và 14 Hz. Hai bước là bao nhiêu?
4. Bốn vạch cao bằng nhau đứng ở 0, 3, 11 và 16 Hz. Bạn nói gì về chuyện này?
:::

::: figure fig:cpl-check-tree {fig=a2-08-check-tree width=1}
Cho bài tự kiểm tra. Hãy vẽ các nhánh trên giấy kẻ ô. Một ô rộng 2 Hz.
:::
