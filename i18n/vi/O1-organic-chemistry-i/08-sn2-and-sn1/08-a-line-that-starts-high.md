---
title: Một đường thẳng bắt đầu ở trên cao
source: content/O1-organic-chemistry-i/08-sn2-and-sn1/08-a-line-that-starts-high.md
source_hash: 8cc3a739
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần giấy kẻ ô, một cây thước và một giờ. Chưa có người nào làm thử trang này. Chúng tôi tính các con số ở phần "So sánh" bằng một chương trình. Hai trong ba bộ số liệu là số đo, một bộ năm 1935 [@hughes1935] và một bộ năm 1946 [@dostrovsky1946d]. Bộ thứ ba là mô phỏng. Một chương trình tạo ra nó từ hai hằng số của năm 1940 [@bateman1940] và độ tản 3%, nên nó không cho bạn biết điều gì mới về chất ấy. Nó có mặt ở đây để luyện mắt cho bạn.

## Câu hỏi

Ba cái bình, ba chất, ba bạn phản ứng. Với mỗi bình, có người đã đo hằng số tốc độ khi lượng bạn phản ứng khác nhau. Đường thẳng bắt đầu ở đâu, và nó dốc bao nhiêu? Từ hai điều ấy, bạn có nói được trong bình có những dòng nào chảy không?

::: lab lab:sub-line-with-intercept (Một đường thẳng bắt đầu ở trên cao) {kind=data data=two-streams-simulated}

**Bộ A, số đo.** 2-Iodooctane và iodide trong propanone ở gần 30 °C. Hằng số tốc độ là của việc góc quay của ánh sáng mất đi, tính bằng $10^{-4}$ 1/s.

| Iodide, mol/L | 0,102 | 0,106 | 0,182 |
| ------------- | ------ | ------ | ------ |
| Hằng số | 2,79 | 2,90 | 4,67 |

**Bộ B, số đo.** 1-Bromo-2,2-dimethylpropane và hydroxide trong ethanol có 30% nước ở 95 °C, tính bằng $10^{-7}$ 1/s.

| Hydroxide, mol/L | 0,015 | 0,075 | 0,200 |
| ------------- | ------ | ------ | ------ |
| Hằng số | 1,54 | 1,54 | 1,53 |

**Bộ C, mô phỏng.** 2-Bromopropane và một base trong ethanol có 20% nước ở 55 °C, tính bằng $10^{-5}$ 1/s.

| Base, mol/L | 0 | 0,01 | 0,05 | 0,1 | 0,5 | 1,0 |
| ---------- | ------ | ------ | ------ | ------ | ------ | ------ |
| Hằng số | 0,246 | 0,297 | 0,475 | 0,696 | 2,53 | 4,99 |

**Việc của bạn.**

1. Vẽ mỗi bộ lên một đồ thị riêng, với hằng số đi lên. Cho cả hai trục bắt đầu từ 0.
2. Đặt thước qua các điểm của mỗi bộ. Với mỗi đường thẳng, hãy nói nó có bắt đầu từ 0 không và nó có đi lên không.
3. Bạn thấy những dòng nào của @eq:sub-rate-sum trong mỗi bộ?
4. Ở bộ C, bốn điểm đầu nằm cả trong một góc của tờ giấy. Hãy vẽ lại chúng lên một đồ thị thứ hai chỉ đến 0,1 mol/L. Bây giờ bạn thấy điều gì mà trước đó không thấy được?
5. Đọc cả hai hằng số của bộ C, mỗi số với đơn vị của nó. Lấy điểm bắt đầu từ đồ thị thứ hai và độ dốc từ đồ thị thứ nhất. Vì sao lại chia như thế?
6. Tính phần của dòng có base ở 0,01; 0,05; 0,1; 0,5 và 1 mol/L. Ở lượng nào thì hai dòng bằng nhau?
7. Bộ A chỉ có ba điểm, và hai điểm trong đó nằm sát nhau. Bạn biết chắc đến đâu đường thẳng của nó bắt đầu ở chỗ nào?

:::

## So sánh

Hãy làm việc của mình trước. @fig:sub-lab-three-lines có các đồ thị.

::: figure fig:sub-lab-three-lines {fig=o1-08-lab-three-lines width=1}
Ba bộ số liệu, và góc của bộ C vẽ lại. Các điểm của A và B là số đo, còn các điểm của C là mô phỏng.
:::

- **Bộ A.** Nó đi lên, và một đường thẳng qua 0 khớp với cả ba điểm trong khoảng 4%. Vậy gần như tất cả đi với iodide.
- **Bộ B.** Nó nằm ngang. Tốc độ không cần đến hydroxide.
- **Bộ C.** Nó đi lên và bắt đầu ở trên cao. Cả hai dòng đều có mặt.
- **Hai đồ thị của C.** Trên đồ thị thứ nhất, điểm bắt đầu trông như ở 0. Trên đồ thị thứ hai, thước gặp trục ở 0,25. Các điểm có nhiều base giữ chắc độ dốc, vì ở đó một điểm lệch chút ít hầu như không làm thước xoay. Các điểm có ít base giữ chắc điểm bắt đầu.
- **Các hằng số của C.** Mỗi điểm lệch khoảng 3% giá trị của chính nó, nên các giá trị nhỏ được biết sát hơn. Vì lí do này chương trình cho chúng trọng số lớn hơn. Đường thẳng tốt nhất của nó bắt đầu ở 0,247 và có độ dốc 4,62. Vậy $k = 0{,}25 \times 10^{-5}$ 1/s và $k_2 = 4{,}6 \times 10^{-5}$ L/(mol s). Các số mà chương trình đã đưa vào là 0,237 và 4,75. Điểm bắt đầu giữa 0,23 và 0,26 và độ dốc giữa 4,5 và 4,9 là tốt.
- **Các phần.** Từ đường thẳng tốt nhất, chúng là 16; 48; 65; 90 và 95%. Các số mà chương trình đã đưa vào cho 17; 50; 67; 91 và 95%. Hai dòng bằng nhau ở $0{,}247/4{,}62 = \qty{0.053}{mol/L}$, còn chỗ đúng là 0,050.
- **Điểm bắt đầu của bộ A.** Một cây thước được phép bắt đầu ở đâu cũng được thì gặp trục ở gần 0,4 chứ không ở 0. Nhưng ba điểm, trong đó có hai điểm sát nhau, thì không giữ chắc được điều này. Và từ @ex:sub-iodide-counts bạn biết rằng tốc độ này tăng chậm hơn lượng iodide một chút. Điều đó làm đường thẳng cong đi và nâng điểm bắt đầu giả của nó lên. Vậy bộ này nói "phần lớn đi với iodide" chứ không nói "chỉ đi với iodide".

**Bạn kết luận được gì?** Độ dốc thuộc về dòng cần bạn phản ứng, và điểm bắt đầu thuộc về dòng không cần. Một tốc độ đo ở chỉ một lượng thì không bao giờ cho bạn biết cả hai. Và một đường thẳng không cho biết ai làm việc trong dòng kia. Ở bộ C, đó có thể là dung môi đến từ phía sau, hoặc một cation đang đợi, như @sec:sub-streams đã nói.

## Thay đổi một điều

Bạn được xin thêm một bình nữa cho bộ A. Bạn chọn lượng iodide nào, và vì sao? (Một lượng nhỏ, chẳng hạn 0,01 mol/L. Nếu đường thẳng bắt đầu từ 0 thì ở đó hằng số gần 0,26. Nếu nó bắt đầu ở 0,4 thì hằng số trên 0,6. Hai số này dễ phân biệt. Thêm một bình nữa ở 0,18 mol/L thì chẳng dạy bạn điều gì về điểm bắt đầu.)
