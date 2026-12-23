---
title: Helium
source: content/Q1-quantum-chemistry/08-helium/index.md
source_hash: 0e49c8e4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một quả bóng bay nằm sát trần nhà. Khí ở trong nó đơn giản đến mức một chất khí khó mà đơn giản hơn. Các nguyên tử của nó không tạo thành phân tử, và mỗi nguyên tử có một hạt nhân và hai electron. Trên bàn, bên dưới quả bóng, có một trang giấy đầy công thức. Nó bắt đầu trôi chảy: một lực hút, một lực hút nữa, một lực đẩy. Rồi ở giữa một dòng, nét bút dừng lại (@fig:hli-opening-balloon-and-page).

::: figure fig:hli-opening-balloon-and-page {fig=q1-08-opening-balloon-and-page width=0.95}
Một quả bóng bay chứa helium (heli), và một trang giấy trên đó có người đã thử giải nó. Hình vẽ, không phải ảnh chụp.
:::

Với hydrogen (hiđro) thì trang giấy đã được viết đến hết. Chương 5 tìm ra mọi mức của nó bằng một công thức ngắn. Với các hằng số ngày nay, công thức ấy cho 13,5983 eV để lấy electron đi, và bảng ghi 13,5984 eV [@kramida2024]. Hai số chỉ khác nhau một phần trong 90 000.

Bây giờ hãy thêm một electron. Định luật vẫn thế, phương trình sóng vẫn thế, chỉ có thêm một số hạng. Vậy mà chưa ai viết được hàm sóng của nguyên tử này thành một công thức có chỗ kết thúc. Giữa một và hai, điều gì đã hỏng?

Đây không phải là chuyện riêng của helium. Mọi nguyên tử sau hydrogen đều gặp đúng cái khó ấy, và mọi phân tử có từ hai electron trở lên cũng vậy. Tất cả các phương pháp trong phần còn lại của cuốn sách này là những cách sống chung với một số hạng không chịu biến đi. Helium là nơi nhỏ nhất để gặp nó. Ở đây bạn vẫn làm được bằng bút chì, và bạn thấy được mỗi ý tưởng đem lại bao nhiêu, tính bằng electronvolt.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được vì sao lực đẩy giữa hai electron không để bài toán tách thành hai bài toán dễ;
- tính được lực đẩy ấy tốn trung bình bao nhiêu, nhờ các lớp vỏ tích điện;
- ước lượng năng lượng của helium qua từng bước, bước sau tốt hơn bước trước;
- nói được con số 1,69 cho kích thước của đám mây có nghĩa gì, và không có nghĩa gì;
- phân biệt hai cách mà các electron tránh nhau, và nói được vì sao ion hydrogen có hai electron cần đến chúng;
- so helium với các anh em của nó, từ H⁻ đến Ca¹⁸⁺, bằng một công thức.

## Bạn đã sẵn sàng chưa?

1. Với hydrogen, bạn thử hàm $\mathrm{e}^{-\zeta r}$. Năng lượng trung bình của nó là $\tfrac12\zeta^2 - \zeta$, tính bằng hartree. $\zeta$ nào là tốt nhất, và năng lượng là bao nhiêu?
2. Cả hai electron của helium ở trong cùng một orbital 1s. Spin của chúng phải thế nào?
3. Electron ngoài cùng của sodium (natri) đứng trước một hạt nhân có mười một proton. Vì sao nó lại bị giữ yếu như vậy?

Đáp án như sau. Câu 1: độ dốc $\zeta - 1$ bằng 0 khi $\zeta = 1$, và năng lượng là $-\tfrac12$ hartree. Đó là năng lượng đúng của hydrogen (Chương 7). Câu 2: hai spin tạo thành một singlet: một lên và một xuống, trong cách kết hợp đổi dấu khi bạn đổi chỗ hai electron (Chương 6). Khi ấy phần orbital giữ nguyên lúc bạn đổi chỗ chúng. Câu 3: mười electron khác nằm ở giữa, và chúng che gần hết hạt nhân (@mod:pul-effective-charge trong P1). Nếu câu 1 khó, hãy trở lại Chương 7. Chương này làm lại đúng việc ấy, với thêm một số hạng.

## Dự đoán

Hãy bỏ lực đẩy giữa hai electron đi rồi tính năng lượng của helium. Kết quả quá thấp hay quá cao? Và nó sai một phần mười, một phần ba hay một nửa? Hãy viết cả hai câu trả lời ra giấy. @sec:hli-without-the-push có phần so sánh.
