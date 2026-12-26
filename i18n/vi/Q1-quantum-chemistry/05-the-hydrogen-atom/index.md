---
title: Nguyên tử hydrogen
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/index.md
source_hash: fe1322a2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người thợ làm đèn cho một ít hydrogen vào một ống thuỷ tinh mảnh. Một điện áp cao chạy qua chất khí, và nó phát ánh sáng màu hồng. Nhìn qua một cách tử, ánh sáng hồng ấy tách ra thành vài vạch. Mắt thấy bốn vạch: một vạch đỏ, một vạch xanh lam lục, và hai vạch tím (@fig:hat-opening-four-colours).

::: figure fig:hat-opening-four-colours {fig=q1-05-opening-four-colours width=1}
Ánh sáng của một ngọn đèn hydrogen, trải ra theo bước sóng. Vạch đỏ ở 656 nm, các vạch tiếp theo ở 486, 434 và 410 nm. Hai vạch yếu ở bên trái là tử ngoại, và máy ảnh thấy chúng rõ hơn mắt. Ảnh chụp: xem danh sách các hình.
:::

Năm 1885, Johann Balmer tìm ra một công thức cho bốn con số ấy [@balmer1885]. Bạn đã gặp nó trong P1 (@eq:lin-rydberg). Công thức cho ra các con số nhưng không nói *vì sao*. Nó là một món quà không đề tên người gửi.

Vậy đây là một bảng có một hàng trống. Các số ở hàng trên là số đo được. Chúng lấy từ bảng số liệu của một phòng thí nghiệm quốc gia [@kramida2024].

| Vạch | đỏ | xanh lam lục | tím | tím |
| --- | ---: | ---: | ---: | ---: |
| Đo trong chân không, nm | 656,46 | 486,27 | 434,17 | 410,29 |
| Tính ra, nm | | | | |

Bạn có điền được hàng trống mà không cần ngọn đèn nào không? Bạn được dùng điện tích của electron, khối lượng của nó, khối lượng của proton và con số $\hbar$. Bạn được dùng phương trình sóng của Chương 2. Bạn không được nhìn vào ánh sáng.

Đến cuối chương này thì bạn làm được. Hàng số mà bạn viết ra sẽ khớp với hàng số đo được đến 1 phần trong 100 000. Trên đường đi, bạn có thêm hình dạng của các orbital, lí do của các số $n$, $\ell$ và $m_\ell$, và kích thước của nguyên tử, tất cả từ một phương trình. Sẽ không còn nguyên tử nào dễ tính với chúng ta như thế nữa. Vì vậy, chương nào sau này cũng quay về với chương này.

## Mục tiêu

Học xong chương này, bạn có thể:

- tách chuyển động quanh một hạt nhân thành một hướng và một khoảng cách, và nói khi nào thì được phép làm thế;
- vẽ các hàm s, p và d kèm dấu của chúng, và nói $\ell$ và $m_\ell$ đếm cái gì;
- thử một hàm trong phương trình sóng, và lấy ra năng lượng của 1s và 2s từ phép thử đó;
- đếm các nút của một trạng thái và các trạng thái của một mức;
- nói vì sao chỗ dày đặc nhất là hạt nhân, còn khoảng cách hay gặp nhất là 53 pm;
- tính một vạch của hydrogen chính xác đến 1 phần trong 10 000, và phân biệt hydrogen nặng với hydrogen nhẹ.

## Bạn đã sẵn sàng chưa?

1. Một sóng chạy quanh một vòng tròn và khép lại sau hai sóng trọn vẹn. Dạng cosin của nó có mấy nút trên vòng tròn?
2. Hàm $\mathrm{e}^{-3x}$ có đạo hàm cấp hai. Đó là hàm nào?
3. Bạn bóc một củ hành. Lớp vỏ ngoài có bán kính gấp đôi một lớp vỏ bên trong và dày bằng lớp ấy. Lượng hành ở lớp ngoài gấp mấy lần ở lớp trong?

Đây là câu trả lời. Ở câu 1 có bốn nút, vì mỗi sóng trọn vẹn đi qua số không hai lần (Chương 2). Ở câu 2, đó là $9\,\mathrm{e}^{-3x}$, gấp chín lần chính hàm ấy. Ở câu 3, gấp bốn lần, vì diện tích mặt cầu tăng theo bình phương của bán kính (@sec:orb-dots-in-a-shell trong P1).

## Dự đoán

Hãy vẽ một quả cầu bán kính 53 pm quanh proton của một nguyên tử hydrogen. Đó là bán kính mà Bohr đã cho quỹ đạo của ông. Electron ở đâu thường xuyên hơn, bên trong hay bên ngoài quả cầu này? Hãy viết ra điều bạn đoán, kèm một con số phần trăm. @ex:hat-inside-one-bohr có câu trả lời.
