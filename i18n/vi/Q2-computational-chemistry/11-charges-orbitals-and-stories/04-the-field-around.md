---
title: Trường ở xung quanh
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/04-the-field-around.md
source_hash: "b250faad"
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều bài báo có hình một phân tử giống như bong bóng xà phòng, đỏ ở một bên và xanh ở bên kia. Người đọc nhìn thấy và nói: "Đây là phía âm, và nó sẽ phản ứng ở đó." Nửa đầu của câu này kiểm tra được. Còn nửa sau thì sao?

## Màu có nghĩa là gì {#sec:chg-colour}

Hãy đưa một điện tích dương tí hon từ rất xa đến một chỗ gần phân tử. Các hạt nhân đẩy nó, còn đám mây kéo nó. Năng lượng mà nó có ở đó, tính cho mỗi đơn vị điện tích, là điện thế.

::: law law:chg-potential (Điện thế của một phân tử) {lean="none: định luật Coulomb, cộng trên các hạt nhân và đám mây"}
Ở chỗ $\mathbf r$, **thế tĩnh điện** của một phân tử, tính theo đơn vị nguyên tử, là
$$ V(\mathbf r) = \sum_\mathrm A\frac{Z_\mathrm A}{|\mathbf r-\mathbf R_\mathrm A|} - \int\frac{\rho(\mathbf r')}{|\mathbf r-\mathbf r'|}\,\mathrm dV'. $$ {#eq:chg-potential}
Nó đúng cho đám mây như đang có, trước khi điện tích kia làm nó xê dịch.
:::

Trong công thức này không có nguyên tử nào làm chủ các electron, nên không cần hàng rào. Điện thế thuộc về hộp bên trái của @fig:chg-boxes, cùng với moment lưỡng cực. Chúng tôi cho nó bằng kJ/mol cho một điện tích bằng một $e$. Nếu con số là −100, một điện tích $+1\,e$ sẽ có năng lượng −100 kJ/mol ở chỗ này, chừng nào đám mây còn giữ nguyên.

::: example ex:chg-both-sides (Hai phía của nước)
*Điện thế lớn bao nhiêu ở chỗ cách nguyên tử oxygen 300 pm, về phía các cặp electron riêng và về phía các nguyên tử hydrogen? Hãy lấy ba điện tích của @ex:chg-water-from-three cho pha khí.*

*Một điện tích ở một khoảng cách.* Hai điện tích, mỗi điện tích một $e$, ở khoảng cách $r$ có năng lượng $1389{,}4/r$ kJ/mol, với $r$ tính theo đơn vị 100 pm.

*Phía các cặp electron riêng.* Oxygen ở cách 3,000 đơn vị và mỗi nguyên tử hydrogen cách 3,666. Vậy
$$ V = \qty{1389.4}{}\left(\frac{-\qty{0.658}{}}{\qty{3.000}{}} + \frac{2\cdot\qty{0.329}{}}{\qty{3.666}{}}\right) = -55. $$

*Phía bên kia.* Bây giờ các nguyên tử hydrogen ở gần hơn, 2,529 đơn vị, và $V = +57$ kJ/mol. (Hãy giữ ba chữ số sau dấu phẩy. Hai phần lớn gần như triệt tiêu nhau, nên chỉ làm tròn một chút cũng thấy.)

*Kiểm tra.* Hai phía gần như là ảnh trong gương của nhau, như với một mũi tên. Và các con số nhỏ so với một điện tích đơn lẻ $1\,e$, vốn cho 463 kJ/mol ở khoảng cách này. Phần dương và phần âm của một phân tử trung hoà gần như triệt tiêu nhau, và bên ngoài chỉ cảm thấy phần còn sót lại.
:::

Một hình trên giấy cần một mặt để tô màu lên. Thường thì đó là chỗ mà mật độ có một giá trị nhỏ, chẳng hạn 0,001 electron trên một bohr khối. Chúng tôi gọi nó là *bức tường*. Với một phân tử trong pha khí, nó nằm khoảng chỗ mà một hàng xóm bị chặn lại. Trên phần lớn các hình, đỏ là điện thế thấp và xanh là điện thế cao.

::: remark rem:chg-walls-to-come (Những con số còn chưa đến)
Các lần chạy của chúng tôi cho điện thế trên bức tường của nước, methanol và formaldehyde còn chưa xong. Khi chúng xong, mục này sẽ cho thấy ba bức tường với cùng một thang, và bức tường của nước ở hai mật độ. Cho đến lúc ấy, bạn không thấy con số nào của chúng tôi cho những việc này. Chúng tôi để trống các chỗ ấy và không điền gì vào. Hình tiếp theo đến từ ba điểm của nước, theo công thức của ví dụ vừa rồi.
:::

## Hai lựa chọn đằng sau mỗi hình {#sec:chg-two-choices}

Điện thế thuộc về tự nhiên. Hình vẽ thì có hai lựa chọn ở bên trong. Lựa chọn thứ nhất là thang màu. @fig:chg-scale có cùng ba điểm ấy ba lần, với cùng những con số. Ở bên trái dường như chẳng có gì xảy ra. Ở bên phải, phân tử trông như một cục pin.

::: figure fig:chg-scale {fig=q2-11-one-potential-three-scales width=1}
Điện thế quanh nước từ ba điện tích điểm của @ex:chg-water-from-three, trong mặt phẳng của các nguyên tử, với ba thang màu. Các quả cầu trắng có kích thước của các nguyên tử, và chúng tôi bỏ đi phần ở bên trong chúng. Chỉ các con số bên dưới dải màu mới cho bạn biết rằng ba hình là như nhau.
:::

Nhiều hình trong các bài báo hoàn toàn không có thang màu, hoặc mỗi phân tử có một thang riêng. Khi ấy, một chỗ đỏ ở hình này và một chỗ đỏ ở hình kia không nói lên điều gì về nhau.

Lựa chọn thứ hai là bức tường. Ra xa hơn thì mọi điện thế đều yếu đi. Vào gần thì chúng mạnh lên. Với ba điểm của nước, bạn đã có −55 kJ/mol ở 300 pm về phía các cặp electron riêng. Ở 400 pm, cũng công thức ấy cho −32 kJ/mol. Vậy một hình trên bức tường rộng trông nhạt hơn một hình trên bức tường hẹp, mà phân tử thì vẫn thế.

Vậy một hình cần bốn cái tên: phương pháp, bộ hàm, bức tường và thang màu. Nếu thiếu một tên, hãy nhìn hình dạng và đừng đọc màu.

## Một chỗ đỏ cho biết gì {#sec:chg-red-place}

Cho hai phân tử nước gặp nhau. Nguyên tử hydrogen của phân tử này, một chỗ xanh, quay về phía đỏ của phân tử kia. Ở đây hình vẽ làm việc tốt. Từ xa, điện thế là gần như tất cả những gì một hàng xóm cảm thấy, nên nó cho biết hai bên quay về phía nhau thế nào khi chúng đến gần.

Còn đây là những gì các màu bỏ sót.

- *Lực đẩy.* Khi hai đám mây chồng lên nhau, năng lượng tăng dốc lên, vì các spin giống nhau tránh nhau. Điện thế của một phân tử không biết gì về điều này.
- *Câu trả lời của đám mây.* Công thức có đám mây như khi không có hàng xóm. Một điện tích đến gần thì kéo nó méo đi. Các đám mây mềm, như ở những nguyên tử lớn, nhường nhiều hơn các đám mây cứng.
- *Mọi thứ sau bước đầu tiên.* Trong một phản ứng, có những liên kết đứt và những liên kết mới hình thành. Năng lượng của con đèo ở giữa chúng không có trong hình (Tập O3 có các bản đồ cho việc này).

Vậy câu nói trung thực là: "Một đối tác dương trước hết sẽ bị kéo về phía này." Câu "nó phản ứng ở đây" cần một phép tính cho cả con đường, hoặc một thí nghiệm.
