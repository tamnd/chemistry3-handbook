---
title: Ghi chú
source: content/B2-metabolism-and-bioenergetics/10-the-respiratory-chain/notes.md
source_hash: 0762d9e0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử {#sec:rsp-history}

::: note {for=history}
Năm 1884, Charles MacMunn mô tả những vạch tối trong ánh sáng đã đi qua các mô của động vật. Ít người để ý. Năm 1925, David Keilin tìm thấy chúng một lần nữa và gọi các chất màu ấy là cytochrome. Cùng thời gian đó, Otto Warburg tìm cái enzyme trao electron cho oxygen, và ông nhận một giải Nobel vì việc này năm 1931. Trong những năm 1930, người ta bắt đầu nói đến một *chuỗi hô hấp*.

Nó đứng *ở đâu* thì chưa ai biết. Năm 1946, Albert Claude có cách lấy ti thể ra khỏi tế bào và giữ chúng tách riêng khỏi phần còn lại. Từ năm 1948 đến năm 1951, Eugene Kennedy, Albert Lehninger và những người khác cho thấy chu trình citric acid và chuỗi hô hấp làm việc ở trong đó [@pagliarini2013].

Điều chúng tôi chưa làm: chúng tôi chưa mở các bài báo của MacMunn, Keilin, Warburg, Claude và Chance. Cảnh cái ống nấm men do một người đã biên tập một cuốn sách về chuyện ấy kể lại, bằng chính lời của Keilin mà ông dẫn ra [@goldhor1966].
:::

## Các con số từ đâu ra {#sec:rsp-numbers}

- Bốn cái thế là của @sec:nad-numbers. Nếu lấy +0,10 V cho Q, như trong các bảng khác, thì Phức hệ I được 81 kJ/mol và Phức hệ III được 29 kJ/mol. Khi ấy Phức hệ III không trả nổi cho hai điện tích. Giá trị ở trong màng, +0,07 V, hợp với chỗ này hơn.
- Các phép đếm 4, 4 và 2 là số đo, và đó là những số mà một bài viết tổng quát đưa ra [@wikipediaoxphos2026]. Sách cũ có những con số khác.
- Con số 17,4 kJ cho một mol điện tích là giá trị ở một trạng thái của ti thể. Chương 11 ghép nó lại từ một điện áp và một độ chênh pH.
- Các khoảng cách trong @fig:rsp-long-arm, trong haem và trong cái túi được tính ra từ ba cấu trúc mở bằng một chương trình của chúng tôi, theo đoạn ngắn nhất giữa các nguyên tử. Ba bài báo đi cùng các cấu trúc ấy thì chưa mở.
- Các vạch trong @fig:rsp-bands có *vị trí* lấy từ nguồn. Bề rộng và độ tối của chúng là do chúng tôi vẽ.
- Phần oxygen trở thành superoxide có nhiều giá trị khác nhau, và tất cả đều dành cho ti thể ở ngoài cơ thể (@sec:rsp-runaway-number).

## Cái mô hình nhỏ {#sec:rsp-notes-model}

Cái bảng của @lab:rsp-who-stands-where và các đường cong của @fig:rsp-oxygen-pulse ra từ cùng một chương trình. Nó nằm trong bộ dữ liệu `invented-pulse`.

Một chất mang có phần đã đầy $r$. Một electron nhảy sang chất mang kế tiếp với tốc độ $r(1 - r')$, vì bên cho phải đầy, còn bên kế tiếp, có phần đã đầy $r'$, phải rỗng. Chất mang đầu tiên được làm đầy với tốc độ $1 - r$. Chất cuối cùng bị oxygen làm rỗng với tốc độ $2r$, chừng nào còn oxygen. Một cặp trong bảng trao electron qua lại nhanh gấp 20 lần. Các sai số khoảng một phần trăm lấy từ một danh sách số ngẫu nhiên.

Những gì nó bỏ qua: ở các bước nhảy khác, electron không bao giờ đi ngược lại, mỗi chất mang có số bản như nhau, và không cái bơm nào đẩy ngược lại các bước nhảy. Nó đủ tốt để luyện tập, và nó không phải là bức hình của một tế bào.

## Chương này dẫn đến đâu {#sec:rsp-goes}

Mười H⁺ đứng ở bên kia bức tường, và chưa có gì làm ra ATP. Chương 11 cho chúng trở vào. Chương 12 có một bức tường thứ hai thuộc loại này, trong một chiếc lá, nơi ánh sáng nâng các electron lên. Electron của kim loại nằm ở I4. Cách tìm ra hình dạng của những cỗ máy lớn như thế nằm ở B5, và cách một electron đi qua một protein nằm ở T8.

## Các cuốn khác {#sec:rsp-books}

B1 có các bức tường và haem. P7 có các pin dùng để đo một thế, và có điện cực của @sec:rsp-electrode.

## Cùng bàn {#sec:rsp-talk}

1. Suýt nữa thì Keilin đã cất cái ống đi. Nếu các vạch không trở lại, bạn sẽ viết gì vào sổ tay của mình?
2. Một con số đi từ bài báo này sang bài báo kia suốt ba mươi năm, dù các tác giả đầu tiên chưa bao giờ có ý như vậy. Ai đáng lẽ phải chặn nó lại?
3. Ba mươi năm nay, người ta tranh cãi về cách Phức hệ IV bơm. Một thí nghiệm phải cho thấy điều gì thì cả hai bên mới đồng ý?
