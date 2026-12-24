---
title: Tìm bạn cặp
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/08-find-the-partner.md
source_hash: 628f4b71
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần các con số bên dưới, một máy tính bỏ túi và một tờ giấy. Một chương trình đã lấy các danh sách ra từ các bản ghi, và một chương trình khác đã đọc lại chính những con số ấy lần thứ hai. Chưa có người nào so chúng với các trang của ngân hàng số liệu.

## Câu hỏi {#sec:cpl-data-question}

Bạn nhận bốn danh sách vạch, không có cái lược nào được đánh dấu. Bạn có tìm được những cái lược, bước của chúng, và ai trò chuyện với ai không?

::: lab lab:cpl-measure-j (Bốn danh sách và một cái com-pa) {kind=data data=bmrb-combs}

Mọi danh sách đều lấy từ BMRB [@bmrb2026], và tất cả được đo ở 500 MHz. Các con số tính bằng ppm. Các chữ cái là của chúng tôi, từ trái sang phải. Linalool ở đây chỉ có đầu vinyl, và carvacrol không có ba vạch đơn của nó. Một tín hiệu đã được rút gọn. Với Q, bản ghi có *năm* vạch trong hai nhóm hẹp: 1,2188 và 1,2165, rồi 1,2050; 1,2034 và 1,2027. Bảng có vạch cuối của mỗi nhóm. Lấy vạch đầu của mỗi nhóm thì bạn được cùng một bước. Đường cong đo được cũng cho thấy các đỉnh đôi, cách nhau khoảng 1 Hz. Chúng tôi không biết chúng từ đâu ra.

| Chất (bản ghi) | Tín hiệu | Các vạch, ppm |
| --- | --- | --- |
| 3-methylbutanal (1181) | A, 1H | 9,7630; 9,7585; 9,7539 |
| | B, 2H | 2,3134; 2,3089; 2,2997; 2,2951 |
| | C, 1H | 2,2466; 2,2333; 2,2202; 2,2068; 2,1931; 2,1794; 2,1660 |
| | D, 6H | 0,9943; 0,9810 |
| linalool, đầu vinyl (1138) | E, 1H | 5,9419; 5,9204; 5,9072; 5,8857 |
| | F, 1H | 5,2357; 5,2333; 5,2010; 5,1986 |
| | G, 1H | 5,0777; 5,0753; 5,0561; 5,0538 |
| acid 4-coumaric (591) | H, 2H | 7,523; 7,506 |
| | I, 1H | 7,513; 7,481 |
| | K, 2H | 6,798; 6,781 |
| | L, 1H | 6,306; 6,274 |
| carvacrol (1154) | M, 1H | 7,0425; 7,0272 |
| | N, 1H | 6,7316; 6,7163 |
| | P, 1H | 2,8301; 2,8163; 2,8025 |
| | Q, 6H | 1,2165; 1,2027 |

**Việc của bạn.**

1. **Sai số trước đã.** Danh sách của acid 4-coumaric có ba chữ số thập phân, các danh sách kia có bốn. Trong mỗi trường hợp, chữ số cuối ứng với bao nhiêu héc?
2. **Các bước.** Tính mọi bước bằng héc. Với cái lược có bốn vạch, trước hết hãy thử xem đó là vạch bốn hay một cái cây.
3. **Các tên.** Viết tên của mỗi cái lược: d, t, dd hoặc "tôi không chắc".
4. **Bạn cặp.** Với mỗi tín hiệu, hãy tìm bạn cặp hay các bạn cặp của nó. Viết bước nhìn từ cả hai phía.
5. **Thử số đếm.** Số hydrogen có khớp với số vạch theo cả hai chiều không?
6. **Hai cái bẫy.** Một tín hiệu của 3-methylbutanal và một tín hiệu của carvacrol có ít vạch trong danh sách hơn số đáng lẽ phải có. Đó là tín hiệu nào? Bạn nhận ra bằng cách nào?

:::

## So sánh {#sec:cpl-data-compare}

Hãy làm xong việc của bạn trước. Đây là các con số của chúng tôi.

- **Sai số.** 0,5 Hz với ba chữ số thập phân, và 0,05 Hz với bốn. Bản thân *các vạch* thì không được biết rõ đến thế. Chúng rộng khoảng 1 Hz.
- **3-Methylbutanal.** A là một vạch ba với 2,3 Hz. B là một dd với 6,9 và 2,3 Hz. D là một vạch đôi với 6,65 Hz. Các khoảng cách của C là 6,5 đến 6,9 Hz, gần với cả hai. Vậy A trò chuyện với B, B với A và C, C với B và D. Đó là một chuỗi láng giềng: A, B, C, D.
- **Linalool.** E là một dd với 17,35 và 10,75 Hz. F có 17,35 và 1,2 Hz, G có 10,8 và 1,2 Hz. Cả ba trò chuyện với nhau.
- **Acid 4-coumaric.** H và K là những vạch đôi với 8,5 Hz, I và L là những vạch đôi với 16,0 Hz. H và I nằm chồng lên nhau, và bước phân biệt chúng. Ai ghép 7,523 với 7,513 thì được 5 Hz và một bạn cặp không có thật.
- **Carvacrol.** M và N là những vạch đôi với 7,65 Hz. P và Q có chung bước 6,9 Hz.
- **Các cái bẫy.** C có sáu láng giềng trong hai nhóm $\ce{CH3}$ và hai trong $\ce{CH2}$, vậy chín vạch, mà danh sách có bảy. P có sáu láng giềng, vậy bảy vạch, mà danh sách có ba. Trong cả hai trường hợp, bạn cặp cho bạn biết điều đó.

**Số liệu nói gì.** Mười cặp bạn cặp, và trong mỗi cặp, bước có mặt ở cả hai phía. Không cái lược nào còn thiếu bạn cặp. Đó là phép thử tốt nhất mà một danh sách có thể cho bạn.

**Số liệu không nói gì.** 8,5 Hz trong phân tử này và 7,65 Hz trong phân tử khác đều là "sát bên trên một vòng". Bước không phải là dấu vân tay của một chất. Nó đếm chỗ và góc.

## Thêm một câu hỏi {#sec:cpl-data-change}

Hãy tính lại các bước như thể có người nói nhầm với bạn rằng máy là 400 MHz. Kết luận nào của bạn sẽ thay đổi? Kết luận nào thì không?
