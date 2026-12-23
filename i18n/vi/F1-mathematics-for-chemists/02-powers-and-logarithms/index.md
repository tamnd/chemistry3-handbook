---
title: Luỹ thừa và logarit
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/index.md
source_hash: 2d4989c9
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:lgs-moon-ruler {fig=f1-02-moon-ruler width=1}
Một cây thước cho các ion hydrogen trong nước, nhìn từ ba khoảng cách. Một milimét ứng với $10^{-14}$ mol/L. Ô nào cũng dài hơn ô phía trên nó rất nhiều, và lại bắt đầu từ cùng một số 0.
:::

Dung dịch nào trong nước cũng có ion hydrogen, $\ce{H+}$. Dung dịch hydrochloric acid (axit clohiđric) có 0,1 mol trong một lít thì chứa 0,1 mol/L ion ấy, và ta nói pH của nó là 1. Dung dịch kiềm có một mol natri hydroxide trong một lít cũng có một ít. pH của nó là 14, nghĩa là 0,00000000000001 mol/L.

Bây giờ hãy vẽ cho chúng một cây thước, mỗi dung dịch một vạch. Cho một milimét ứng với 0,00000000000001 mol/L. Khi đó vạch của dung dịch kiềm cách đầu thước một milimét. Còn vạch của acid nằm ở đâu? Hãy chọn một câu trước khi nhìn kĩ @fig:lgs-moon-ruler:

1. Vẫn trên trang này, cách đầu thước khoảng 13 cm.
2. Ở thành phố bên cạnh.
3. Xa hơn cả Mặt Trăng.

Hãy đi dọc theo cây thước. Ở pH 13 có số ion gấp mười lần dung dịch kiềm, nên vạch nằm ở 1 cm. Ở pH 12 vạch nằm ở 10 cm, và ở pH 11 là 1 m, ngay cạnh ghế bạn ngồi. Vạch của pH 8 cách một kilômét, vạch của pH 5 cách một nghìn kilômét. Đến pH 4 bạn đã đi được một phần tư vòng Trái Đất. Mặt Trăng cách ta khoảng 385 000 km [@nasamoon2026]. Giữa pH 3 và pH 2, cây thước vượt qua nó. Vạch của pH 1 nằm ở mười triệu kilômét, xa gấp 26 lần Mặt Trăng.

Vậy câu thứ ba đúng. Nhưng câu thứ nhất cũng đúng, nếu bạn lấy một cây thước khác. Hãy cho mỗi bước pH một xentimét. Từ 14 đến 1 có 13 bước, và 13 cm thì vừa trang này.

Hai cây thước khác nhau ở chỗ nào? Cây thứ nhất đếm ion. Cây thứ hai đếm xem bạn phải nhân với mười bao nhiêu lần. Con số đếm như thế gọi là *logarit*.

Hoá học cần cả hai. Một giọt nước chứa hơn một nghìn tỉ tỉ phân tử. Một mẩu DNA được sao chép cho đến khi có một tỉ bản. Hạt nhân radon này sống nhiều ngày, hạt nhân radon kia chưa đầy một phút. Những con số như vậy không nằm vừa trên một cây thước thường, nhưng tất cả đều nằm vừa trên cây thước loại thứ hai.

Có lẽ bạn chỉ biết logarit như một cái phím. Bạn bấm, một con số hiện ra, và chưa ai nói cho bạn biết nó trả lời câu hỏi nào. Hãy để cái phím ấy yên một lúc. Ở đây bạn chỉ cần biết nhân với mười và biết đếm.

## Mục tiêu

Sau chương này bạn có thể:

- đặt một số bất kì lên thang luỹ thừa của mười, và đọc một số trên thang như thế;
- nói bằng lời logarit trả lời câu hỏi nào, và dùng ba quy tắc của nó;
- nói được chênh lệch 0,30 có nghĩa gì ở pH và ở các logarit khác trong hoá học;
- đi từ chu kì bán huỷ đến hằng số $k$ trong $\mathrm{e}^{-kt}$ và ngược lại;
- chọn trục sao cho một đường cong thành đường thẳng, rồi lấy từ độ dốc của nó một chu kì bán huỷ hay một năng lượng.

## Bạn đã sẵn sàng chưa?

1. Khi nhân $10 \times 10 \times 10 \times 10$ ra, kết quả có bao nhiêu chữ số 0?
2. $2 \times 2 \times 2 \times 2 \times 2$ bằng bao nhiêu?
3. Một phần mười của 0,01 là bao nhiêu?
4. Dung dịch nào có nhiều ion hydrogen hơn, pH 3 hay pH 5? Tập S18 của bộ sách phổ thông nói về pH.
5. Một đường thẳng đi qua $(0;\, 6)$ và $(4;\, 0)$. Độ dốc của nó bằng bao nhiêu?

Đáp án là bốn; 32; 0,001; dung dịch pH 3; $-1{,}5$. Nếu câu thứ tư làm bạn ngạc nhiên, hãy nhìn lại cây thước: pH *thấp hơn* thì nằm *xa* số 0 hơn.

## Dự đoán

Người ta trộn hai dung dịch với thể tích bằng nhau. Một dung dịch có pH 3, dung dịch kia có pH 5. Cả hai chỉ gồm nước và một ít acid mạnh. Hỗn hợp có pH bao nhiêu? Hãy vẽ một đoạn thẳng dài 4 cm, ghi 3 ở đầu trái và 5 ở đầu phải, rồi đánh dấu chéo vào chỗ bạn nghĩ là của hỗn hợp. @sec:the-logarithm-of-a-quantity sẽ trở lại với dấu chéo của bạn.
