---
title: Ba ý nghĩ về các mức
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/09-three-ideas-about-levels.md
source_hash: 904737d6
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi ý nghĩ dưới đây đều đúng cho một hệ nào đó mà bạn đã gặp trước đây. Vì vậy ở đây chúng cũng có vẻ đúng. Chúng tôi đã tìm một nghiên cứu xem người học hay có những ý nghĩ này đến mức nào. Chúng tôi tìm thấy một bài báo năm 2016 về một danh sách các ý nghĩ như thế trong hoá học lượng tử, nhưng chưa đọc nó, nên không đưa ra con số nào.

::: misconception mis:scf-electrons-see-points (Phương pháp biết electron kia ở đâu)
*"Chương trình tính lực đẩy giữa các electron, vậy nó biết khi nào hai electron lại gần nhau."* Nó tính lực đẩy giữa các *đám mây*. Con số ấy là trung bình trên mọi chỗ của cả hai electron, mỗi electron được lấy trung bình riêng (@sec:scf-push-of-a-cloud). Trong @fig:scf-electrons-see-points, bức tranh bên trái không bao giờ được tính. Khi cùng spin, định thức có giữ hai electron xa nhau. Khi khác spin, nó không làm gì cả: nếu một electron của $\ce{H2}$ ở proton trái thì xác suất tìm thấy electron kia ở bên trái vẫn y như trước.
:::

::: figure fig:scf-electrons-see-points {fig=q1-13-error-electrons-see-points width=1}
Bên trái: điều người ta hình dung, lực đẩy giữa hai điểm trong một khoảnh khắc. Bên phải: điều phương pháp tính, lực đẩy giữa hai đám mây. Dù lúc đó electron 2 đang ở đâu, con số bên phải vẫn như nhau.
:::

::: misconception mis:scf-levels-add-up (Năng lượng là tổng của các mức)
*"Hai electron ở −0,918 cho −1,836."* Trong mô hình Hückel của Chương 12, đó là quy tắc, vì các công thức ở đó không có lực đẩy. Ở đây, mức nào cũng chứa lực đẩy của tất cả các electron khác, và tổng của chúng chứa mỗi lực đẩy hai lần (@sec:scf-levels-do-not-add-up, @fig:scf-levels-add-up). Hãy thử với helium: −1,836 so với −2,862 $E_\mathrm{h}$. Một dòng là sửa được, @eq:scf-half-sum. Lỗi ấy cũng nằm trong câu "phân tử này bền hơn vì mức cao nhất của nó thấp hơn". Các mức nói một electron có giá bao nhiêu. Năng lượng mới nói phân tử bền đến đâu.
:::

::: figure fig:scf-levels-add-up {fig=q1-13-error-levels-add-up width=1}
Hai tờ hoá đơn cho helium. Bên trái là tờ sai: hai mức, và lực đẩy bị ghi hai lần. Bên phải là tờ đúng: từng electron khi chỉ có một mình, và lực đẩy ghi một lần.
:::

::: misconception mis:scf-more-functions (Thêm hàm thì được đáp án chính xác)
*"Với một bộ hàm đủ lớn thì phép tính là chính xác."* Nó tiến đến một giới hạn, gần bao nhiêu tuỳ ý, và giới hạn ấy không phải là năng lượng chính xác (@sec:scf-never). Trong @fig:scf-never-gives, các điểm màu xanh dừng lại ở chỗ quá cao. Thêm hàm thì các *orbital* tốt hơn. Đám mây trung bình vẫn như cũ. Nếu một bảng ghi "cc-pV5Z, hội tụ đến tám chữ số thập phân" thì tám chữ số ấy là của mô hình. Hãy hỏi về phương pháp trước, và hỏi về các hàm sau.
:::
