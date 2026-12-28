---
title: Bản đồ các phương pháp
source: content/Q2-computational-chemistry/02-the-map-of-methods/index.md
source_hash: "f84645a2"
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:lev-opening {fig=q2-02-opening-nine-boxes width=1}
Cửa hàng của chương này. Chín cái hộp, trong hộp nào cũng là một thứ như nhau. Trên mỗi hộp có ghi giá tăng mấy lần khi phân tử lớn gấp đôi, và hộp ấy sai trung bình bao nhiêu với mười lăm phản ứng. Các năng lượng lấy từ một bảng của người khác [@cccbdbenergy2022], còn đáp án đúng lấy từ bộ W4-11 [@karton2011].
:::

Có một cửa hàng bán cùng một thứ trong chín cái hộp. Trong mỗi hộp là năng lượng của một phân tử. Giá phải trả là thời gian máy tính, và nó tăng theo phân tử. Khi phân tử lớn gấp đôi, có một hộp đắt gấp 8 lần, phần lớn đắt gấp 16 lần, và hai hộp đắt gấp 128 lần. Trên mỗi hộp còn ghi nó sai bao nhiêu với mười lăm phản ứng đã biết đáp án.

Trả nhiều tiền hơn thì có mua được sai số nhỏ hơn không? Thường là có, nhưng hãy nhìn kĩ. Hộp CCSD(T)/cc-pVDZ là một trong hai hộp đắt nhất, thế mà nó sai 30 kJ/mol. Hộp HF/cc-pVTZ rẻ hơn nhiều thì sai 28. Còn hộp có sai số nhỏ nhất, 8,5 kJ/mol, lại không nằm trong hai hộp đắt nhất. Đó là MP2/cc-pVTZ.

Các cái tên chẳng giúp bạn được bao nhiêu. Chúng trông như số hiệu xe buýt: HF/STO-3G, PBE/cc-pVTZ, CCSD(T)/cc-pVTZ. Người bán hàng chỉ nhún vai. "Hộp nào cũng có người mua," ông nói. **Bạn lấy hộp nào?**

Sẽ thật dễ nếu các hộp đứng trên một cái thang, bậc sau đắt hơn và tốt hơn bậc trước. Đó là hình ảnh đến đầu tiên trong đầu, và ngay @fig:lev-opening đã không khớp với nó. Trong chương này bạn sẽ có một hình ảnh tốt hơn. Các phương pháp nằm trên một tấm bản đồ có hai hướng. Bạn sẽ học cách đọc những cái tên như đọc vị trí trên bản đồ, đoán giá trước khi trả tiền, và xem sai số trước khi tin.

::: figure fig:lev-three-views {fig=q2-02-three-views-one-molecule-many-numbers width=1}
Ethanol qua ba góc nhìn. Bạn thấy một chất lỏng trong suốt trong chai. Nó gồm những phân tử có chín nguyên tử. Và mỗi phương pháp lại cho một phân tử như thế một năng lượng toàn phần khác. Các năng lượng lấy từ một bảng của người khác [@cccbdbenergy2022].
:::

Ethanol, một chất lỏng dễ bắt lửa [@cameoethanol2026], là một trong mười tám phân tử đứng sau các hộp. @fig:lev-three-views cho năng lượng toàn phần của nó theo vài phương pháp. Giá trị cao nhất và thấp nhất cách nhau gần 3 $E_\mathrm{h}$, khoảng 7800 kJ/mol. Phân tử chỉ có một năng lượng, vậy phần lớn các con số này phải sai rất nhiều. Nhưng không có gì phải tuyệt vọng: một câu hỏi là một hiệu số, và trong hiệu số thì phần lớn sai số triệt tiêu, như Chương 1 đã cho thấy. Triệt tiêu được bao nhiêu, đó chính là chỗ phân biệt hộp tốt với hộp dở.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được mỗi họ phương pháp đưa vào những gì, và bỏ ra ngoài những gì;
- đọc to một cái tên như B3LYP-D4/def2-TZVP//GFN2-xTB;
- ước lượng thời gian tăng ra sao khi phân tử lớn gấp đôi;
- chọn phương pháp cho một cấu trúc, cho một phản ứng, cho hai phân tử chỉ chạm vào nhau, và bảo vệ được lựa chọn ấy;
- nói được khi nào thì không được dùng phương pháp một định thức nào cả.

## Bạn đã sẵn sàng chưa?

1. Trong phương pháp của Hartree và Fock, "tự hợp" nghĩa là gì?
2. Một định thức với các orbital tốt nhất vẫn cho năng lượng quá cao. Còn thiếu điều gì?
3. Bốn sai số là +3; −3; +5 và −5 kJ/mol. Trung bình của chúng là bao nhiêu, và trung bình của các độ lớn là bao nhiêu?
4. Tích của hai đường cong hình chuông trên hai nguyên tử lại là một đường cong hình chuông. Vì sao điều này tốt cho máy tính?

Đáp án như sau. Câu 1: các orbital tạo ra một đám mây, và trong đám mây ấy lại hiện ra đúng các orbital đó (@def:scf-self-consistent). Câu 2: các electron tránh nhau ở từng khoảnh khắc, mà một định thức thì không biết điều này (@def:mis-correlation-energy). Câu 3: trung bình là 0, còn độ lớn trung bình là 4 kJ/mol, vậy hãy nhìn cả hai. Câu 4: khi ấy tích phân nào cũng có một công thức ngắn (@sec:scf-three-bells). Nếu đáp án câu 2 còn mới với bạn, hãy đọc @sec:mis-count-pairs trước.

## Dự đoán

Một phương pháp cần một phút cho ethanol, và thời gian của nó tăng theo luỹ thừa bảy của kích thước. Với một phân tử lớn gấp đôi, nó cần bao lâu?

- A: khoảng 2 phút;
- B: khoảng 14 phút;
- C: khoảng 2 giờ.

Hãy viết ra chữ cái bạn chọn và một lí do. @ex:lev-twice-as-large có câu trả lời.
