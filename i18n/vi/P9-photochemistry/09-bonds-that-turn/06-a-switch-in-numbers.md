---
title: Một công tắc bằng những con số
source: content/P9-photochemistry/09-bonds-that-turn/06-a-switch-in-numbers.md
source_hash: dd337705
translator: agent:vi-2026-12
reviewed_by: ""
---

**Mọi con số của bài này đều do chúng tôi tự nghĩ ra. Không chất có thật nào có chúng.** Chúng tôi chọn sao cho các phép tính ngắn và các câu trả lời khác nhau. Có những con số đo được cho azobenzene trong methanol [@ladanyi2017], nhưng bài báo không mở, và chúng tôi chỉ đọc bản tóm tắt của nó.

**Chưa có người nào làm thử bài này.** Một chương trình đã làm các phép tính. Chưa lớp nào làm.

::: lab lab:ret-a-switch-in-numbers (Màu nào bật công tắc, và màu nào tắt nó?) {kind=data data=P9/switch-model materials=none}

*Câu hỏi.* Một công tắc có hai dạng, và trên bàn có ba màu. Màu nào cho nhiều dạng cong nhất? Màu nào cho ít nhất? Và màu nào đến nơi trước?

| Màu | $\varepsilon_t$, thẳng | $\varepsilon_c$, cong | $\Phi_{t\to c}$ | $\Phi_{c\to t}$ |
| :--- | ---: | ---: | ---: | ---: |
| 340 nm | 20 000 | 1500 | 0,15 | 0,35 |
| 390 nm | 1000 | 1000 | 0,20 | 0,40 |
| 440 nm | 400 | 1500 | 0,25 | 0,50 |

: Công tắc tự nghĩ ra. $\varepsilon$ tính bằng L/(mol cm). Cũng những con số này nằm trong tệp `switch.csv` của thư mục dữ liệu.

*Trước khi bắt đầu.* Ở 390 nm, cả hai dạng nhận phần ánh sáng như nhau. Hãy viết ra hỗn hợp mà bạn dự đoán ở đó.

*Các bước.*

1. Với mỗi màu, tính hai tích $\varepsilon_t\Phi_{t\to c}$ và $\varepsilon_c\Phi_{c\to t}$.
2. Tính $x_\mathrm{pss}$ từ @eq:ret-mixture.
3. Cộng hai tích của mỗi màu. Tổng này là tốc độ của sự tiến gần, cho những ngọn đèn cho số photon như nhau.
4. Vẽ cho mỗi màu một thanh dài 10 cm, và tô màu phần cong.
5. Chọn một màu cho "bật" và một màu cho "tắt".

*Các câu hỏi.*

- *(a)* Dự đoán của bạn cho 390 nm có đúng không? Ở đó điều gì quyết định?
- *(b)* Bạn bắt đầu với các phân tử thẳng, chiếu 340 nm cho đến hết, rồi 440 nm cho đến hết. Phần cong thay đổi bao nhiêu?
- *(c)* Một nhà sản xuất nói: "Công tắc của chúng tôi đi từ 0 đến 100 phần trăm." Với hai con số nào trong mười hai con số thì điều đó có thể xảy ra, và chúng phải là bao nhiêu?
- *(d)* Với 340 nm, công tắc dừng lại sau mười giây. Cùng đoạn trở về ấy mất bao lâu với 440 nm, cho một ngọn đèn có số photon như nhau?

*Những gì chúng tôi tìm được bằng một chương trình.* Các hỗn hợp là 85,1; 33,3 và 11,8 phần trăm dạng cong. Các tổng là 3525, 600 và 850. *(a)* Ở 390 nm ánh sáng được chia đều, vì vậy chỉ các hiệu suất quyết định: $0{,}20/(0{,}20 + 0{,}40)$ là một phần ba chứ không phải một nửa. *(b)* Từ 85,1 đến 11,8, tức 73 phần trong một trăm. *(c)* Cách đơn giản là $\varepsilon_c = 0$ ở màu thứ nhất và $\varepsilon_t = 0$ ở màu cuối: mỗi dạng phải mù với thứ ánh sáng đã tạo ra nó. Hiệu suất bằng 0 trong cùng tích ấy cũng được. *(d)* Tổng nhỏ hơn $3525/850 = 4{,}1$ lần, vậy khoảng 41 s.

*Điều mà bài này không cho thấy.* Bảng này làm như thể dung dịch loãng đến mức không phân tử nào đứng trong bóng của phân tử khác. Và nó không có lối trở về trong tối. @exr:ret-lamp-strength có một lối như thế.
:::
