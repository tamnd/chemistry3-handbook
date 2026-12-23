---
title: Vectơ
source: content/F1-mathematics-for-chemists/08-vectors/index.md
source_hash: f65b6ca1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:vec-crystal-file {fig=f1-08-crystal-file width=1}
Một phần của một tệp tinh thể có thật, tệp của nước đá, và điều mà các dòng của nó nói. Từ một nguyên tử oxygen đến nguyên tử kế tiếp là bao xa?
:::

Tia X đi qua một tinh thể nước đá thì để lại phía sau nó một hình gồm nhiều chấm. Năm 1990, từ một hình như thế, ba nhà vật lí đã tính ra các nguyên tử nằm ở đâu [@goto1990]. Kết quả của họ là một tệp chữ ngắn. Ai cũng đọc được, và không cần chương trình nào.

@fig:vec-crystal-file có những dòng cần cho các nguyên tử oxygen. Tinh thể nước đá là một cái hộp nhỏ, lặp lại theo ba hướng. Tệp cho biết các cạnh của hộp, tính bằng ångström, với $\qty{1}{Å} = \qty{1e-10}{m}$. Trong tệp, dấu chấm đứng ở chỗ dấu phẩy thập phân. Sau đó, nó cho vị trí của một nguyên tử oxygen: 0,3333; 0,6667; 0,0618. Các số này là phần của ba cạnh. Một dòng khác của tệp, ở đây ta bỏ qua, nói cách tìm mọi nguyên tử oxygen còn lại từ nguyên tử này.

Có hai nguyên tử nằm gần đó. Một ở (0,6667; 0,3333; −0,0618), một ở (−0,3333; 0,3333; −0,0618). Chúng ở cách bao xa?

Bạn thử với nguyên tử thứ nhất. Lấy hiệu của các phần, nhân mỗi hiệu với cạnh của nó, và bạn có ba độ dài: 1,50; −1,50 và −0,91 Å. Định lí Pythagoras cho ra 2,31 Å. Một người bạn làm y như vậy với nguyên tử thứ hai và được 3,48 Å.

::: figure fig:vec-ice-cell {fig=f1-08-ice-cell width=0.85}
Cái hộp của nước đá, chỉ vẽ các nguyên tử oxygen. Các đường nét liền đi từ một nguyên tử oxygen đến bốn nguyên tử kề bên. Hai trong bốn nguyên tử ấy là hai nguyên tử của câu hỏi.
:::

Bây giờ hãy nhìn chính tinh thể, trong @fig:vec-ice-cell. Nguyên tử oxygen ở giữa có bốn nguyên tử kề bên, và không thấy nguyên tử nào gần hơn hẳn. Vậy mời bạn bỏ phiếu:

1. Một nguyên tử ở cách 2,31 Å, nguyên tử kia cách 3,48 Å. Hình vẽ không đủ tốt để cho thấy điều đó.
2. Hai nguyên tử ở xa như nhau, và một trong hai bạn đã bấm nhầm máy tính.
3. Hai nguyên tử ở xa như nhau, và cả 2,31 lẫn 3,48 đều sai.

Có lẽ nên biết thêm rằng máy tính không có lỗi gì. Hãy nhìn lại các dòng của tệp. Có một dòng chưa được dùng.

Mục 8.4 sẽ trả lời. Muốn đến đó, ta cần một danh sách ba số mà ta có thể cộng, quay và đo. Một danh sách như thế mô tả một liên kết, một lưỡng cực, một lực hay một bước đi trong tinh thể. Trước đây, bạn đã vẽ nó thành một mũi tên. Trong chương này, bạn tính với nó.

## Mục tiêu

Sau chương này bạn có thể:

- cộng các lưỡng cực liên kết như cộng những mũi tên, trên giấy và bằng số;
- tìm độ dài của một liên kết và góc giữa hai liên kết từ một danh sách toạ độ;
- chứng minh góc của methane, 109,47°;
- tính độ xoắn của một chuỗi từ bốn nguyên tử;
- tính một khoảng cách trong tinh thể, cả khi các trục không vuông góc với nhau;
- quay một phân tử và soi gương nó trên giấy, rồi nhìn một cái dấu mà biết đã làm việc nào trong hai việc ấy.

## Bạn đã sẵn sàng chưa?

1. Một tam giác có một góc vuông, và hai cạnh ở góc ấy dài 3 cm và 4 cm. Cạnh thứ ba dài bao nhiêu?
2. Côsin của 0°, 90° và 180° bằng bao nhiêu?
3. Một cái que dài 2,0 cm nghiêng lên 30° so với mặt bàn. Nó đi sang phải bao xa, và lên cao bao nhiêu?
4. $(-3) \times (-2)$ bằng bao nhiêu, và $-0{,}5 + 0{,}3$ bằng bao nhiêu?
5. Phân tử carbon dioxide có dạng gì, và phân tử nước có dạng gì? Cả hai đều có trong @sec:arrows-that-add.

Đáp án là 5 cm; 1, 0 và −1; 1,7 cm và 1,0 cm; 6 và −0,2; dạng thẳng, và dạng gấp khúc với góc 104,5°.

## Dự đoán

Bốn cái que cắm vào một viên đất nặn. Cả bốn đều đi ra từ tâm của viên đất, và chỉ ra những hướng xa nhau hết mức có thể. Góc giữa hai que cạnh nhau là bao nhiêu: 90°, 109,5° hay 120°? Hãy viết đáp án của bạn và một lí do. @sec:length-and-angle sẽ trở lại chuyện này, và mục ấy cho thấy nhiều hơn một cái góc: nó cho thấy không cách sắp xếp nào khác làm được tốt hơn.
