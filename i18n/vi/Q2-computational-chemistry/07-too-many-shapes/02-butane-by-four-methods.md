---
title: Butane, tính ra và đo được
source: content/Q2-computational-chemistry/07-too-many-shapes/02-butane-by-four-methods.md
source_hash: "8d60bb70"
translator: agent:vi-2026-12
reviewed_by: ""
---

Butane là mạch nhỏ nhất mà việc quay một liên kết tạo ra những hình dạng khác nhau. Nó có một góc quan trọng, và góc này có một đường cong đo được. Vì thế, đây là chỗ thích hợp để hỏi một phương pháp làm gì với một hình dạng. Sau này bạn sẽ có mười góc mà không có đường cong đo được nào.

## Giữ một góc, thả phần còn lại {#sec:cnf-held}

Một chương trình làm ra đường cong như thế bằng cách nào? Bạn chọn một góc cho liên kết giữa, và chương trình giữ góc ấy. Mọi độ dài và góc khác được chuyển động cho đến khi lực của chúng bằng không (Chương 4). Bạn ghi lại năng lượng, quay thêm 15 độ rồi làm lại.

::: figure fig:cnf-turns {fig=q2-07-butane-turns interactive=butane-turns width=1}
Butane và chỗ của nó trên đường cong. Trên màn hình, bạn có thể quay liên kết bằng con trượt. Đường liền là đường cong được khớp với các phép đo trong pha khí [@cccbdbrotation2022]. Các vòng tròn rỗng là GFN2-xTB, một phương pháp lượng tử nhanh với các con số được khớp. Chúng tôi tự tính.
:::

Chỉ các điểm ở đáy của ba thung lũng là những hình dạng mà phân tử nghỉ lại. Các điểm khác là do tay giữ. Nếu bạn thả ra ở 90 độ, phân tử trượt về gauche.

::: figure fig:cnf-two-methods {fig=q2-07-butane-by-two-methods width=1}
Năng lượng của butane theo góc của liên kết giữa. Đường đen: đường cong được khớp với các phép đo trong pha khí [@cccbdbrotation2022]. Ô vuông cam: trường lực MMFF94. Vòng tròn xanh ngọc: GFN2-xTB. Mọi điểm do chúng tôi tự tính. Mỗi phương pháp có số không riêng ở 180°.
:::

Ba đường cong có cùng một dáng: đồi ở 0° và 120°, và một thung lũng gần 60°. Trong thung lũng này, chúng khớp nhau trong khoảng 1 kJ/mol. Trên các ngọn đồi thì không. Ở 0°, trường lực cao quá 5 kJ/mol, và GFN2-xTB cao quá 4. Ở 120°, trường lực cao quá 1,4 kJ/mol, còn GFN2-xTB lại *thấp* quá 4,4. Một chương trình in tất cả những con số này với cùng một số chữ số. Nó không nói con số nào là tốt.

::: example ex:cnf-one-curve (Một đường cong, ba phương pháp, hai câu hỏi)
*Thung lũng gauche nằm ở 3,27 kJ/mol theo MMFF94, ở 2,51 theo GFN2-xTB và ở 2,76 theo một phép đo [@balabin2009]. Ngọn đồi ở 120° có 16,6; 10,7 và, trong đường cong được khớp, 15,2 kJ/mol. Phương pháp nào tốt hơn?*

*Với phần của anti ở 298 K.* Chỉ thung lũng là đáng kể. Với $1/(1 + 2\mathrm e^{-E/RT})$, bạn được 65, 58 và 60 phần trăm. Cả hai phương pháp đều gần phép đo, và GFN2-xTB gần hơn một chút.

*Với tốc độ của chuyển động quay.* Ở đây ngọn đồi mới đáng kể. Ngọn đồi của GFN2-xTB thấp hơn ngọn đồi được khớp 4,4 kJ/mol. Vì thế, chuyển động quay nhanh lên theo thừa số $\mathrm e^{4{,}4/2{,}479} = 6$ (@law:pas-eyring). Ngọn đồi của MMFF94 cao hơn 1,4 kJ/mol và làm nó chậm đi theo thừa số 1,7.

*Đọc nó.* Chính câu hỏi quyết định phương pháp nào tốt hơn. Một phương pháp tốt cho các thung lũng không nhất thiết tốt cho các ngọn đồi.
:::

## Lực hút giữa hai đầu {#sec:cnf-far-pull}

Ở dạng gauche, hai nhóm $\ce{CH3}$ nằm gần nhau. Chúng đẩy nhau ở chỗ hai đám mây xen vào nhau. Nhưng chúng cũng hút nhau một chút, như hai nguyên tử argon. Lực hút tầm xa này là phần mà nhiều phiếm hàm bỏ ra ngoài. Chữ "D4" ở cuối một cái tên là một công thức thêm nó vào.

::: remark rem:cnf-to-come (Những con số còn chưa đến)
Một số lần chạy của chính chúng tôi cho chương này chưa xong. Với butane, đó là HF, B3LYP có và không có D4, và MP2. Với các hình dạng của alanine, đó là B3LYP-D4 và MP2. Khi ấy, một hình ở đây sẽ cho thấy lực hút tầm xa làm gì với dạng gauche. Chúng tôi để trống chỗ của nó và không đặt con số nào vào.
:::

Sai số của một liên kết gauche là khoảng một kJ/mol, và trông thì nhỏ. Nhưng nó cùng dấu ở mỗi chỗ gập của một mạch dài. Nó làm các mạch duỗi thẳng quá phổ biến và các mạch cuộn quá hiếm. Một nghiên cứu năm 2009 đã so nhiều phiếm hàm với những năng lượng quy chiếu tốt cho các alkane có bốn đến tám nguyên tử carbon. Nó tìm thấy điều này ở B3LYP và các phiếm hàm phổ biến khác không có lực hút tầm xa. Nó cũng thấy rằng các hiệu chỉnh thời đó hút *quá mạnh* và làm đổi thứ tự của các hình dạng [@gruzman2009]. Vậy những chữ cái ở cuối một cái tên không phải để trang trí. Chúng có thể thay đổi hình dạng nào thắng.

## Ba số hạng làm nên đường cong {#sec:cnf-three-terms}

Một trường lực không có electron. Làm sao nó biết đường cong? Có người đã khớp một công thức. Công thức thường dùng là một tổng các cosin:
$$ E(\varphi) = \frac{V_1}{2}(1 + \cos\varphi) + \frac{V_2}{2}(1 - \cos 2\varphi) + \frac{V_3}{2}(1 + \cos 3\varphi). $$ {#eq:cnf-terms}

::: figure fig:cnf-three-terms {fig=q2-07-three-terms-of-a-turn width=1}
Đường cong đo được của butane dưới dạng một tổng. Số hạng có ba ngọn đồi là 13,7 kJ/mol, số hạng có một ngọn đồi là 2,9, và số hạng có hai ngọn đồi là 0,5. Ba số hạng nhỏ nữa của phép khớp được bỏ qua ở đây.
:::

Số hạng thứ ba làm nên ba ngọn đồi của mọi liên kết giữa hai nhóm $\ce{CH2}$. Số hạng thứ nhất thấp ở 180° và cao ở 0°: nó nói rằng hai đầu thích đứng xa nhau hơn. Các số hạng ấy ứng với cái gì trong phân tử là một câu hỏi riêng, và O3 hỏi câu đó (@sec:eth-pizza). Để tìm kiếm, bạn chỉ cần một điều. Công thức này hầu như không tốn gì, nên một chương trình tính được nó cho một nghìn hình dạng trong khi một phiếm hàm tính một hình dạng.

::: check chk:cnf-curves
1. @fig:cnf-check-method có ba đường cong cho cùng một góc của butane, không ghi tên. Một đường là trường lực MMFF94 thiếu số hạng của góc quay, một đường là đường cong được khớp với các phép đo, và một đường là @eq:cnf-terms chỉ có số hạng thứ ba. Đường nào là đường nào?
2. Bạn cần hai điểm nào của một đường cong để có các phần ở 298 K? Điểm thứ ba nào cho bạn biết các hình dạng đổi thành nhau nhanh đến đâu?
3. Một đồng nghiệp giữ góc ở 60° và gọi kết quả là "dạng gauche". Sai ở đâu, và sai mất bao nhiêu độ?
:::

::: figure fig:cnf-check-method {fig=q2-07-check-which-method width=1}
Dành cho câu 1 của @chk:cnf-curves. Ba đường cong không ghi tên.
:::
