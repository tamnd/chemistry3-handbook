---
title: Biết khối lượng là biết chất khí
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/index.md
source_hash: fec60963
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đặt một lít argon lên cân. Khí ở 25 °C, dưới áp suất 1 bar, và cân chỉ 1,612 g. Vậy bạn biết khối lượng các nguyên tử của khí. Ngoài ra bạn không biết gì cả: không nhiệt dung, không phổ, không lực. Bạn có nói được khí ấy có bao nhiêu entropy, đúng đến bốn chữ số không?

::: figure fig:mon-opening {fig=p6-04-opening-litre-of-argon width=1}
Một lít argon ở 25 °C và 1 bar. Cân cho biết khối lượng. Bên cạnh là câu hỏi của cả chương.
:::

Trong P3, tìm một entropy là việc nặng nhọc. Có người làm lạnh một tinh thể xuống gần không, làm ấm từng bước một, và đo nhiệt ở mỗi bước. Rồi người ấy cộng các diện tích và các bước nhảy lại. Với argon, @fig:mon-opening chỉ có một cái cân. Câu trả lời của chương này là 6,246 J/K cho một lít, và bạn sẽ tìm ra bằng bút chì.

::: figure fig:mon-three-views {fig=p6-04-three-views-vapour width=1}
Thuỷ ngân nhìn theo ba cách. Trái: một nhiệt kế ở −39 °C, kim loại trong đó vừa đủ lỏng. Giữa: các nguyên tử riêng lẻ ở phía trên kim loại, cách nhau rất xa. Phải: hai phép cộng cho entropy của kim loại, một từ dưới lên và một từ trên xuống.
:::

Nhưng câu trả lời ấy có đúng không? Trên giấy thì viết gì cũng được. @fig:mon-three-views cho thấy một phép thử. Một nhiệt kế cũ treo ngoài trời lạnh, và thuỷ ngân trong đó vừa đủ lỏng. Phía trên kim loại là hơi gồm các nguyên tử riêng lẻ, loãng đến mức không mắt nào thấy và không cân nào cân được. Hơi ấy là một chất khí như argon, nên entropy của hơi tính được từ khối lượng của một nguyên tử. Còn kim loại ở dưới thì đo được bằng nhiệt. Hai bên biết nhau, vì bên này biến thành bên kia. Ở cuối chương, ta cho hai bên gặp nhau.

(Hơi thuỷ ngân là chất độc, và không bài thực hành nào của sách này dùng đến. Nếu bạn có một nhiệt kế thuỷ ngân cũ, hãy để nguyên như thế. Đừng làm lạnh, đừng hơ nóng, đừng mở ra.)

## Mục tiêu

Sau chương này, bạn có thể:

- đếm trạng thái của một nguyên tử trong hộp bằng cách đếm các điểm trong một phần của quả cầu;
- nói bước sóng nhiệt là gì, và mỗi nguyên tử của một chất khí có bao nhiêu trạng thái chờ sẵn;
- nói vì sao phải chia cho $N!$ khi đếm một chất khí, và khi nào làm thế là đúng;
- tính entropy của một chất khí gồm các nguyên tử riêng lẻ từ khối lượng, nhiệt độ và áp suất;
- nói con số nào thử thách được công thức này, và con số nào chỉ lặp lại công thức;
- nói khi nào phép đếm hỏng.

## Bạn đã sẵn sàng chưa?

1. Một hạt ở trong một cái hộp dài $L$. Các mức của hạt phụ thuộc thế nào vào $L$, và thế nào vào số $j$?
2. Hai chuyển động của một phân tử không ảnh hưởng đến nhau. Bạn làm gì với hai tổng $q$ của chúng?
3. Làm sao tìm năng lượng Helmholtz từ $Q$?
4. $\ln N!$ bằng bao nhiêu khi $N$ lớn?
5. Một mol chất lỏng sôi ở điểm sôi. Làm sao tìm bước nhảy entropy từ lượng nhiệt?

Các câu trả lời là: theo $j^2/L^2$ (@eq:box-levels). Bạn nhân hai tổng với nhau (@law:prt-product). Đó là $-kT\ln Q$ (@eq:prt-big-helmholtz). Đó là $N\ln N - N$ (@law:thr-stirling). Ở câu 5, bạn chia lượng nhiệt cho nhiệt độ (@sec:low-jump).

## Dự đoán

Một tấm vách chia bình thành hai nửa bằng nhau. Cả hai bên đều chứa argon, cùng nhiệt độ và cùng áp suất. Bây giờ có người bỏ tấm vách đi. Mỗi nguyên tử có chỗ rộng gấp đôi lúc trước. Entropy có tăng không? Tăng bao nhiêu cho mỗi mol: không tăng, $R\ln2$, hay $2R\ln2$? Hãy viết ra cùng với lí do. Mục thứ ba có câu trả lời.
