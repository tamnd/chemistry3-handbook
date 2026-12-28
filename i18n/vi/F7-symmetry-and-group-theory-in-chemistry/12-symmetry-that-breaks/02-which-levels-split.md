---
title: Những mức nào tách ra
source: content/F7-symmetry-and-group-theory-in-chemistry/12-symmetry-that-breaks/02-which-levels-split.md
source_hash: 07eb1bdd
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái bảng nói *rằng* một hàng tách ra. Nó không nói phần nào đi lên. Muốn biết điều này, bạn cần biết ai đứng gần ai hơn, như trong Chương 11. Hai điều ấy gộp lại cho bạn biết nhiều hơn từng điều một.

## Năm mức trên đường đi {#sec:brk-five-levels}

Hãy lấy sáu phối tử như nhau rồi kéo hai phối tử trên $z$ ra xa. Phối tử ở xa hơn thì đẩy yếu hơn. Ta cho một phối tử trên $z$ chỉ tính là $w$ trong một bình phương, còn bốn phối tử kia vẫn tính là 1 như trước. Lúc đầu $w = 1$, và khi hai phối tử ấy đi hẳn thì $w = 0$.

*Cặp.* Các thuỳ dài của $z^2$ hướng về hai phối tử đang đi xa, còn cái vòng của nó chạm vào bốn phối tử ở lại. Vậy độ mạnh của nó là $2w + 4\cdot\tfrac14 = 1 + 2w$. Lá cỏ $x^2-y^2$ chưa bao giờ gặp hai phối tử trên $z$ nên vẫn giữ số 3 (@ex:oct-square-strength).

*Bộ ba.* Hãy cho các phối tử có thêm những đám mây ngang đầy, như nước hay chloride, với cú đẩy $e_\pi$ bằng một phần tư của $e_\sigma$. Lá cỏ $xy$ gặp bốn phối tử trong mặt phẳng và giữ $4e_\pi$. Mỗi lá $xz$ và $yz$ gặp hai phối tử trong mặt phẳng và hai phối tử trên $z$, nên có $(2 + 2w)\,e_\pi$.

::: figure fig:brk-five {fig=f7-12-five-levels-on-the-way width=1 interactive=five-levels-on-the-way}
Năm mức d trong khi hai phối tử trên $z$ đi xa dần. Thước đo là cú đẩy $e_\sigma$ của một phối tử, và $e_\pi$ được lấy bằng một phần tư của nó. Các mức tách ra như thế nào là do bảng cho biết, còn độ cao là do mô hình của Chương 11.
:::

Vậy đây là lời đáp cho phần dự đoán. $z^2$ đi xuống, vì các thuỳ dài của nó mất hai phối tử của mình. Nếu bạn đẩy hai phối tử trên $z$ *lại gần hơn*, thì $w$ lớn hơn 1, và $z^2$ đi lên trên $x^2-y^2$.

Hãy so hình với bảng. Cặp tách thành hai mức đơn, bộ ba tách thành một và hai, còn $xz$ với $yz$ ở cùng nhau suốt đường. *Chừng ấy là chắc chắn.* Nó đúng cho mọi khoảng cách, mọi phối tử và mọi kim loại. Độ cao của các mức là phần của mô hình.

*Ở đầu bên phải của hình, $z^2$ gặp $xy$.* Tên của chúng là $\mathrm{a_{1g}}$ và $\mathrm{b_{2g}}$, nên không có gì đưa cái này thành cái kia. Chúng ở cùng một độ cao chỉ là tình cờ: với $e_\pi = \tfrac15 e_\sigma$ thì chúng không còn như vậy. Bạn đã gặp một sự tình cờ như thế ở @sec:oct-square.

Nếu hình bát diện không bị kéo dọc theo $z$ mà dọc theo đường đi qua điểm giữa của hai mặt đối nhau thì sao? Khi ấy vẫn còn một phép quay 120°. Bảng ở @sec:brk-table có trường hợp này trong cột cuối: $\mathrm{E_g}$ vẫn là một cặp, và chỉ có $\mathrm{T_{2g}}$ tách thành $\mathrm{A_1} + \mathrm{E}$. Bạn bẻ một vật theo cách nào thì cách ấy quyết định bạn thấy gì.

## Một nguyên tử bị thay {#sec:brk-one-atom}

Không ai kéo được một thanh trượt trên một phân tử thật. Nhưng một nhà hoá học có thể đặt một nguyên tử khác vào đó, và một dụng cụ thấy kết quả ngay.

::: example ex:brk-methane-to-chloromethane (Từ methane đến chloromethane)
*Trước đó.* Methane có chín dao động ở bốn chỗ, $\mathrm{A_1} + \mathrm{E} + 2\mathrm{T_2}$ (@ex:wig-methane).

*Những phép nào còn lại?* Một nguyên tử hydrogen trở thành chlorine. Còn lại các phép của ammonia, và nhóm là $\mathrm{C_{3v}}$ (@prop:knd-replace).

*Chép lại.* $\mathrm{T_2}$ có 3 cho $E$, 0 cho $C_3$ và 1 cho $\sigma_\mathrm{d}$. Hãy tách 3; 0; 1 bằng bảng của ammonia:
$$ n(\mathrm{A_1}) = \tfrac16(3 + 0 + 3) = 1, \quad n(\mathrm{A_2}) = \tfrac16(3 + 0 - 3) = 0, \quad n(\mathrm{E}) = \tfrac16(6 + 0 + 0) = 1 . $$
Vậy $\mathrm{T_2} \to \mathrm{A_1} + \mathrm{E}$. Cặp $\mathrm{E}$ có 2; −1; 0 và vẫn là $\mathrm{E}$.

*Gộp tất cả.* $\mathrm{A_1} + \mathrm{E} + 2(\mathrm{A_1} + \mathrm{E}) = 3\mathrm{A_1} + 3\mathrm{E}$. Bốn chỗ trở thành sáu.

*So sánh.* Cơ sở dữ liệu có sáu chỗ cho chloromethane: 732, 1355 và 2966 cm⁻¹ ở hàng $\mathrm{A_1}$, và 1015, 1455 và 3042 cm⁻¹ ở hàng $\mathrm{E}$ [@cccbdbchloromethane2022].
:::

::: figure fig:brk-one-band {fig=f7-12-one-band-becomes-two width=1}
Các chỗ đo được của methane và của chloromethane. Vạch dài thuộc về ba dao động bằng nhau, vạch vừa thuộc về hai, vạch ngắn thuộc về một. Phép đếm cho biết có bao nhiêu vạch và chúng dài bao nhiêu. Không ai đọc được từ đó chúng đứng ở đâu.
:::

Hãy cẩn thận với một câu hỏi. Chỗ nào của methane đã trở thành 732? *Câu này không có lời đáp.* Chlorine nặng gấp 35 lần hydrogen, và cùng với nó mọi dao động đều thay đổi, không chỉ tên của chúng. Ba dao động của hàng $\mathrm{A_1}$ có thể trộn với nhau tuỳ ý (@sec:wig-may-mix). Cơ sở dữ liệu gọi 732 là dao động kéo dãn của liên kết với chlorine. Đó là một tên ngắn tốt cho một chuyển động mà trong đó các nguyên tử khác cũng nhúc nhích một chút. Phép đếm cho các con số và các hàng. Nó không giữ sổ ghi ai trước đây là ai.

## Kẻ im lặng lên tiếng {#sec:brk-silent}

Sulfur hexafluoride có sáu chỗ, $\mathrm{A_{1g}} + \mathrm{E_g} + \mathrm{T_{2g}} + 2\mathrm{T_{1u}} + \mathrm{T_{2u}}$ (@ex:wig-sf6). Chỉ hàng của các mũi tên mới hấp thụ được ánh sáng hồng ngoại, và đó là $\mathrm{T_{1u}}$. Vậy có hai dải hồng ngoại. Hàng $\mathrm{T_{2u}}$ im lặng cả trong ánh sáng hồng ngoại lẫn trong ánh sáng tán xạ. Không mũi tên nào và không bình phương nào của mũi tên thuộc về nó.

Hãy thay một nguyên tử fluorine bằng một nguyên tử khác. Bây giờ nhóm là $\mathrm{C_{4v}}$, và bảng nói $\mathrm{T_{2u}} \to \mathrm{B_1} + \mathrm{E}$. Trong $\mathrm{C_{4v}}$, các mũi tên $x$ và $y$ thuộc hàng $\mathrm{E}$. Phần $\mathrm{E}$ của dao động im lặng không còn im lặng nữa.

::: figure fig:brk-silent {fig=f7-12-silent-becomes-seen width=1}
Sáu chỗ của sulfur hexafluoride, và chúng trở thành gì khi một phối tử là loại khác. Dấu tô đặc nghĩa là trong hàng có mũi tên $x$, $y$ hoặc $z$, nên ánh sáng hồng ngoại có thể được hấp thụ.
:::

Bây giờ bạn thấy phép đếm có ích ở chỗ nào. Giả sử có người mang đến một mẫu $\ce{SF6}$ và tìm thấy hai dải. Trong mẫu có lẫn một chút phân tử đã bị thay một phối tử hay không? Một phân tử như thế có thể có tám dải hồng ngoại (@exr:brk-one-or-two-changed), và bốn dải trong số đó đến từ những dao động không cho $\ce{SF6}$ dải hồng ngoại nào.

*Có thể có* là nói đúng. Bảng nói rằng một dải được phép. Dải ấy mạnh bao nhiêu thì bảng không nói. Nếu nguyên tử mới gần giống nguyên tử cũ, dao động im lặng chỉ nói rất khẽ.

::: figure fig:brk-check-levels {fig=f7-12-check-how-many-levels width=0.85}
Cho phần tự kiểm tra: hàng $\mathrm{T_{1u}}$ và hai nhóm nhỏ hơn.
:::

::: check chk:brk-split
1. $\mathrm{T_{1u}}$ trong @fig:brk-check-levels tách thành bao nhiêu mức trong $\mathrm{D_{4h}}$, và bao nhiêu mức trong $\mathrm{D_3}$? Hãy gọi tên các phần.
2. Hai phối tử trên $z$ bị đẩy lại gần hơn, nên $w = 1{,}3$. Hãy cho biết độ mạnh của $z^2$ và của $x^2-y^2$. Orbital nào ở trên?
3. Dichloromethane, $\ce{CH2Cl2}$, có nhóm $\mathrm{C_{2v}}$. Một mức ba của methane có các đặc biểu 3; −1; 1; 1 cho bốn phép của nó. Bây giờ có bao nhiêu mức?
4. Dao động $\mathrm{E}$ của methane không hấp thụ ánh sáng hồng ngoại. Trong chloromethane, nó có làm được điều ấy không?
:::
