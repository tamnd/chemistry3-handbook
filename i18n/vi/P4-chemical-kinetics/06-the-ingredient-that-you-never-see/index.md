---
title: Thành phần bạn không bao giờ thấy
source: content/P4-chemical-kinetics/06-the-ingredient-that-you-never-see/index.md
source_hash: e028b474
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tiệm bánh bán những ổ bánh tròn nhỏ, bày trên một cái kệ phía sau quầy. Bạn nhìn vào lúc tám giờ mười, và kệ trống. Buổi trưa có một ổ nằm đó. Lúc ba giờ, kệ lại trống. "Loại này bán chẳng được mấy," bạn nói với một người bạn, và người ấy làm việc ở tiệm nên bật cười. Sổ bán hàng của ngày hôm đó ghi rằng một nghìn ổ bánh loại này đã đi qua cái kệ, từ tám giờ sáng đến sáu giờ chiều.

::: figure fig:nev-opening {fig=p4-06-opening-empty-shelf width=1}
Cái kệ trong sáu bức ảnh của cùng một ngày, và dòng cuối của cuốn sổ. Cả hai đều đúng. Tiệm bánh và các con số của nó là tự đặt ra.
:::

Có người chụp cái kệ mười phút một lần, tất cả là 60 bức ảnh. Trong 22 bức, kệ trống. Trong 22 bức có một ổ, trong 11 bức có hai, trong 4 bức có ba, và trong một bức có bốn. Tính trung bình là một ổ. Một nghìn ổ đến, một nghìn ổ đi, và một ổ có mặt.

Cái kệ trống nói gì với bạn về người thợ làm bánh? Ông ấy có chậm không? Và nó nói gì về khách hàng? Hãy giữ câu trả lời của bạn, vì một phân tử có thể đứng vào chỗ của ổ bánh. Trong nhiều phản ứng có một chất được tạo ra suốt cả ngày và lại mất đi ngay. Không cái lọ nào có tên nó trên nhãn, còn cái cân và màu của bình thì không nói gì về nó. Vậy mà mỗi phân tử sản phẩm đều đã có một lúc là chất ấy.

@fig:nev-three-views cho thấy một phản ứng như thế với ba cách nhìn của cuốn sách này. Làm sao viết được một định luật cho một thứ bạn không bao giờ thấy? "Ít" là ít đến đâu? Và làm sao bạn biết được là nó có ở đó?

::: figure fig:nev-three-views {fig=p4-06-three-views-hidden width=1}
Một phản ứng từ A đến C đi qua một chất B nấp bên trong. Cái bình không cho thấy điều gì đặc biệt. Giữa các hạt, thỉnh thoảng có một B. Đường cong của B lúc nào cũng nằm gần 0. Hình phác với những con số tự đặt ra.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói có bao nhiêu chất nấp bên trong, từ việc nó đến nhanh thế nào và ở lại bao lâu;
- tìm phương trình tốc độ của một danh sách giai đoạn bằng trạng thái dừng, và dùng một con số để quyết định xem có được phép làm thế không;
- thấy rằng cân bằng nhanh đứng trước là một trường hợp riêng, và nói khi nào bạn được dùng công thức ngắn;
- tính xem giai đoạn nào kiểm soát một tốc độ, và giải thích vì sao hằng số nhỏ nhất là một người dẫn đường kém;
- nêu bốn cách đi tìm một chất không ai nhìn thấy, và nói mỗi cách cho thấy được điều gì.

## Bạn đã sẵn sàng chưa?

1. A biến thành B với hằng số $k_1$, và B biến thành C với $k_2$. Hãy viết ra [B] thay đổi nhanh thế nào.
2. Trong chuỗi ở câu 1, cho $k_2$ lớn gấp một trăm lần $k_1$. Bạn phải chờ phân tử C đầu tiên bao lâu, lâu hay chóng? Khi theo dõi C, bạn thấy hằng số nào?
3. Giai đoạn sơ cấp là gì, và bạn nói được gì về phương trình tốc độ của nó?

Đây là câu trả lời. Ở câu 1, đó là $k_1[\mathrm{A}] - k_2[\mathrm{B}]$: phần đến trừ đi phần đi (@def:req-consecutive ở F1, Chương 7). Ở câu 2, một B gần như vừa có mặt đã thành C, nên C đi theo giai đoạn đầu, và bạn thấy $k_1$ (@der:fas-slow-step ở P2, Chương 6). Ở câu 3, đó là một sự kiện duy nhất giữa các hạt ở vế trái của nó, và các bậc của nó là số của những hạt ấy (@def:fas-elementary-step ở P2). Nếu câu 1 khó với bạn, trước hết hãy đọc @sec:req-bookkeeping. Việc này mất mười lăm phút, và chương này dùng đến nó ở mọi trang.

## Dự đoán

A tạo ra B với $k_1 = 1$ mỗi giờ, và B tạo ra C với $k_2 = 10$ mỗi giờ. Lúc đầu chỉ có A. Ở lúc nhiều nhất thì có bao nhiêu B: 50, 10 hay 8 phần trăm của lượng A lúc đầu? Hãy viết ra một trong ba số và một lí do. @sec:small-and-busy có câu trả lời, và một trong những con số sai cũng có một lí do tốt.
