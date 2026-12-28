---
title: Một bức hình từ ít ô vuông
source: content/Q2-computational-chemistry/03-how-many-functions/01-a-picture-from-few-squares.md
source_hash: "05e2b737"
translator: agent:vi-2026-12
reviewed_by: ""
---

Orbital của một phân tử là một đường cong trong không gian mà không có công thức. Làm sao đưa một thứ như thế cho máy tính? Bạn làm như bức ảnh kia. Trước hết bạn cố định các mảnh, rồi cho mỗi mảnh một con số.

## Mảnh cố định, con số tự do {#sec:bas-pieces}

Với bức ảnh, các mảnh là ô vuông, và con số của một ô là sắc xám của nó. Với một orbital, các mảnh là hàm, và con số của một hàm là trọng số của nó trong tổng:
$$ \psi(\mathbf r) = c_1\chi_1(\mathbf r) + c_2\chi_2(\mathbf r) + \dots + c_K\chi_K(\mathbf r). $$ {#eq:bas-sum}
Các hàm từ $\chi_1$ đến $\chi_K$ là [[basis-set|bộ hàm cơ sở]] (@def:scf-basis-set). Chúng được chọn trước khi phép tính bắt đầu, và không thay đổi trong phép tính. Chương trình đi tìm các trọng số. Nhờ vậy, việc tìm giữa mọi đường cong trở thành việc tìm $K$ con số cho mỗi orbital, và đó là việc của một ma trận.

Với một phân tử, ô vuông là những mảnh tồi. Ở gần hạt nhân oxygen, đám mây thay đổi trong vòng vài phần trăm ångström, và bạn sẽ cần đến hàng tỉ ô. Tốt hơn là lấy những mảnh đã gần đúng hình dạng sẵn rồi. Một electron ở gần một nguyên tử trong phân tử trông rất giống một electron của nguyên tử tự do. Vậy ta đặt lên mỗi nguyên tử vài hàm trông giống các lớp của nguyên tử ấy, và để cái tổng lo phần còn lại.

Đây là một lựa chọn chứ không phải một định luật. Bạn cũng có thể lấy những sóng choán đầy cả một cái hộp. Với tinh thể thì đó là cách thường dùng, và Tập Q4 đi theo hướng ấy.

## Vì sao là hình chuông? {#sec:bas-why-bells}

Hàm của electron trong nguyên tử hydrogen là $\mathrm e^{-r}$, với $r$ tính bằng bohr. Nó có một đỉnh nhọn ở hạt nhân, và hạ xuống chậm khi ra xa. Với một phân tử, những hàm như thế dẫn đến các tích phân không có công thức ngắn. Năm 1950, Boys đề nghị thay chúng bằng các đường cong hình chuông có dạng $\mathrm e^{-gr^2}$, vì tích phân của những đường này có công thức [@boys1950].

Một hình chuông đơn lẻ là một bản sao tồi. Tổng của vài hình chuông thì là một bản sao tốt.

::: figure fig:bas-peak {fig=q2-03-peak-from-three-bells width=1}
Hàm của nguyên tử hydrogen, vẽ nét đứt, và những bản sao tốt nhất của nó làm từ một, hai và ba đường cong hình chuông. Mỗi bản sao được chọn sao cho nó xen phủ với hàm nhiều nhất có thể. Chúng tôi tự tính.
:::

Một bản sao tốt đến đâu? Hãy lấy tích phân xen phủ $S$ của bản sao với hàm, cả hai đã chuẩn hoá (@eq:gue-overlap). Nếu bản sao hoàn hảo thì $S = 1$. Phần mà bản sao bỏ sót là $1 - S^2$.

| Số hình chuông | Các số mũ $g$ | Các trọng số | Phần bị bỏ sót |
| --- | --- | --- | --- |
| 1 | 0,27095 | 1 | 4,3 phần trăm |
| 2 | 0,15162; 0,85182 | 0,679; 0,430 | 0,32 phần trăm |
| 3 | 0,10982; 0,40577; 2,22767 | 0,445; 0,535; 0,154 | 0,033 phần trăm |

Mỗi hình chuông thêm vào làm phần bị bỏ sót nhỏ đi khoảng mười lần. Các con số ở hàng cuối không mới với bạn. Chúng là số mũ và trọng số của STO-3G trong @sec:scf-three-bells. Bây giờ bạn biết chúng từ đâu ra. Hehre, Stewart và Pople đã dùng những tổng như thế vào năm 1969 [@hehre1969], và cuộc tìm kiếm nhỏ của chúng tôi tìm lại được đúng ba hình chuông ấy.

::: figure fig:bas-choose {fig=q2-03-choose-the-bells width=1 interactive=choose-the-bells}
Hai hình chuông cho một hàm. Bạn chọn hai số mũ. Các trọng số tốt nhất được tính sẵn cho bạn, và bạn đọc phần còn bị bỏ sót.
:::

::: example ex:bas-two-bells (Vì sao hình chuông thứ hai giúp nhiều đến thế)
*Một hình chuông bỏ sót 4,3 phần trăm, hai hình chuông bỏ sót 0,32 phần trăm. Hình chuông thứ hai làm gì?*

*Nhìn vào các số mũ.* Hình chuông đơn lẻ có 0,271. Hai hình chuông có 0,152 và 0,852. Một hình rộng hơn hình chuông đơn lẻ, hình kia hẹp hơn.

*Đọc nó.* Một hàm có đỉnh nhọn và đuôi dài đòi một hình chuông đơn lẻ hai thứ cùng lúc: phải hẹp ở hạt nhân và phải rộng ở xa. Số mũ của nó là một sự dung hoà. Hai hình chuông thì chia việc cho nhau.

*Một phép thử ở hạt nhân.* Ở đó hàm cao $1/\sqrt\pi = 0{,}564$. Một hình chuông đã chuẩn hoá cao $(2g/\pi)^{3/4}$. Hình chuông đơn lẻ đạt $(0{,}17249)^{3/4} = 0{,}268$, chưa đến một nửa. Hai hình chuông đạt $0{,}679 \times 0{,}173 + 0{,}430 \times 0{,}632 = 0{,}389$.

*Những gì đã bỏ ra ngoài.* Ở hạt nhân thì ngay cả hai hình chuông cũng còn thấp hơn nhiều. Tuy vậy phần bị bỏ sót vẫn nhỏ, vì cái đỉnh là một chỗ bé tí.
:::

## Điều một hình chuông không làm được {#sec:bas-cannot}

Có hai chỗ vẫn tồi, dù bạn lấy bao nhiêu hình chuông. Ở hạt nhân, một hình chuông thì phẳng, còn hàm đúng có một góc nhọn. Ở xa, một hình chuông hạ xuống như $\mathrm e^{-gr^2}$, còn hàm đúng hạ chậm hơn.

::: figure fig:bas-cannot {fig=q2-03-what-a-bell-cannot-do width=1}
Hai mẩu phóng to của một hình ở trên, hình so hàm của hydrogen với các bản sao. Bên trái: 40 pm đầu tiên. Hàm có đỉnh nhọn, còn tổng của ba hình chuông có đỉnh tròn. Bên phải: ở xa hạt nhân, trên một thang mà những bước bằng nhau ứng với những thừa số bằng nhau. Tổng của ba hình chuông đi theo một lúc rồi rơi hẳn xuống.
:::

Đây có phải là một tai hoạ không? Lại tuỳ câu hỏi. Năng lượng hầu như không nhận ra, vì cả hai chỗ đều chứa rất ít electron (@sec:gue-what-energy-hides). Hiệu số giữa các phân tử còn ít nhận ra hơn: cái đỉnh ở hạt nhân oxygen sai cùng một lượng trước và sau phản ứng. Nhưng nếu bạn hỏi mật độ *ở* hạt nhân, hoặc hỏi lực hút giữa hai phân tử chạm đuôi vào nhau, thì đây chính là những chỗ quyết định.

## Cả một bó tính là một {#sec:bas-bundle}

Ba hình chuông cho mỗi hàm là rất nhiều hình chuông. Máy tính có phải tìm trọng số cho từng cái không? Không. Các trọng số bên trong một tổng như thế đã được tìm một lần cho nguyên tử, rồi giữ cố định.

::: definition def:bas-contracted (Hàm rút gọn) {lean="none: một từ để gọi một tổng cố định"}
Một *hàm rút gọn* là một tổng của những đường cong hình chuông trên cùng một hạt nhân, với số mũ và trọng số đã cố định trước khi tính. Nó được tính là một hàm.
:::

Các hình chuông trong một bó như thế gọi là các hàm *gốc*. Con số $K$ quyết định cái giá thì đếm các bó.

::: figure fig:bas-bundle {fig=q2-03-bells-in-a-bundle width=1}
Một bó trong bộ 6-31G: hàm trong cùng của oxygen. Sáu hình chuông có trọng số cố định được buộc lại với nhau, và chương trình vặn một cái núm chung cho tất cả. Các con số là số mũ.
:::

@fig:bas-bundle cho thấy vì sao người ta làm vậy. Các electron sát hạt nhân oxygen cần những hình chuông hẹp. Nhưng chúng làm gần như cùng một việc trong mọi phân tử. Vì thế các hình chuông của chúng được buộc lại một lần cho mãi mãi. Các electron ở ngoài thì tạo liên kết, và hình chuông của chúng được để tự do.

Bạn tiết kiệm được gì? Không phải các tích phân trên những hình chuông: tích phân nào cũng vẫn phải tính. Bạn tiết kiệm trong các ma trận, nơi mỗi ô ứng với hai bó, và trong mọi bước bắt đầu từ các orbital.

::: example ex:bas-bells-and-bundles (Hình chuông và bó trong nước)
*Nước trong bộ 6-31G có 13 hàm. Đằng sau chúng có bao nhiêu hình chuông?*

*Oxygen.* Một bó sáu hình chuông cho lớp trong. Với lớp ngoài thì có một bó ba hình chuông và một hình chuông đơn, một lần ở dạng tròn s và một lần ở mỗi hướng trong ba hướng p. Như vậy là $6 + 4 + 3 \times 4 = 22$ hình chuông trong $1 + 2 + 3 \times 2 = 9$ hàm.

*Mỗi hydrogen.* Một bó ba và một hình chuông đơn: 4 hình chuông trong 2 hàm.

*Cộng lại.* $22 + 2 \times 4 = 30$ hình chuông và $9 + 2 \times 2 = 13$ hàm.

*Tiết kiệm được gì.* Ma trận của mỗi vòng có $13 \times 13$ ô chứ không phải $30 \times 30$. Một bước tăng theo $K^4$ thì tốn ít hơn $(30/13)^4 = 28$ lần.
:::

::: check chk:bas-bells
1. Trong @fig:bas-more-bells, bạn thấy hai bản sao của $\mathrm e^{-r}$. Bản nào có nhiều hình chuông hơn? Hãy chỉ ra hai chỗ cho bạn thấy điều đó.
2. Nước có 7 hàm trong bộ STO-3G. Đó là bao nhiêu hình chuông?
3. Một người bạn nói: "Một bó sáu hình chuông tốt hơn một hình chuông, nên nó cần bộ nhớ cho các ma trận gấp sáu lần." Sai ở đâu?
:::

::: figure fig:bas-more-bells {fig=q2-03-check-which-has-more-bells width=0.95}
Dành cho câu 1 của @chk:bas-bells. Hai bản sao A và B của cùng một hàm, hàm ấy vẽ nét đứt.
:::
