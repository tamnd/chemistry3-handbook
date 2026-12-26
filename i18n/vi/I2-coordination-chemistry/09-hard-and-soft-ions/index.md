---
title: Cứng và mềm
source: content/I2-coordination-chemistry/09-hard-and-soft-ions/index.md
source_hash: fa0dee9a
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:hsb-opening {fig=i2-09-opening-spoon-and-rocks width=1}
Một cái thìa bạc đã cắm vào lòng đỏ trứng, và hai hòn đá. Bauxite bên trái là quặng của nhôm, và ở đó oxygen giữ nhôm. Khoáng vật đỏ bên phải là cinnabar, quặng của thuỷ ngân, và ở đó lưu huỳnh giữ thuỷ ngân. Đồng xu trên hòn bauxite rộng 19 mm. Cái thìa là hình vẽ, còn hai hòn đá là ảnh chụp của Cục Khảo sát Địa chất Hoa Kỳ và Viện Thông tin Khoáng sản. Thuỷ ngân và các hợp chất của nó độc. Một hòn đá có thuỷ ngân chỉ nên ngắm trong ảnh hoặc sau tấm kính.
:::

Cắm một cái thìa bạc vào lòng đỏ trứng luộc, nó sẫm lại gần như tức thì. Văn phòng kiểm định bạc ở Birmingham viết như thế trên trang dành cho công chúng [@assayofficetarnish2026]. Lớp sẫm ấy là bạc sulfide. Lưu huỳnh thì từ quả trứng mà ra.

Bây giờ hãy nhìn những thứ khác trên bàn ăn sáng. Có nước, có không khí, và cả hai đều có oxygen. Có muối ăn, mà muối thì đầy chloride. Cái thìa đã gặp tất cả những thứ ấy bao năm nay. Vậy mà thứ nó nhận lại là chút lưu huỳnh trong quả trứng, và nó nhận trong chớp mắt.

Thứ hai là một hòn đá. Người ta đào thuỷ ngân lên dưới dạng một khoáng vật đỏ tên là cinnabar, và cinnabar là thuỷ ngân đi với lưu huỳnh, $\ce{HgS}$ [@handbookcinnabar]. Nhôm thì được đào lên dưới dạng bauxite, và ở đó oxygen giữ kim loại [@usgsbauxite2025]. Nước đã thấm qua cả hai loại đá suốt một thời gian dài. Oxygen cũng có sẵn cho thuỷ ngân. Thế mà thuỷ ngân vẫn đi với lưu huỳnh.

Còn thứ ba là một bảng số. Nó cho biết một ion kim loại trong nước giữ một ion fluoride, chloride, bromide hay iodide chặt đến đâu. Với sắt(III), các con số giảm dần theo hàng này. Với thuỷ ngân(II), chúng tăng dần, và số cuối gấp số đầu gần một triệu triệu lần.

Vậy một cái thìa, một hòn đá và một bảng số cùng nói một điều na ná nhau. Có những kim loại ta gặp cùng fluorine và oxygen. Có những kim loại ta gặp cùng iodine và lưu huỳnh.

*Ai chia nhóm các kim loại?*

Các nhà hoá học đã đặt tên cho hai nhóm, "cứng" và "mềm", và viết một quy tắc bốn chữ: cứng đi với cứng. Quy tắc này ngắn, dễ nhớ, và thường đúng. Nó có một mối nguy. Nó *nghe như* một lí do. Rồi sẽ có lúc bạn thấy mình nói "thuỷ ngân giữ iodide vì cả hai đều mềm", và với câu ấy bạn chưa giải thích được gì. Bạn vừa nói một điều hai lần.

Vì thế chương này đi theo một thứ tự khác với phần lớn sách. Các con số đến trước. Tên gọi chỉ đến khi bạn đã tự chia nhóm các kim loại. Sau đó ta tháo một con số ra xem bên trong có gì. Còn mục cuối dành cho những người đã thử quy tắc và tìm ra chỗ nó gãy.

## Mục tiêu

Sau chương này, bạn có thể:

- đọc hai thứ tự trái ngược nhau từ một bảng hằng số, và nói những con số nào được phép đứng cạnh nhau;
- chia các ion kim loại thành hai lớp và một nhóm giữa, chỉ bằng một phép đo;
- tách độ mạnh của một liên kết trong nước thành nhiệt và entropy;
- đoán bạn ghép của một kim loại, và nói lời đoán ấy đáng tin đến đâu;
- nêu một trường hợp chống lại quy tắc, và đặt một câu hỏi hay hơn.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn điều.

*Một hằng số và logarit của nó.* Với bước $\ce{M + X <=> MX}$ trong nước, hằng số là $K_1 = [\ce{MX}]/([\ce{M}][\ce{X}])$. Mỗi nồng độ đã chia cho 1 mol/L, nên $K_1$ không có đơn vị. Các giá trị trải qua nhiều luỹ thừa của mười đến nỗi người ta viết logarit. $\log K_1 = 3$ nghĩa là $K_1 = 1000$.

*Từ hằng số đến năng lượng.* $\Delta G^\circ = -RT \ln K$ (@der:far-k-gibbs). Ở 25 °C, mỗi luỹ thừa của mười đáng giá 5,71 kJ/mol.

*Nhiệt và entropy.* $\Delta G^\circ = \Delta H^\circ - T\,\Delta S^\circ$ (@der:why-gibbs). Một bước có thể đi được vì nó toả nhiệt, vì entropy tăng, hoặc vì cả hai.

*Nước đến trước.* Ion của một kim loại trong nước không để trần. Các phân tử nước đứng quanh nó, trong một phức có dấu ngoặc vuông và có số phối trí (@def:wer-coordination-number).

1. $\log K$ của một bước là 5, của một bước khác là 2. Hằng số thứ nhất lớn gấp mấy lần?
2. $\Delta G^\circ$ của một bước có $\log K = 2$ ở 25 °C là bao nhiêu?
3. Một bước thu vào 5 kJ/mol nhiệt mà vẫn đi rất xa về bên phải. Entropy của nó phải thế nào?
4. Trước khi fluoride đến, những gì đứng cạnh một ion $\ce{Al^3+}$ trong nước?

Câu trả lời là: một nghìn lần; $-11{,}4$ kJ/mol; nó tăng, và $T\,\Delta S^\circ$ lớn hơn 5 kJ/mol; sáu phân tử nước.

## Dự đoán

Bốn halide đến với sắt(III): fluoride, chloride, bromide, iodide. Cũng bốn halide ấy đến với thuỷ ngân(II).

- Sắt giữ halide nào chặt nhất? Hãy viết thứ tự từ mạnh nhất đến yếu nhất.
- Thuỷ ngân giữ halide nào chặt nhất? Hãy viết cả thứ tự này.
- Với thuỷ ngân, halide chặt nhất và halide lỏng nhất cách nhau bao xa: mười lần, một nghìn lần, một triệu lần, hay hơn nữa?

Hãy giữ tờ giấy lại. Trang đầu của mục sau có các con số.
