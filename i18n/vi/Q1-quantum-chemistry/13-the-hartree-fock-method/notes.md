---
title: Ghi chú
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/notes.md
source_hash: 0363748a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Douglas Hartree công bố phương pháp cho nguyên tử của mình năm 1927, không lâu sau phương trình của Schrödinger [@wikipediahartreefock2026]. Trong những năm ấy, một vòng là công việc của nhiều tuần với một bảng số và một máy tính cơ học. Cha ông, William, khi ấy đã nghỉ hưu, làm nhiều phép tính trong số đó cùng với ông [@wikipediahartree2026]. Hartree còn dựng một cỗ máy để giải những phương trình như thế, ban đầu là một mô hình ghép từ các mảnh của bộ đồ chơi Meccano [@wikipediahartree2026]. Năm 1930, John Slater và Vladimir Fock, mỗi người một cách độc lập, chỉ ra rằng hàm của Hartree không có sự đổi dấu của Pauli, và phần trao đổi được đưa vào [@wikipediahartreefock2026]. Có phần trao đổi thì công việc nhiều hơn hẳn, nên phương pháp ít được dùng cho đến khi có máy tính điện tử vào những năm 1950.
:::

Năm 1951, Roothaan và Hall thay các bảng số bằng những cách trộn của các hàm cho trước, và phương trình trở thành phương trình của các ma trận [@wikipediaroothaan2026]. Với bài báo của Hall, chúng tôi đọc phần tóm tắt [@hall1951], và với bài của Boys về các hình chuông cũng vậy [@boys1950]. Bài báo của Koopmans có từ năm 1934. Chúng tôi đọc *về* nó chứ chưa đọc chính bài ấy [@wikipediakoopmans2026].

Cuộc tìm kiếm $\ce{HeH+}$ trên bầu trời kéo dài mấy chục năm. Trong phòng thí nghiệm, ion này được tạo ra năm 1925. Vạch ở 149,1 micrômét nằm trong một vùng mà không khí hấp thụ ánh sáng, nên máy đo phải bay trên một chiếc máy bay. Chúng tôi đọc phần tóm tắt của bài báo năm 2019 [@gusten2019]. Bài ấy nêu tên tinh vân NGC 7027.

Các con số của chương này đến từ ba nơi. Các tấm thẻ và các vòng đến từ những chương trình của chúng tôi. Việc chọn ví dụ thì không: $\ce{HeH+}$ ở 1,4632 bohr với $\zeta$ = 2,0925 và 1,24 là ví dụ giải sẵn trong giáo trình *Modern Quantum Chemistry* của Szabo và Ostlund. Chúng tôi biết điều này qua người khác, không mở cuốn sách ấy, và không so các con số của mình với các con số trong đó. Các phép tính lớn được làm bằng chương trình tự do PySCF, phiên bản 2.15.1. Các con số đo được có ghi nguồn bên cạnh. @ex:scf-one-of-each đã được kiểm tra trên một lưới điểm.

## Một câu hỏi còn bỏ ngỏ

Cuộc đi nào dừng lại cũng đã tìm được một chỗ phẳng. Làm sao *chắc chắn* rằng không có chỗ nào thấp hơn? Có một phép thử cho vùng lân cận: thay đổi mỗi orbital một chút và xem năng lượng có đi xuống được không. Nó cho bạn biết rằng bạn không đứng trên một cái đèo. Nhưng nó không nói gì về một thung lũng sâu hơn ở sau ngọn đồi kế tiếp. Với một phân tử lớn có nguyên tử kim loại, các chương trình có thể dừng lại ở nhiều chỗ có năng lượng khác nhau, và người ta bắt đầu lại từ những đám mây khác rồi lấy chỗ kết thúc thấp nhất tìm được. Chưa có phương pháp nào đang được dùng mà chứng minh được điều ấy cho mọi phân tử trong một thời gian chấp nhận được. Chương này có hai hàm và một thung lũng, và ở đó bạn nhìn thấy tất cả.

## Đọc tiếp ở đâu

- Chương 14 lấy 0,041 $E_\mathrm{h}$ mà hydrogen còn thiếu, và tìm ra một phần của nó bằng một bảng hai nhân hai.
- Q2 có các bộ hàm mà người ta chọn, và cách dùng một chương trình mà không bị nó đánh lừa.
- Q4 có các phương pháp làm việc với mật độ chứ không với định thức.
- Trang về phương pháp Hartree-Fock có lịch sử của nó và dạng tổng quát của các phương trình [@wikipediahartreefock2026].
