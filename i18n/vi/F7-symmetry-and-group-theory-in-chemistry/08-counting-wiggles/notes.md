---
title: Ghi chú
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/notes.md
source_hash: d603aa50
translator: agent:vi-2026-12
reviewed_by: ""
---

## Dành cho thầy cô

::: note {for=teachers}
Hãy bắt đầu bằng câu đố chứ không bằng công thức. Viết các số của nước lên bảng, để lớp nói "hai liên kết và một góc", rồi mới cho xem ammonia với bốn chỗ của nó. Cứ để câu đố ở lại trong lớp cho đến @ex:wig-ammonia.

Khó khăn thứ nhất là ý nghĩ mỗi liên kết có dải riêng. Hãy hỏi "liên kết nào có dải ở 3657?" rồi đợi. Hai học sinh đứng cạnh nhau, cùng cầm một sợi dây, có thể diễn hai kiểu của hai cái đu, bằng những bước chậm tại chỗ.

Khó khăn thứ hai là "nó trông vẫn thế, vậy nó đã ở lại". Các số viết trên nguyên tử chữa được lỗi này. Trong bài thực hành @lab:wig-nine-arrows, các tên khắc trên viên đất làm việc ấy, và khung an toàn của bài cũng dùng cho lớp học. Chưa có người nào làm thử bài này.

Khó khăn thứ ba là chữ $\mathrm{E}$ phải tính hai lần. Hãy cho lớp nhân rồi cộng sau *mỗi* lần đếm, cho đến khi thành thói quen.

Nếu chỉ có một tiết, hãy lấy @sec:wig-three-each, @sec:wig-half-turn và @ex:wig-water. Phần dẫn ra công thức có thể để sau, nhưng phân tử thẳng thì nên có ngay trong giờ đầu. Sulfur hexafluoride là một đoạn kết hay cho nhóm nào thích đếm. Cả lớp có thể chia nhau mười lớp phép.
:::

## Các con số từ đâu ra

- *Các chỗ đo được.* Tất cả đều đọc từ Computational Chemistry Comparison and Benchmark Database [@cccbdbfundamentals2022] và gõ vào một danh sách. Một chương trình đã so danh sách ấy với các trang đã lưu của cơ sở dữ liệu, từng dòng một. Nó cũng kiểm tra cho mỗi phân tử rằng các hàng trong danh sách đúng là các hàng của phép đếm. Cả mười hai phân tử đều đúng.
- *Tên các hàng.* Cơ sở dữ liệu cho mỗi chỗ một hàng. Với các phân tử của chương này, tên của nó cũng là tên trong tập này. Ở các sách khác, $\mathrm{B_1}$ và $\mathrm{B_2}$ hay đổi chỗ cho nhau, vì phân tử được đặt trong mặt phẳng $xz$.
- *Carbon dioxide.* Chỗ 1333 không phải là một vạch mà bạn thấy riêng ra được. Đó là giá trị khi không có sự xáo trộn mà Tập F1 mô tả (@sec:eig-fermi).
- *Các đặc biểu.* Không đặc biểu nào được gõ tay vào hình vẽ. Một chương trình của chúng tôi có các phép của mỗi phân tử dưới dạng ma trận. Nó đếm các nguyên tử ở lại, và nó cũng lấy tổng đường chéo của ma trận đầy đủ. Hai cách cho cùng kết quả với mọi phân tử trong chương này.
- *Các kiểu rung.* Các mũi tên trong hình vẽ dao động lấy từ một mô hình đơn giản, có lò xo cho các liên kết và cho các góc. Chúng tôi chọn độ cứng của lò xo để mô hình cho ra các chỗ đo được, sai lệch trong vòng năm phần trăm. Hàng của các kiểu này là chính xác. Độ dài các mũi tên là của mô hình chứ không phải của một phép đo, và những mũi tên ngắn nhất được vẽ dài hơn để bạn nhìn thấy.
- *Chưa tìm được.* Chúng tôi không biết nghiên cứu nào về các lỗi "mỗi liên kết có dải riêng", "nguyên tử đổi chỗ cũng được tính" và "một cặp là một dao động".

## Chương này dẫn đến đâu

Chương 9 hỏi những dao động nào lấy ánh sáng hồng ngoại. Tập F1, Chương 9, tìm các chỗ cho ba khối lượng trên một đường thẳng. Tập P5 đọc các phổ thật, với rất nhiều vạch bên cạnh mỗi dải. Tập Q2 tính các lò xo từ các electron.

## Hãy trò chuyện

1. Phép đếm chỉ cần hình dạng. Nếu bạn tìm thấy bốn chỗ cho một phân tử $\ce{XY3}$ trong ánh sáng hồng ngoại và ánh sáng Raman cộng lại, điều đó cho bạn biết gì về hình dạng của nó, và không cho biết gì?
2. Một dàn hợp xướng, một cây cầu và một phân tử đều có những nhịp riêng. Với cái nào bạn sẽ đếm như trong chương này, và bạn sẽ đặt gì vào chỗ của các nguyên tử?
3. Một cái bảng ghi "dao động kéo dãn C=O: 1700 đến 1750". Điều gì đúng trong câu này, và nó giấu đi điều gì?
