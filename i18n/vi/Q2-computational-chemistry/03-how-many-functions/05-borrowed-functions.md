---
title: Những hàm đi vay
source: content/Q2-computational-chemistry/03-how-many-functions/05-borrowed-functions.md
source_hash: "42ffd75d"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai phân tử nước giữ lấy nhau bằng một liên kết hydrogen. Mạnh đến đâu? Công thức trông có vẻ dễ: tính cả cặp, tính riêng từng phân tử, rồi trừ. Trong một bộ hàm nhỏ, công thức này cho một liên kết quá mạnh, và lí do là một món vay.

## Hai người thợ và dụng cụ của họ {#sec:bas-loan}

Hai người thợ sửa xe đạp ở hai con phố khác nhau. Mỗi người chỉ có một nửa số dụng cụ, nên ai cũng làm chậm. Rồi họ thuê chung một căn phòng. Bỗng nhiên cả hai đều nhanh hơn. Có phải vì họ là bạn của nhau không? Không. Mỗi người lấy dụng cụ trong hộp của người kia.

::: figure fig:bas-borrowing {fig=q2-03-borrowing width=1}
Hai người thợ có ít dụng cụ. Trong cùng một phòng, người này dùng hộp của người kia. Việc của họ tốt lên, và điều đó chẳng liên quan gì đến chuyện họ có quý nhau hay không.
:::

Hai phân tử trong một bộ hàm nhỏ cũng làm như thế. Khi ở một mình, phân tử A chỉ có các hàm của chính nó, và năng lượng của nó quá cao. Trong cặp, các hàm của B nằm ngay bên cạnh. Các electron của A dùng luôn cả chúng, và năng lượng của A hạ xuống. Chương trình cộng phần được lợi này vào liên kết, dù nó chẳng liên quan gì đến liên kết.

::: definition def:bas-bsse (Sai số chồng chập bộ hàm cơ sở) {concept=basis-set-superposition-error lean="none: một từ để gọi một sai số của phép tính"}
**Sai số chồng chập bộ hàm cơ sở** là phần của một năng lượng liên kết tính ra đến từ việc phân tử này dùng các hàm của phân tử kia.
:::

Trong một bộ hàm đầy đủ thì chẳng có gì để vay, nên sai số này tiến về không ở cuối cái thang. Trong một bộ nhỏ, nó có thể lớn bằng chính liên kết. Và nó luôn có cùng một dấu: nó làm cho cặp phân tử trông quá bền.

::: figure fig:bas-pair {fig=q2-03-pair-of-waters width=1}
Cặp phân tử nước dùng cho mục này. Phân tử bên trái cho nguyên tử hydrogen, và nguyên tử oxygen bên phải nhận nó. Hình dạng lấy từ một bộ dữ liệu chuẩn nổi tiếng và giữ nguyên trong mọi lần chạy.
:::

## Những nguyên tử ma {#sec:bas-ghosts}

Làm sao đo được món vay? Hãy để mỗi phân tử được vay cả khi phân tử kia không có mặt. Lấy phân tử A và đặt các hàm của B bên cạnh nó, ở đúng những chỗ mà các nguyên tử của B đã đứng. Nhưng đừng đặt hạt nhân nào và electron nào ở đó. Chương trình gọi một nguyên tử không có gì ngoài các hàm như thế là một nguyên tử *ma* (ghost).

::: figure fig:bas-ghosts {fig=q2-03-ghost-atoms width=1}
Ba lần chạy với cùng các hàm. Bên trái: cả cặp. Ở giữa: phân tử thứ nhất với các hàm của phân tử thứ hai. Bên phải: phân tử thứ hai với các hàm của phân tử thứ nhất. Các vòng rỗng là nguyên tử ma: có hàm và không có gì khác.
:::

::: law law:bas-counterpoise (Trừ món vay đi) {evidence=lab:bas-has-it-settled lean="none: một quy tắc cho một phép tính"}
Tính cả cặp và tính từng phân tử với các hàm của cả cặp, rồi trừ:
$$ \Delta E_\mathrm{CP} = E_{AB}^{ab} - E_A^{ab} - E_B^{ab}. $$ {#eq:bas-counterpoise}
Chỉ số dưới là ai có mặt, chỉ số trên là dùng hàm của ai.
:::

Cách này có tên là hiệu chỉnh *counterpoise* (đối trọng), và bắt nguồn từ một bài báo của Boys và Bernardi năm 1970 [@boysbernardi1970]. Cách trừ thẳng, viết bằng cùng các kí hiệu, là
$$ \Delta E_\mathrm{plain} = E_{AB}^{ab} - E_A^{a} - E_B^{b}. $$ {#eq:bas-plain}
Hiệu của hai cách là món vay.

::: example ex:bas-two-sums (Một cặp, hai tổng)
Một cặp phân tử trong một bộ hàm nhỏ. Bốn năng lượng do chúng tôi nghĩ ra, và tất cả tính bằng $E_\mathrm{h}$. Cặp có −200,0120. Mỗi phân tử với các hàm của riêng nó có −100,0010, và mỗi phân tử với các hàm của cả cặp có −100,0025.

*Tổng trừ thẳng.* $-200{,}0120 + 2 \times 100{,}0010 = -0{,}0100\ E_\mathrm{h}$, tức −26,3 kJ/mol.

*Tổng counterpoise.* $-200{,}0120 + 2 \times 100{,}0025 = -0{,}0070\ E_\mathrm{h}$, tức −18,4 kJ/mol.

*Món vay.* Mỗi phân tử vay 0,0015 $E_\mathrm{h}$, tức 3,9 kJ/mol. Hai món vay cộng lại là 7,9 kJ/mol, và đó là hiệu của hai tổng.

*Nhìn vào các chữ số.* Trong năng lượng của một phân tử, món vay là một thay đổi ở chữ số thứ ba sau dấu phẩy. Trong liên kết, nó chiếm gần một phần ba con số trừ thẳng.
:::

::: remark rem:bas-to-come (Những con số còn chưa đến)
Các lần chạy của chính chúng tôi cho cặp phân tử trong @fig:bas-pair chưa xong: ba phương pháp và bảy bộ hàm, mỗi trường hợp có và không có món vay. Khi chúng xong, hai bức hình ở đây sẽ cho thấy hai tổng tiến lại gần nhau thế nào. Chúng tôi để trống chỗ của chúng và không điền con số nào vào đó. Giá trị để so thì đã biết: 20,9 kJ/mol cho hình dạng này, do người khác tính bằng một phương pháp cao ở cuối cái thang [@marshall2011].
:::

## Vì sao một nửa thường lại tốt hơn {#sec:bas-half}

Bạn sẽ chờ đợi con số đã hiệu chỉnh là con số tốt hơn. Trong một bộ hàm nhỏ thì điều này chẳng chắc chút nào.

Trong một bộ nhỏ có hai sai số, và món vay chỉ là một. Sai số kia là bộ hàm không mô tả tốt được sức hút. Muốn hút, các đám mây phải nghiêng về phía nhau, và việc đó cần những hàm biết nghiêng và biết vươn ra. Sai số này làm cho cặp quá *yếu*. Cách trừ thẳng có cả hai sai số, và chúng chống lại nhau. Hiệu chỉnh bỏ đi một sai số, còn sai số kia ở lại.

Vì vậy người ta cũng có thể lấy trung bình của hai tổng, tức là chỉ trừ đi một nửa món vay. Trong @ex:bas-two-sums, đó là −22,3 kJ/mol. Burns, Marshall và Sherrill đã so cả ba cách trong một bài báo riêng [@burns2014]. Trung bình này không có lí do nào sâu xa. Nó dùng được chừng nào hai sai số còn lớn xấp xỉ nhau. Hai tổng ấy cho bạn một thứ tốt hơn một trung bình: chúng cho biết bộ hàm còn cách điểm cuối bao xa. Nếu chúng cách nhau 5 kJ/mol thì đừng viết một con số với sai số 1 kJ/mol.

Còn một trường hợp thứ hai, và rất dễ bỏ sót. Hai phần ấy có thể thuộc về *một* phân tử lớn đang gập lại. Khi đó đầu này vay của đầu kia, và hình dạng gập trông tốt quá mức. Nguyên tử ma không giúp gì ở đây, vì hai phần liên kết với nhau và bạn không thể mang một phần đi chỗ khác. Một bộ hàm lớn hơn thì có giúp. Chương 7 sẽ trở lại chuyện này với các mạch.

::: check chk:bas-ghost
1. @fig:bas-check-runs có một danh sách các lần chạy cho hai phân tử methanol. Bạn cần những lần nào cho @eq:bas-counterpoise? Những lần nào cho cách trừ thẳng?
2. Món vay có bao giờ làm cho cặp trông quá yếu không? Hãy dùng @thm:gue-more-functions.
3. Với một cặp, tổng trừ thẳng là −24 kJ/mol và tổng đã hiệu chỉnh là −17 kJ/mol. Món vay là bao nhiêu, và trung bình là bao nhiêu?
:::

::: figure fig:bas-check-runs {fig=q2-03-check-name-the-three-runs width=0.95}
Dành cho câu 1 của @chk:bas-ghost. Sáu lần chạy, với các hạt nhân và các hàm trong mỗi lần.
:::
