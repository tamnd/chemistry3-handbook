---
title: Điều gì xếp thứ tự trên thang?
source: content/B1-biochemistry/11-lipids-and-membranes/07-what-orders-the-ladder.md
source_hash: 780434bc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần mười mảnh giấy nhỏ, một cây bút chì và bảng dưới đây. Chưa có người nào làm bài thực hành này.

| Chất | Khối lượng mol, g/mol | $P$, cm/s | $K$ |
| ------------------ | ------------ | ------------ | ------------ |
| ammonia | 17,03 | 0,13 | 0,0022 |
| nước | 18,02 | 0,0034 | 0,000042 |
| acetic acid | 60,05 | 0,0069 | 0,00053 |
| urea | 60,06 | 0,0000040 | 0,00000028 |
| propionic acid | 74,08 | 0,035 | 0,0023 |
| propane-1,2-diol | 76,10 | 0,00028 | 0,000064 |
| butyric acid | 88,11 | 0,095 | 0,0087 |
| glycerol | 92,09 | 0,0000054 | 0,0000020 |
| hexanoic acid | 116,16 | 1,1 | 0,14 |
| benzoic acid | 122,12 | 0,55 | 0,053 |

Table: Mười chất và một tấm màng. Các hàng xếp theo khối lượng.

::: lab lab:lip-ladder (Điều gì xếp thứ tự trên thang?) {kind=data data=B1/lipid-ladder}

**Câu hỏi.** Tính chất nào của một phân tử cho biết rõ nhất nó đi qua một tấm lipid nhanh đến đâu: kích thước của nó, hay việc nó ưa dầu? Hãy đoán trước. Tôi nghĩ đó là ______ .

**Số liệu.** Anne Walter và John Gutknecht đo tính thấm của một loại màng đối với nhiều phân tử nhỏ ở 25 °C [@walter1986]. Bảng trên có mười chất trong số đó. Tấm màng làm từ lipid của lòng đỏ trứng. Cả mười chất đều ở dạng không mang điện. Số $K$ cho biết có bao nhiêu chất ấy vào trong một loại dầu là hexadecane, khi trong nước có một phần.

**Việc của bạn.**

1. **Làm các mảnh giấy.** Viết mỗi chất lên một mảnh, cùng ba con số của nó. Xếp các mảnh thành một cột, $P$ lớn nhất ở trên cùng. Đó là thứ tự thật. Chép nó ra một tờ giấy.
2. **Xếp theo kích thước.** Giả sử phân tử nhỏ thì nhanh hơn. Xếp các mảnh sao cho khối lượng nhỏ nhất ở trên cùng.
3. **Đếm số lần đổi.** Đưa cột này về thứ tự thật. Mỗi bước, bạn chỉ được đổi chỗ hai mảnh nằm ngay trên và ngay dưới nhau. Bạn cần bao nhiêu lần đổi?
4. **Xếp theo dầu.** Xếp các mảnh sao cho $K$ lớn nhất ở trên cùng, rồi lại đếm số lần đổi.
5. **Kết luận.** Cột tệ nhất có thể có cần 45 lần đổi, còn một cột xáo trộn bất kì cần khoảng 22. Hai con số của bạn nói gì?
6. **Chia.** Tính $P/K$ cho từng chất. Hai chất nào khác hẳn các chất còn lại, và hai chất ấy có gì giống nhau?

:::

## Hãy so sánh {#sec:lip-ladder-compare}

1. Thứ tự thật là hexanoic acid, benzoic acid, ammonia, butyric acid, propionic acid, acetic acid, nước, propane-1,2-diol, glycerol, urea.
2. Xếp theo kích thước thì bạn cần 27 lần đổi. Như thế còn tệ hơn các mảnh giấy xáo trộn. Trong bảng này, các phân tử *lớn* lại nhanh hơn, vì chúng có nhiều bề mặt như dầu hơn.
3. Xếp theo dầu thì bạn cần 3 lần đổi. Ammonia phải lên trên hai acid, và nước phải lên trên propane-1,2-diol.
4. Với tám trong mười chất, $P/K$ nằm giữa 3 và 15 cm/s. Nước có 81 và ammonia có 59. Đó là hai phân tử nhỏ nhất trong bảng.

Vậy việc ưa dầu quyết định vị trí trên thang, và nó quyết định suốt năm luỹ thừa của mười. Các phân tử nhỏ nhất được thêm một thừa số khoảng năm đến mười. Cả hai phần của @eq:lip-overton đều có trong các mảnh giấy của bạn: $K$ ở thứ tự, và $D$ ở phần còn lại.

::: remark rem:lip-slab (Con số đằng sau nói gì)
Nếu $P = KD/l$ thì $P/K$ là $D/l$. Với $l = 3 \times 10^{-7}$ cm và $P/K = 10$ cm/s, ta được $D = 3 \times 10^{-6}$ cm²/s. Một phân tử nhỏ trong nước có khoảng $10^{-5}$ cm²/s. Vậy bên trong một tấm màng giống như một chất lỏng sánh hơn nước vài lần. Dầu hexadecane thay cho các đuôi khá tốt, nhưng nó không phải là các đuôi.
:::

## Bảng này nói được gì, và không nói được gì {#sec:lip-ladder-limits}

*Chưa ai hỏi về điện tích.* Cả mười chất đều trung hoà. Hãy đặt cạnh chúng một mảnh giấy cho Na⁺ với $1{,}6 \times 10^{-13}$ cm/s và 22,99 g/mol [@vorobyov2014]. Theo kích thước, nó đứng thứ ba, sau ammonia và nước. Thật ra nó đứng cuối cùng, thấp hơn urea bảy luỹ thừa của mười. Chỉ một điện tích đã thắng mọi thứ khác trong bảng này.

*Mười chất là ít.* Bốn trong mười chất là acid của cùng một họ. Trong một họ, mạch dài hơn thì vừa lớn hơn vừa giống dầu hơn, và điều đó làm kích thước trông tệ hơn so với thực tế.

*Đây chỉ là một tấm màng.* Lipid của lòng đỏ trứng ở thể lỏng tại 25 °C. Với các đuôi cứng hoặc với cholesterol, mọi con số đều nhỏ hơn.

*Chúng tôi gõ lại các con số* từ ảnh chụp bảng số trên BioNumbers [@bionumberspermeability2026], và chúng tôi chưa đọc chính bài báo.
