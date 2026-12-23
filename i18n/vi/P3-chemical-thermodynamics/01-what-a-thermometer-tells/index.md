---
title: Nhiệt kế cho bạn biết điều gì?
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/index.md
source_hash: febd3b85
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:zer-opening {fig=p3-01-opening-three-on-a-table width=1}
Một mặt bàn vào buổi sáng. Một chiếc thìa thép, một chiếc thìa gỗ và một tờ khăn giấy đã nằm đó từ tối hôm trước, trong căn phòng 20 °C. Hình vẽ, không phải ảnh chụp.
:::

Buổi tối, có người để quên ba thứ trên bàn bếp: một chiếc thìa thép, một chiếc thìa gỗ và một tờ khăn giấy. Không bếp nào bật, không cửa sổ nào mở. Sáng ra, bạn vào bếp và lần lượt chạm vào từng thứ. Thép thì lạnh. Gỗ không lạnh cũng không ấm. Giấy gần như âm ấm.

Trong ba thứ, thứ nào có nhiệt độ thấp nhất? Hãy bỏ phiếu trước khi đọc tiếp:

1. Chiếc thìa thép. Ai sờ cũng thấy thế.
2. Tờ khăn giấy. Nó nhẹ quá nên nguội trước tiên.
3. Không thứ nào cả. Cả ba có cùng một nhiệt độ.
4. Không có nhiệt kế thì không ai nói được.

Phần lớn chúng ta đều đã có ý kiến về chuyện này, và bàn tay đứng về phía câu trả lời số 1. Bây giờ hãy giả sử ta đặt một nhiệt kế tốt lên thép một lúc, rồi lên gỗ, rồi lên giấy. Sau mười tiếng trong cùng một căn phòng, nó sẽ chỉ ba lần cùng một số, 20,0 °C. Bàn tay sai, hay nhiệt kế sai?

Không bên nào sai. Hai bên trả lời hai câu hỏi khác nhau. Chương này đi tìm xem nhiệt kế trả lời câu hỏi nào. Chuyện có vẻ dễ, vì bạn dùng nhiệt kế từ hồi còn nhỏ. Nhưng hãy nghĩ xem nó làm gì. Nhiệt kế nằm trên chiếc thìa và cho bạn thấy độ dài của một sợi chất lỏng. Sợi ấy ở trong ống thuỷ tinh, đâu có ở trong thìa. Ai cho ống thuỷ tinh cái quyền nói thay chiếc thìa?

Bạn sẽ tìm thấy câu trả lời trong một định luật được đặt tên sau cùng mà lại đứng đầu tiên. Vì vậy nó mang số không. Rồi bạn sẽ cần một con số cho nóng và lạnh, không phụ thuộc vào chất lỏng trong ống, và một chất khí sẽ cho bạn con số ấy. Có nhiệt độ là bạn đã có một trong những đại lượng mô tả trạng thái của một hệ. Cuối chương là một phép thử để phân biệt những đại lượng như thế với mọi đại lượng khác. Các chương sau của tập này đều đứng trên phép thử ấy.

## Mục tiêu

Sau chương này bạn có thể:

- nói xem cái gì bằng nhau khi hai vật tiếp xúc với nhau đã thôi thay đổi, và cái gì thì không;
- từ áp suất trong một bình kín, tìm ra một con số cho nóng và lạnh mà chất khí nào cũng cho như nhau;
- vẽ ranh giới của một hệ, gọi tên những gì đi qua ranh giới ấy, và nói cần bao nhiêu con số để xác định trạng thái của hệ;
- dùng lập luận hoặc phép tính để quyết định xem một đại lượng chỉ phụ thuộc vào trạng thái, hay còn phụ thuộc cả vào đường đi.

## Bạn đã sẵn sàng chưa?

1. Một mol khí lí tưởng ở 300 K trong 10 L. Áp suất của nó là bao nhiêu bar? Tập P1 có định luật chất khí ở @sec:gas-one-law, và $R$ là \qty{0.08314}{L.bar/(K.mol)}.
2. 100 g nước toả ra bao nhiêu nhiệt khi nguội từ 50 °C xuống 30 °C? Mỗi gam cần 4,18 J cho mỗi kelvin.
3. Hai chiếc bình ở trong cùng một căn phòng, một bình chứa helium, một bình chứa nitơ. Trong bình nào các phân tử trung bình có nhiều động năng hơn? Hãy tìm ở @sec:gas-picture.
4. Hãy thử bước nhỏ $y\,\mathrm{d}x + x\,\mathrm{d}y$ bằng quy tắc ở @sec:var-exact. Có hàm nào đứng sau nó không?

Đáp án là: 2,49 bar; 8,36 kJ; không bình nào, vì giá trị trung bình chỉ phụ thuộc vào nhiệt độ; có, đó là hàm $xy$, vì cả hai độ dốc trong phép thử đều bằng 1.

Nếu thấy câu 4 khó, bạn đừng vội quay lại. Đến cuối @sec:the-path-forgets bạn mới cần nó, và ở đó có một ví dụ.

## Dự đoán

Hai viên nước đá to bằng nhau nằm trong cùng một căn phòng. Một viên nằm trên đáy một chiếc nồi thép úp ngược. Viên kia nằm trên một tấm thớt gỗ. Nồi và thớt đã ở trong phòng từ hôm qua.

- Viên nào chảy hết trước?
- Trước khi có nước đá, trong hai thứ, nồi và thớt, thứ nào lạnh hơn?

Hãy viết ra cả hai câu trả lời, kèm một lí do cho mỗi câu. Hai câu ấy có khớp với nhau không? Ở @lab:zer-three-spoons bạn có thể để nước đá phân xử.
