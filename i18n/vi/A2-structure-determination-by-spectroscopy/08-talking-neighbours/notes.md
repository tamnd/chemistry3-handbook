---
title: Ghi chú
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/notes.md
source_hash: 47db3dba
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Những cái lược đến như một điều bất ngờ. Tháng 9 năm 1951, Gutowsky, McCall và Slichter công bố phổ của ba chất có fluorine và phosphorus: $\ce{HPF6}$, $\ce{CH3OPF2}$ và $\ce{POCl2F}$. Các phổ ấy có nhiều vạch, và ba người giải thích chúng bằng tác dụng của hạt nhân này lên hạt nhân kia. Một tháng sau, Hahn và Maxwell công bố một thí nghiệm khác. Họ gửi hai xung ngắn vào một chất lỏng rồi nghe tiếng vọng. Tiếng vọng của một chất có hai proton lên xuống với một tần số *không* đổi theo từ trường của nam châm [@wikipediajcoupling2026]. Đó là bước $J$, lần đầu tiên được thấy từ phía này.
:::

::: note {for=history}
Hai nam châm nhỏ lộn nhào trong một chất lỏng đáng lẽ không cảm thấy nhau, vì tác dụng trực tiếp có trung bình bằng 0. Vậy vì sao vẫn có các vạch? Tháng 11 năm 1951, Ramsey và Purcell đề xuất con đường đi qua các electron, mà bạn đã gặp ở @sec:cpl-through-bonds [@wikipediajcoupling2026]. Từ báo cáo đầu tiên đến một lời giải thích còn đứng vững đến nay chỉ mất hai tháng. Chúng tôi đọc câu chuyện này trong một bách khoa toàn thư, không phải trong các bài báo năm 1951.
:::

::: note {for=history}
Bài báo của Karplus năm 1959 là một phép tính [@karplus1959]. Các số $A$, $B$ và $C$ mà chúng ta dùng thì đến từ những nhà hoá học đã chỉnh một đường cong dạng này cho khớp với các bước đo được. Vì vậy có nhiều bộ số, và tất cả đều mang một cái tên.
:::

## Các con số của chúng tôi

- **Các bản ghi.** Chương này có chín bản ghi của BMRB: 15, 385, 415, 587, 591, 681, 1138, 1154 và 1181 [@bmrb2026]. Bộ số liệu `bmrb-combs` có tên của mọi người gửi số liệu, các ngày, các danh sách vạch, và các đoạn của những đường cong đo được mà chúng tôi đã vẽ. Ngân hàng số liệu này cho dùng số liệu miễn phí, và nhóm các ngân hàng số liệu mà nó thuộc về dùng CC0. Không trang nào của nó ghi giấy phép của từng bản ghi. Chúng tôi nói thẳng điều đó.
- **Các danh sách** được một chương trình lấy ra từ các bản ghi, và một chương trình khác đọc lại lần thứ hai. Chưa có người nào so chúng với các trang của ngân hàng số liệu.
- **Các đường cong.** Chúng tôi cắt lấy từng đoạn và đặt điểm cao nhất bằng 1. Không có gì được làm mượt. Chỗ nào bài viết nêu chiều cao của một vạch thì đó là chiều cao của đường cong, không phải diện tích.
- **Từ số liệu thô.** Có ba điều không nằm trong danh sách nào, và chúng tôi đọc chúng từ các đường cong: bảy vạch của carvacrol, hai vạch ngoài cùng của 3-methylbutanal, và các bước của glucose.
- **Anh em sinh đôi cis.** Chúng tôi không có đường cong đo được nào của dạng cis của acid 4-coumaric. Hai độ chuyển dịch và bước lấy từ bài báo về amide của nó. Bài báo ấy trích chúng từ một bài báo cũ hơn mà chúng tôi không mở [@acostaortiz2024].
- **Đồng xu công bằng.** Phần dư của một trạng thái, 50 002 so với 49 998, là $h\nu/(2kT)$ ở 500 MHz và 298 K. Nó bằng $4{,}0 \times 10^{-5}$.
- *Các cái lược tính ra* theo quy tắc đơn giản, hoặc theo @eq:cpl-two-spins, hoặc với ba và bốn hạt nhân thì theo bảng đầy đủ của mọi trạng thái. Mỗi hình như vậy đều nói rõ điều đó.

## Một câu hỏi còn để ngỏ

Bước của một liên kết quay được là một trung bình. Một con số, 7,5 Hz, đứng thay cho mọi góc mà liên kết ấy đi qua trong một giây. Từ trung bình ấy, bạn nói được bao nhiêu về các góc? Trong @exr:cpl-shares-of-forms, bạn đã làm việc đó cho hai dạng, và bạn phải *giả định* hai bước. Có năm liên kết nối tiếp nhau thì có nhiều dạng, và mỗi liên kết chỉ có một con số. Tìm một danh sách các phần khớp với các con số thì dễ. Nói rằng không danh sách nào khác khớp thì khó. Chúng tôi không tra xem người ta đã đi được đến đâu với câu hỏi này. Vậy hãy mang nó theo vào Tập O1 và vào các chương về protein.

## Chương này dẫn đến đâu

Chương 9 giải thích vì sao trong phần lớn các ống, nhóm OH không cho thấy cái lược nào, và chuyện gì xảy ra khi hai ngôi nhà đổi láng giềng suốt. Chương 10 vẽ các bạn cặp lên một tấm bản đồ: mỗi cặp láng giềng trò chuyện trở thành một đốm, và bạn không cần com-pa nữa. Chương 11 dùng các cái lược của vòng cho những nghi phạm của nó. Các spin và các mức của chúng trở lại trong Tập P15, còn fluorine và phosphorus trở lại làm nhân chứng trong Tập I6.

## Cùng trao đổi

1. Một cái lược không phải là hình ảnh của một phân tử. Trong hoá học còn những hình ảnh nào khác là tổng của rất nhiều thứ mà trông như một?
2. Một chương trình đã làm ra danh sách ba vạch cho carvacrol. Nếu có người viết "vạch ba" trong một báo cáo thì đó là lỗi của ai: của chương trình, của người đọc, hay không của ai?
3. "Lớn hay nhỏ thì chắc, còn 148 độ thì không." Trong đời bạn còn chỗ nào mà bạn tin một thứ tự hơn là một con số?

Và một điều để cho người khác xem. Hãy giấu hai tay dưới bàn và tung hai đồng xu. Bạn của bạn chỉ được hỏi một câu: "Có mấy mặt ngửa?" Sau 20 lượt, bạn ấy phải nói bạn có bao nhiêu đồng xu. Bạn ấy có thể chắc chắn đến đâu, và phải thấy gì để chắc chắn hơn? Khung an toàn của @lab:cpl-coins cũng có hiệu lực ở đây.
