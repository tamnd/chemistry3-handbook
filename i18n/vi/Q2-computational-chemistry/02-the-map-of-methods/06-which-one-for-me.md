---
title: Cái nào hợp với tôi?
source: content/Q2-computational-chemistry/02-the-map-of-methods/06-which-one-for-me.md
source_hash: "49a3abdc"
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại cửa hàng có chín cái hộp. Đến giờ bạn đã đọc được các cái tên. Còn lại là dòng thứ hai trên mỗi hộp: nó đã sai bao nhiêu?

## Mười lăm phản ứng {#sec:lev-fifteen-reactions}

Với năng lượng tách một phân tử nhỏ ra thành các nguyên tử của nó, có những giá trị quy chiếu tốt hơn nhiều so với mọi thứ trong cửa hàng của chúng ta. Bộ W4-11 có chúng cho nhiều phân tử [@karton2011]. Chúng tôi lấy mười tám phân tử của bộ ấy mà chương này cần, và viết mười lăm phản ứng với chúng: ammonia từ các đơn chất, ethanol từ ethene và nước, sự cháy của methane, và những phản ứng khác. Trang dữ liệu có đủ cả. Một phản ứng là chuyện một cái vòng gồm hai nguyên tử carbon và một nguyên tử oxygen mở ra thành acetaldehyde. Cái vòng ấy, oxirane, vừa độc vừa cháy được [@wikipediaethyleneoxide2026]. Nhiều khí khác trong số này cũng cháy được, và vài khí độc, trong đó có carbon monoxide [@epaco2026]. Ở đây tất cả chỉ là những cái tên trong một phương trình.

Năng lượng theo chín phương pháp của chúng ta lấy từ cùng cơ sở dữ liệu với tấm bản đồ của nước [@cccbdbenergy2022]. Mỗi phương pháp đứng ở cấu trúc mà chính nó tìm ra. Có một ngoại lệ: với ethanol, CCSD(T) đứng ở cấu trúc của B3LYP/6-31G*. Sai số là năng lượng tính ra trừ đi giá trị quy chiếu.

::: figure fig:lev-errors {fig=q2-02-errors-for-fifteen-reactions width=1}
Sai số của chín phương pháp với mười lăm phản ứng, tính bằng kJ/mol. Mỗi điểm là một phản ứng. Số không là giá trị quy chiếu của W4-11 [@karton2011]. Các sai số được tính từ những năng lượng trong CCCBDB [@cccbdbenergy2022].
:::

::: example ex:lev-fifteen (Trung bình, độ lớn trung bình, trường hợp tệ nhất)
*Một hàng của @fig:lev-errors nói gì?*

Hãy lấy hàng của B3LYP/cc-pVTZ.

*Trung bình.* Nó là +9,8 kJ/mol. Mười sai số dương và năm sai số âm, vậy các năng lượng phản ứng ra quá cao nhiều lần hơn là quá thấp.

*Độ lớn trung bình.* Nó là 16,7 kJ/mol. Khoảng một nửa số sai số nhỏ hơn 8, và vài sai số lớn hơn nhiều.

*Trường hợp tệ nhất.* Sự cháy của methane sai +76,3 kJ/mol. Năng lượng của nó là −811,8, còn B3LYP cho −735,5.

*Đọc nó.* Tệ thứ nhì là sự cháy của hydrogen, với +58,5. Cả hai phản ứng đều dùng khí oxygen. Bỏ hai phản ứng này ra thì độ lớn trung bình là 8,9 kJ/mol. Vậy hàng này nói hai điều: tốt với phần lớn, kém khi có $\ce{O2}$.

*Những gì đã bỏ ra ngoài.* Trung bình không biết phản ứng nào là phản ứng của bạn.
:::

Bây giờ hãy đi dọc xuống các hàng. HF sai 135 kJ/mol trong bộ nhỏ nhất và 28 trong cc-pVTZ. Với bộ hàm tốt hơn, B3LYP giảm từ 43 xuống 17, và CCSD(T) từ 30 xuống 9,0. Vậy bộ hàm quan trọng ngang phương pháp. Hai hàng tốt nhất không có thứ tự rõ ràng. MP2 có 8,5 kJ/mol và CCSD(T) có 9,0, mà mười lăm phản ứng thì không phân xử nổi một chênh lệch nhỏ như thế. Ta cũng sẽ thấy rằng một phần thành công của MP2 là may mắn (@fig:lev-higher).

::: figure fig:lev-price-error {fig=q2-02-error-against-price width=1}
Độ lớn trung bình của sai số với mười lăm phản ứng, theo giá của một phân tử lớn gấp đôi. Giá này chỉ tính luỹ thừa của phương pháp (@law:lev-scaling) và không tính đến cỡ của bộ hàm. Càng sang trái và càng thấp thì càng tốt.
:::

Nếu tiền lúc nào cũng mua được con số tốt hơn, các điểm phải đi xuống từ trái sang phải. Chúng không như vậy. Ở cột 16 lần, bạn thấy những sai số từ 17 đến 135 kJ/mol. Ở cột 128 lần, một hộp có 9 và hộp kia có 30. Không ai nên mua CCSD(T)/cc-pVDZ cho một phản ứng. Phương pháp đắt tìm ra cách các electron tránh nhau, còn bộ hàm nhỏ thì không cho chúng chỗ để tránh.

Một trung bình giấu đi trường hợp xấu, mà phân tử của bạn có thể chính là trường hợp xấu. Vậy hãy nhìn cả trường hợp tệ nhất (@fig:lev-worst).

::: figure fig:lev-worst {fig=q2-02-worst-reaction-named width=1}
Sai số lớn nhất của mỗi phương pháp, và phản ứng nơi nó xảy ra.
:::

Với tám trong chín phương pháp, đó là sự cháy của methane. Phân tử $\ce{O2}$ có hai electron ngồi riêng và không cùng làm một liên kết nào, và phần lớn các phương pháp mất đi thứ gì đó khi hai electron ấy tìm được bạn. Nếu phản ứng của bạn dùng khí oxygen, hãy chờ đợi trường hợp xấu.

## Hai vế như nhau {#sec:lev-same}

Năng lượng của một phản ứng là một hiệu số nhỏ giữa những con số lớn (@sec:pln-what-cancels). Nó tốt vì các sai số triệt tiêu, và chúng chỉ triệt tiêu khi chúng là những sai số giống nhau.

::: law law:lev-same-for-both (Hai vế như nhau) {lean="none: một quy tắc làm việc tốt chứ không phải một mệnh đề toán học"}
Mọi năng lượng trong một hiệu số đều đến từ cùng phương pháp, cùng bộ hàm, cùng lưới điểm và cùng hiệu chỉnh. Nếu một thứ trong đó thay đổi ở một vế, nó phải thay đổi ở mọi vế.
:::

Nghe như một quy tắc mà không ai vi phạm. Nó bị vi phạm khi một phân tử lớn "tốn quá trong bộ hàm lớn", hoặc khi một con số được lấy từ một cái bảng cũ. Điều vô lí sinh ra từ đó rất lớn, như @fig:lev-mixing sẽ cho thấy.

## Câu hỏi khác, thứ tự khác {#sec:lev-other-question}

Phương pháp tốt nhất cho phản ứng có tốt nhất cho hình dạng không? Trong một phản ứng, các liên kết đứt ra và hình thành. Khi một mạch xoay thì không liên kết nào thay đổi, chỉ có hai đầu mạch lại gần nhau và hút nhau một chút.

::: figure fig:lev-other {fig=q2-02-same-method-other-question width=1}
Tám phương pháp, hai câu hỏi. Bên trái là độ lớn trung bình của sai số với mười lăm phản ứng của chúng ta. Bên phải là độ lớn của sai số với một khoảng chênh, giữa hai hình dạng của butane. Giá trị quy chiếu của nó là 2,50 kJ/mol, lấy từ bộ ACONF [@goerigk2017]. Mỗi đường nối hai chỗ của một phương pháp. HF/STO-3G không được vẽ.
:::

Các đường cắt nhau. Với phản ứng, B3LYP/cc-pVTZ và ωB97X-D/cc-pVTZ tốt ngang nhau. Với butane, ωB97X-D sai 0,15 kJ/mol còn B3LYP sai 1,2, gần bằng nửa cả khoảng chênh. Ở dạng gập, hai đầu mạch đến gần nhau và hút nhau, mà B3LYP thì không biết lực hút này. CCSD(T)/cc-pVDZ, một món mua hớ khi dùng cho phản ứng, ở đây lại không tệ: 0,33 kJ/mol. Một khoảng chênh là một phép thử mỏng manh, và Chương 7 có thêm nhiều phép thử nữa.

Vậy "phương pháp tốt nhất" chưa phải là một câu trọn vẹn. Tốt nhất cho việc gì?

## Lựa chọn cho năm việc {#sec:lev-choice}

::: figure fig:lev-choice {fig=q2-02-choice-table width=1}
Năm việc và lựa chọn đầu tiên cho mỗi việc. Cột cuối là giá của một phân tử lớn gấp đôi. Chỗ nào bảng có số thì sai số lấy từ @fig:lev-errors. Dòng cuối chỉ có chữ, vì trong bảng của chúng ta không có kim loại nào.
:::

**Một cấu trúc.** Cấu trúc dễ tha thứ. Một phiếm hàm có hiệu chỉnh cùng một bộ hàm như def2-SVP hay def2-TZVP là đủ cho phần lớn các phân tử. Phiếm hàm lai có đáng tiền ở đây không thì còn đáng ngờ: Bursch và các đồng tác giả chỉ dùng nó cho cấu trúc khi có lí do tốt [@bursch2022].

**Năng lượng của một phản ứng.** Một phiếm hàm lai có lực hút tầm xa, trong cc-pVTZ, def2-TZVP hoặc tốt hơn, cho cả hai vế. Nếu phân tử nhỏ, thêm một năng lượng theo CCSD(T) để thử.

**Một con đèo.** Ở đó các liên kết đã đứt một nửa, và các phiếm hàm không có trao đổi từ HF thường đặt đèo quá thấp. Bắt đầu bằng một phiếm hàm lai thì an toàn hơn, và Chương 5 cho thấy cách thử nó.

**Hai phân tử chạm vào nhau.** Không dùng thứ gì thiếu hiệu chỉnh cho lực hút tầm xa. Và bộ hàm cần có những hàm vươn ra xa, chủ đề của Chương 3.

**Một kim loại có lớp d đầy một nửa.** Trước hết hãy hỏi có được phép dùng một định thức không (@law:lev-one-determinant). Nếu bạn không biết, không con số nào của chương này giúp được bạn. Tập Q4 có một chương về việc này.

Lúc nào bạn cũng có thể bảo vệ một lựa chọn bằng hai câu. Câu thứ nhất nói vì sao phương pháp này hợp với câu hỏi. Câu thứ hai nói nó đã sai bao nhiêu trong một trường hợp có đáp án đã biết. Nếu chưa viết được câu thứ hai, hãy làm phép thử trước (@law:pln-known-first).

## Tin nó đến đâu {#sec:lev-trust}

Bảng của chúng ta có mười lăm phản ứng, tất cả đều với những phân tử nhỏ của hydrogen, carbon, nitrogen và oxygen. Đó là một phép thử nhỏ. Nó cho thấy rõ những chênh lệch lớn: một thừa số mười giữa hai phương pháp sẽ không biến mất khi có thêm phản ứng. Nó không phân xử được những chênh lệch nhỏ. Khi sai số trung bình của hai phương pháp chỉ cách nhau 1 kJ/mol, mười lăm phản ứng khác có thể đảo ngược thứ tự của chúng.

Bộ hàm cũng quan trọng. CCSD(T) trong cc-pVTZ chưa phải là hết sức của CCSD(T). Với năng lượng khi tạo ra nước, sai số của nó giảm từ 14 kJ/mol trong bộ này xuống chưa đến 1 trong bộ lớn nhất của @fig:lev-map. MP2 thì trông đẹp trong bảng của chúng ta hơn thực lực của nó. Cũng qua bước ấy, sai số của nó đi từ +4 đến −12 kJ/mol.

Các năng lượng lấy từ một bảng của người khác. Chúng tôi không chạy lại. Chúng tôi đã xem sai số của cả mười lăm phản ứng, và không sai số nào lớn đến mức phải có một dòng sai trong bảng đứng sau nó. Và mỗi phương pháp có cấu trúc của riêng nó, nên một phần nhỏ của mỗi sai số thuộc về cấu trúc.

Muốn có câu trả lời tốt hơn, hãy xem những phép thử lớn hơn. Goerigk và các đồng tác giả so 217 biến thể của các phiếm hàm trên 1505 năng lượng tương đối, và viết rằng họ không khuyên dùng một số phiếm hàm được ưa chuộng, trong đó có B3LYP [@goerigk2017]. Liang và Head-Gordon so 29 phiếm hàm trên 137 bộ dữ liệu [@liang2025]. Chương 12 cho thấy người ta làm một phép thử như thế ra sao, và bạn tự làm phép thử của mình thế nào.

::: check chk:lev-defend
1. @fig:lev-defend có ba lựa chọn, mỗi lựa chọn kèm một lí do. Một trong số đó là kém. Lựa chọn nào, và bạn sẽ nói gì với tác giả của nó?
2. Sai số của một phương pháp với ba phản ứng là +6; −9 và +3 kJ/mol. Trung bình, độ lớn trung bình và trường hợp tệ nhất là bao nhiêu?
3. Vì sao không được phép "B3LYP/def2-TZVP cho các chất đầu, B3LYP/6-31G* cho sản phẩm lớn"?
:::

::: figure fig:lev-defend {fig=q2-02-check-defend-a-choice width=0.95}
Dành cho câu 1 của @chk:lev-defend. Ba người bảo vệ một lựa chọn.
:::
