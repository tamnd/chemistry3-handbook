---
title: Hai bức tranh của H₂
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/index.md
source_hash: a59f84b8
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:pic-opening {fig=q1-11-opening-two-books width=1}
Một phân tử trong hai cuốn sách. Bên trái, mỗi electron ở lại với nguyên tử của mình, và một vạch giữa hai chữ cái thay cho liên kết. Bên phải, cả hai electron sống trong một đám mây thuộc về cả phân tử. Bên dưới là đường cong duy nhất mà cả hai cuốn sách đều phải giải thích. Các trang sách này được vẽ riêng cho chương.
:::

Hai nguyên tử hydrogen (hiđro) gặp nhau, 4,75 eV được toả ra, và ta có một phân tử dài 74 pm. Hai electron đã làm gì?

Mùa hè năm 1927, Walter Heitler và Fritz London ngồi ở Zurich và đưa ra một câu trả lời [@shaik2021]. Mỗi electron thuộc về một nguyên tử. Khi hai nguyên tử gặp nhau, không ai còn nói được electron nào thuộc về nguyên tử nào, và chính điều ấy làm nên liên kết. Từ năm 1928, Friedrich Hund và Robert Mulliken đưa ra một câu trả lời khác. Electron trong phân tử không thuộc về nguyên tử nào cả. Nó có một đám mây đi quanh mọi hạt nhân, và electron thứ hai vào cùng đám mây ấy.

Cả hai câu trả lời đều thành sách, và cả hai loại sách đến nay vẫn được in. Loại thứ nhất vẽ những vạch nối các nguyên tử, như bạn đã vẽ trong tuần đầu tiên học hoá. Loại thứ hai vẽ những đám mây và những mức, như trong Chương 10. Cho đến những năm 1950, phần lớn các nhà hoá học theo loại thứ nhất. Sau đó phần lớn theo loại thứ hai.

*Hai cuốn sách có nói về cùng một phân tử không?* Và nếu có thì cuốn nào đúng? Trong chương này, bạn viết ra cả hai câu trả lời thành hai hàm. Bạn tính một đường cong từ mỗi hàm, rồi kéo hai nguyên tử ra xa cho đến khi một trong hai hàm thất bại. Sau đó bạn sửa mỗi hàm một chút, và có thể đi tìm người thắng cuộc một lần nữa.

::: figure fig:pic-three-views {fig=q1-11-three-views-h2 width=1}
Một phân tử qua ba góc nhìn. Bạn có thể thấy gì: hydrogen cháy với ngọn lửa nhạt màu trong một đèn đốt kín sau tấm kính. Ở đó có gì: hai proton và một đám mây có hai electron. Ta viết nó thế nào: một hàm của hai electron, với hai số hạng.
:::

@fig:pic-three-views có một công thức ở phần thứ ba cần được giải thích. Đó là một hàm của *hai* electron cùng một lúc. Trong Chương 10, một đám mây là đủ. Với hai electron, một đám mây nói quá ít, vì nó không cho biết chúng đang ở cùng một nguyên tử hay ở hai nguyên tử khác nhau. Hai cuốn sách khác nhau ở đúng điểm này.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết hàm của mỗi bức tranh cho hai electron, rồi nhân nó ra;
- nói được mỗi bức tranh đặt cả hai electron ở một nguyên tử thường xuyên đến đâu, ở bất kì khoảng cách nào;
- tìm ra phần diện tích làm cho năng lượng của hai nguyên tử giảm, và nói được "trao đổi" nghĩa là gì và không nghĩa là gì;
- nói được bức tranh nào thất bại khi hai nguyên tử rời xa nhau, sai số của nó lớn bao nhiêu, và vì sao người ta vẫn dùng nó;
- chỉ ra bằng một bảng nhỏ rằng chỉ một lần trộn là hai bức tranh trở thành cùng một hàm;
- đánh giá năm hàm theo một đường cong mà người ta biết rõ hơn bất kì hàm nào trong số đó.

## Bạn đã sẵn sàng chưa?

1. Hai electron có spin ngược nhau và làm thành một singlet. Khi bạn đổi *chỗ* của chúng trong hàm, hàm có đổi dấu không?
2. Hàm $\psi_+$ của Chương 10 là gì, và mẫu số của nó là gì?
3. Hai hàm đã chuẩn hoá, không xen phủ nhau, có năng lượng −1,0 và −0,2, và $H_{12} = 0{,}3$. Năng lượng thấp nhất của một hàm trộn là bao nhiêu?
4. Hai electron ở trong một orbital. Chúng có thể là một triplet không?

Đáp án như sau. Câu 1: không, vì phần spin của singlet đã mang dấu trừ, còn phần vị trí giữ dấu cộng (Chương 6). Câu 2: đó là tổng của hai hàm nguyên tử, chia cho $\sqrt{2 + 2S}$ (Chương 10). Câu 3: trung bình là −0,6 và một nửa khoảng chênh là 0,4, nên năng lượng là $-0{,}6 - \sqrt{0{,}4^2 + 0{,}3^2} = -1{,}1$ (Chương 7). Câu 4: không thể, vì dấu trừ sẽ làm cho hàm bằng không ở mọi nơi (Chương 6). Nếu bạn thấy câu 3 khó, hãy xem lại nó trước khi đọc @sec:pic-one-mixing.

## Dự đoán

Hãy lấy hai hàm và kéo hai nguyên tử ra thật xa, đến 1 nm và hơn nữa. Năng lượng thật kết thúc ở hai nguyên tử hydrogen tự do. Một trong hai bức tranh kết thúc ở một chỗ sai. Đó là bức tranh có mỗi nguyên tử một electron, hay bức tranh có một đám mây cho cả hai? Và nó kết thúc quá cao hay quá thấp? Hãy viết ra hai từ. Đáp án ở @sec:pic-far-away.
