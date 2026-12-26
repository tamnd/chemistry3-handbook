---
title: Điện áp nằm ở đâu?
source: content/P7-electrochemistry/02-where-the-voltage-sits/index.md
source_hash: 54ad1457
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:sit-opening-pile {fig=p7-02-opening-pile width=1}
Bốn cặp kẽm và đồng với giấy ướt, và một đồng hồ có hai dây ở hai đầu. Các vạch ở bên cạnh cho thấy đồng hồ sẽ chỉ bao nhiêu nếu dây trên của nó lần lượt chạm vào từng miếng đồng. Hình vẽ với số chỉ tự nghĩ ra.
:::

Năm 1786, ở Bologna, một con ếch chết treo trên hàng rào sắt. Một cái móc kim loại xuyên qua xương sống của nó. Có người đẩy cái móc chạm vào sắt, và hai chân ếch giật lên. Trời không có giông, cũng chẳng có cái máy nào. Luigi Galvani tin chắc rằng con ếch có điện ở trong mình. Alessandro Volta, một nhà vật lí, đọc chuyện ấy và tự làm thử. Lúc đầu ông đồng ý. Rồi ông bắt đầu nghi ngờ hai kim loại.

Cuộc tranh cãi kéo dài nhiều năm và kết thúc thật lạ. Volta bỏ con ếch ra ngoài. Ông xếp kẽm, bạc và bìa ướt chồng lên nhau, hết lượt này đến lượt khác, và cái cột ấy làm người ta giật mà chẳng cần con vật nào. Vậy là ông đã đúng về hai kim loại. Hay là chưa? Ông tin chắc rằng điện sinh ra ở chỗ kim loại chạm vào kim loại. Miếng bìa ướt đối với ông chỉ là lối cho dòng điện đi. Các nhà hoá học cùng thời nhìn cũng cái cột ấy và chỉ vào miếng bìa ướt.

Chương này đem câu hỏi ấy hỏi lại cái cột. Trong @fig:sit-opening-pile có một đồng hồ nối vào hai đầu, và đồng hồ chỉ một con số. Tập P2 đã cho bạn biết cách tính con số ấy. Nhưng chưa ai cho bạn biết *nó nằm ở đâu trong cái cột*. Ở trong kẽm? Ở trong đồng? Trong lớp nước ở giữa? Hay ở một chỗ giáp ranh, mà là chỗ nào?

Bạn sẽ thấy câu trả lời có hai nửa. Một nửa dễ vẽ, và trông như một cái cầu thang. Nửa kia thì lạ: chiều cao của riêng một bậc thì không ai đo được, dù dùng đồng hồ nào. Không phải vì ta kém tay nghề. Lí do nằm ở chính cái đồng hồ. Khi đã hiểu vì sao, ba thứ trong phòng thí nghiệm sẽ hết bí ẩn. Thứ nhất là mốc 0 của bảng thế điện cực. Thứ hai là điện cực so sánh với sợi dây bạc của nó. Thứ ba là cây cầu giữa hai cái cốc, thứ lúc nào cũng góp thêm một chút của riêng mình.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ điện thế dọc theo một pin, và nói ở đâu nó phẳng, ở đâu nó nhảy;
- viết thế điện hoá của một ion và của một electron, rồi dùng nó để nói hạt nào đi qua một chỗ giáp ranh;
- nói trong một câu xem vôn kế so sánh cái gì với cái gì;
- giải thích thang hydrogen dựa trên thoả thuận nào, và chuyển một con số từ thước này sang thước kia;
- nói cái gì giữ cho điện áp của một điện cực so sánh đứng yên;
- ước lượng xem bao nhiêu milivôn của một số chỉ đến từ chỗ hai chất lỏng gặp nhau.

## Bạn đã sẵn sàng chưa?

1. Một pin được viết thành một dòng là Zn | Zn²⁺ || Cu²⁺ | Cu, với thế điện cực −0,76 V và 0,34 V. Sức điện động của pin là bao nhiêu, và electron đi chiều nào trong dây? Tập P2 có điều này ở @sec:ele-reading.
2. Một ion có số điện tích $z$ đi từ chỗ có điện thế $\varphi_1$ đến chỗ có $\varphi_2$. Với một mol thì công điện là bao nhiêu? Tập P3 cần đến nó ở @der:pot-electrochemical.
3. Trong một miếng kim loại không có dòng điện nào chạy. Điện trường bên trong nó lớn bao nhiêu?
4. Số tải của $\ce{H+}$ trong hydrochloric acid là 0,82. Điều đó nói gì về tốc độ của nó so với $\ce{Cl-}$? Xem @def:mob-transport-number.

Trả lời: (1) 1,10 V, từ kẽm sang đồng. (2) $zF(\varphi_2 - \varphi_1)$. (3) Bằng 0, vì nếu chưa bằng 0 thì các electron tự do còn chạy cho đến khi nó bằng 0. (4) $\ce{H+}$ chở 82 phần trăm dòng điện, nên nó nhanh gấp $0{,}82/0{,}18 = 4{,}6$ lần. Câu 3 trông vô hại. Thật ra cả cái cầu thang nằm trong đó.

## Dự đoán

Một lá kẽm đứng trong nước muối. Bạn chạm một dây của vôn kế vào kẽm. Dây kia treo lơ lửng trong không khí, không chạm vào gì. Vôn kế chỉ bao nhiêu?

- **A.** −0,76 V, vì đó là thế điện cực của kẽm.
- **B.** Đúng cái bậc giữa kẽm và nước của nó, dù nó là bao nhiêu.
- **C.** 0, hoặc vài milivôn nhảy lung tung và chẳng có nghĩa gì.

Hãy viết ra chữ cái bạn chọn và một lí do. @sec:sit-one-wire sẽ quay lại câu này.
