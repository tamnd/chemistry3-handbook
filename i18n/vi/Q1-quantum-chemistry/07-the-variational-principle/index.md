---
title: Nguyên lí biến phân
source: content/Q1-quantum-chemistry/07-the-variational-principle/index.md
source_hash: 97aa477d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người bạn ngồi xuống, cầm bút chì và vẽ một đường cong từ bức tường này sang bức tường kia của một cái hộp. Bạn ấy chưa học gì về những chuyện này cả. Bạn ấy vẽ một ngọn đồi, chỉ vì thích vẽ một ngọn đồi. Bạn cầm lấy đường cong ấy, và chỉ với hai diện tích, bạn tính được năng lượng trung bình mà một electron sẽ có nếu hàm sóng của nó trông như thế. Bạn được 0,40 eV.

Sàn của cái hộp này không phẳng, và quanh bàn không ai giải được phương trình của nó. Vậy là bạn không biết mức năng lượng thấp nhất đúng là bao nhiêu. Người bạn kia cũng không biết. Thế mà từ giây phút này, bạn đã biết *chắc chắn* một điều về nó. Điều gì?

Có phải là không biết gì hết, vì một đường cong vẽ bừa thì cho một con số bừa? Hay năng lượng đúng nằm đâu đó gần 0,40 eV, ở phía này hoặc phía kia? Hay mức thấp nhất đúng là 0,40 eV hoặc thấp hơn, và không bao giờ cao hơn? Hãy chọn ngay một câu trả lời.

::: figure fig:gue-opening {fig=q1-07-opening-five-hands width=1}
Năm đường cong của năm người vẽ, cho cùng một cái hộp có sàn phẳng, và năng lượng ứng với từng đường. Đơn vị là mức thấp nhất của cái hộp. Các hình vẽ chẳng có gì chung, nhưng cả năm năng lượng đều đứng ở cùng một phía của vạch.
:::

@fig:gue-opening là một phép thử với cái hộp mà ta *giải được*. Hãy nhìn các con số trước khi chọn. Có một đường là cái lều, một đường là cái bàn, một đường nghiêng sang một bên như cái vây cá. Không đường nào đúng. Đường tốt nhất lệch hơn một phần trăm một chút, đường tệ nhất lệch 42 phần trăm. Không ai xuống được dưới vạch.

Chương này cho thấy rằng sẽ không bao giờ có ai xuống được. Điều đó đáng giá hơn bạn tưởng. Nguyên tử có một electron có một công thức làm đáp án (Chương 5). Nguyên tử có hai electron thì không, và phân tử cũng không. Nhưng nếu mọi phỏng đoán đều cho năng lượng quá cao thì bạn không cần công thức. Bạn đoán, bạn tính, bạn chỉnh phỏng đoán đi một chút, và mỗi bước đi xuống là một bước đến gần sự thật. Gần như mọi con số mà một chương trình cho bạn về một phân tử đều được tìm ra theo cách lớn lên từ đúng một câu này, và trong chương này bạn làm việc ấy bằng tay. Bạn sẽ đưa năng lượng của hydrogen (hiđro) đi xuống bằng những hình chuông, và năng lượng của một cái hộp có bậc trên sàn bằng hai hàm sin. Cuối chương, bạn giải một bài toán ma trận mà các hàm trong đó xen phủ nhau.

::: figure fig:gue-three-views {fig=q1-07-three-views-guess width=1}
Một phỏng đoán qua ba cách nhìn. Một bàn tay vẽ một đường cong. Với electron, đường cong ấy là một đám mây. Trên trang giấy, nó thành một thanh đứng trên một vạch và không bao giờ thò xuống dưới vạch.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính năng lượng của bất cứ đường cong nào trong hộp, từ độ dốc và độ cao của nó;
- nói được vì sao không phỏng đoán nào cho năng lượng thấp hơn mức thấp nhất, và một năng lượng thấp *không* cho bạn biết điều gì;
- nói được vì sao một đường cong sai vẫn có thể cho một năng lượng gần đúng;
- tìm phỏng đoán tốt nhất của một họ hàm có một con số để vặn;
- tìm hàm trộn tốt nhất của hai hàm bằng một ma trận 2×2, kể cả khi hai hàm xen phủ nhau;
- đọc một ma trận cỡ bất kì như một bảng các diện tích, và nói được thêm một hàm nữa thì làm được gì.

## Bạn đã sẵn sàng chưa?

1. Một trạng thái là tổng của trạng thái 1 và trạng thái 2 của một cái hộp, với phần góp $c_1 = 0{,}8$ và $c_2 = 0{,}6$. Một phép đo năng lượng cho $E_2$ với xác suất bao nhiêu?
2. Một đường cong là $y = 3x + 12/x$. Với $x > 0$, điểm thấp nhất của nó ở đâu?
3. Các hàng của một bảng là (2; −1) và (−1; 2). Hai giá trị riêng của nó là bao nhiêu?
4. Diện tích dưới $\mathrm{e}^{-x^2/2}$, từ rất xa bên trái đến rất xa bên phải, là bao nhiêu?
5. Electron của nguyên tử hydrogen nằm sâu bao nhiêu, tính bằng hartree và bằng eV?

Đáp án như sau. Câu 1: trong 0,6² = 36 phần trăm số lần đo (Chương 3). Câu 2: độ dốc $3 - 12/x^2$ bằng 0 tại $x = 2$ (@sec:slo-flat). Câu 3: 1 và 3 (@sec:eig-way). Câu 4: $\sqrt{2\pi} = 2{,}507$ (@eq:are-gauss). Câu 5: ở −0,5 hartree, tức là −13,6 eV (Chương 5). Nếu câu 3 làm khó bạn, hãy trở lại Chương 9 của F1 trước khi đọc Mục 7.3.

Hai đơn vị lấy từ Chương 5. Một hartree là 27,2114 eV, và một bohr là 52,918 pm. Ta viết $E_\mathrm{h}$ và $a_0$ cho chúng.

## Dự đoán

Bạn vẽ một đường cong cho cái hộp. Nó đúng, chỉ trừ một phần nhỏ: có một hàm khác trộn vào, lớn bằng một phần mười. Vậy đường cong của bạn sai 10 phần trăm. Năng lượng sai bao nhiêu?

- khoảng 10 phần trăm;
- khoảng 1 phần trăm;
- chưa nói được, khi chưa biết hàm nào đã trộn vào.

Hãy viết ra câu trả lời của bạn kèm một lí do. @sec:gue-square có một hình với ba đường cong như thế, và phần lớn người xem ngạc nhiên đến hai lần. Sau đó hãy lấy một tờ giấy kẻ ô và vẽ một đường cong của riêng bạn, bắt đầu ở 0 và kết thúc ở 0. Giữ tờ giấy lại. Trong bài thực hành trên giấy ở cuối chương, bạn sẽ tính năng lượng của nó.
