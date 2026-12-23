---
title: Ma trận và giá trị riêng
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/index.md
source_hash: 42a69f3c
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:eig-two-tones {fig=f1-09-two-tones width=1}
Carbon dioxide có hai liên kết dài như nhau. Vậy mà với sự kéo dãn các liên kết ấy, các bảng cho hai con số.
:::

Khi ánh sáng hồng ngoại đi qua một cái ống có hơi thở của bạn, một vài phần của ánh sáng đi ra yếu hơn hẳn. Một trong những phần ấy là phần có khoảng 2349 sóng trên mỗi xentimét. Carbon dioxide đã lấy nó đi. Số sóng nằm trong một xentimét được gọi là [số sóng]{.idx}. Nó tăng cùng nhịp với tần số của ánh sáng, nên các nhà hoá học dùng nó như một tần số. Ánh sáng có số sóng này dao động nhanh đúng bằng các nguyên tử của $\ce{CO2}$ khi một liên kết dài ra rồi ngắn lại, và vì vậy nó lay được chúng.

Một liên kết dài ra rồi ngắn lại thì giống một lò xo giữa hai quả cầu. Nó dao động nhanh hay chậm chỉ phụ thuộc vào hai thứ: độ cứng của lò xo và khối lượng của hai quả cầu. Một lò xo cho trước với hai quả cầu cho trước chỉ có *một* tần số. Bây giờ hãy nhìn @fig:eig-two-tones. Hai liên kết của carbon dioxide bằng nhau: cả hai dài 1,16 Å [@nistgeometry2022], và cả hai đều nối một carbon với một oxygen. Thế mà một bảng dao động lại ghi *hai* số sóng cho sự kéo dãn của các liên kết này, 1333 và 2349 cm⁻¹ [@nistco2vib2026]. Con số thứ hai từ đâu ra? Hãy chọn một câu trả lời:

1. Thật ra hai liên kết không bằng nhau. Một liên kết cứng hơn liên kết kia, và mỗi liên kết có con số của mình.
2. Con số thứ hai là một hoạ âm. Một dây đàn guitar cũng có thể rung nhanh gấp đôi.
3. Hai liên kết bằng nhau, và không con số nào trong hai con số ấy là của một liên kết.

Trước khi chọn, hãy nhân đôi 1333. Rồi hãy tự hỏi: trong hai liên kết bằng nhau, liên kết nào sẽ là liên kết cứng?

Mục 9.3 trả lời, bằng hai con lắc treo trên một sợi dây và một dòng đại số. Trên đường đến đó, ta đi qua một bảng số. Bạn đã dùng những bảng như thế rồi. Ở Chương 3, một bảng đếm các nguyên tử của một phản ứng, và ở Chương 8, một bảng quay một phân tử. Trong chương này, ta hỏi cái bảng một câu mới. Nó nhận một mũi tên và làm ra một mũi tên khác. *Có mũi tên nào giữ nguyên hướng của mình không?*

Nghe như một trò chơi cho buổi chiều mưa. Nhưng hai chuyển động của carbon dioxide chính là những mũi tên như thế. Một hỗn hợp đã thôi thay đổi cũng vậy. Hai chu kì bán huỷ trong một chuỗi phản ứng cũng đi ra từ câu hỏi này, và cả hai mức năng lượng hình thành khi hai nguyên tử gặp nhau nữa. Một phép tính nhỏ trả lời cho tất cả, và đến cuối chương bạn sẽ làm nó trên mặt sau của một cái phong bì.

## Mục tiêu

Sau chương này bạn có thể:

- dùng một ma trận như một cái máy cho các mũi tên, và đọc từ các cột của nó xem nó làm gì;
- nhân hai ma trận, và nói vì sao thứ tự lại quan trọng;
- tìm các hướng mà một ma trận giữ nguyên, và kiểm tra chúng bằng tay;
- tìm hai chuyển động của hai con lắc ghép với nhau, và tính xem hai dao động kéo dãn của $\ce{CO2}$ phải cách nhau bao xa;
- giải chuỗi A → B → C mà không cần tích phân;
- trộn hai orbital, và nói trong kết quả có bao nhiêu phần của mỗi nguyên tử;
- nói một ma trận đối xứng bảo đảm điều gì.

## Bạn đã sẵn sàng chưa?

1. Hàng (2; 0; 1) của một bảng gặp cột (3; 5; −4). Tích là bao nhiêu? Quy tắc có trong @sec:bal-machine.
2. Tích vô hướng của (1; 1) và (1; −1) là bao nhiêu, và nó nói gì về hai mũi tên? Hãy xem @sec:length-and-angle.
3. Với hai số nào thì $x^2 - 4x + 3 = 0$?
4. Một lượng tuân theo $\mathrm{d}N/\mathrm{d}t = -kN$ và bắt đầu ở $N_0$. Tại thời điểm $t$, $N$ là bao nhiêu?
5. Quay một tờ giấy đi 90° ngược chiều kim đồng hồ. Mũi tên (1; 0) đi đến đâu, và (0; 1) đi đến đâu?

Đáp án là 2; không, nên hai mũi tên vuông góc với nhau; 1 và 3; $N_0\,\mathrm{e}^{-kt}$; đến (0; 1) và đến (−1; 0).

## Dự đoán

Hãy hình dung một sợi dây chùng giữa hai cái ghế, trên đó treo hai con lắc bằng nhau, cách nhau một gang tay. Có người kéo một con lắc sang bên rồi thả ra. Con lắc kia đang treo yên. Sau nửa phút thì con lắc nào dao động: con thứ nhất, con thứ hai, hay cả hai? Hãy viết ra câu trả lời của bạn, và viết cả điều bạn nghĩ sẽ xảy ra sau nửa phút nữa. Bạn cũng có thể nhìn tận mắt: bài thực hành ở nhà cuối chương làm việc này bằng dây và hai túi đồng xu.
