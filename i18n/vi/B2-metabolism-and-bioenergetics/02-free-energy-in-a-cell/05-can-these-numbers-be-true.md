---
title: Những con số này có thể đúng không?
source: content/B2-metabolism-and-bioenergetics/02-free-energy-in-a-cell/05-can-these-numbers-be-true.md
source_hash: 3d184c4d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười bước, hai cột {#sec:fre-true-numbers}

Một hồng cầu đưa glucose xuống thành pyruvate qua mười bước, và con đường này chạy suốt. Với mỗi bước có một giá trị chuẩn, và với các chất trong đó có những nồng độ đo được [@wikipediaglycolysis2026]. Vậy ta tính được mười giá trị thực bằng @eq:fre-real-gibbs, và @fig:fre-ten-bars có đủ cả mười. Bạn không cần biết các bước. Chúng sẽ lần lượt đến ở Chương 5. Ở đây ta chỉ nhìn các cột.

::: figure fig:fre-ten-bars {fig=b2-02-ten-bars width=1}
Mười bước của đường phân. Cột rỗng: các giá trị chuẩn ở pH 7. Cột đặc: các giá trị trong một hồng cầu ở 37 °C, do chúng tôi tính từ các nồng độ đo được. Số liệu: Wikipedia, "Glycolysis" [@wikipediaglycolysis2026], CC BY-SA 4.0. Chúng tôi đã lấy hai bảng và tính các cột đặc.
:::

*Nhìn lần thứ nhất: các con dốc đã biến mất.* Sáu cột rỗng chỉ lên trên, và cột cao nhất có 23,9 kJ/mol. Trong tế bào, hầu như chẳng còn gì. Bảy trong mười cột đặc nằm sát số không. Các bước ấy chạy gần chỗ nghỉ của mình, và chỉ một khoảng cách nhỏ giữ cho chúng đi tiếp. Ba cột đi xuống sâu.

*Nhìn lần thứ hai: có gì đó không ổn.* Bốn cột đặc chỉ *lên trên*. Chúng nhỏ, từ 0,1 đến 2,4 kJ/mol. Nhưng một bước có giá trị thực dương thì chạy ngược, mà bốn bước này thuộc về một con đường đang chạy xuôi. Định luật không có dòng chữ nhỏ nào cho phép điều ấy. Nếu con đường chạy thì bước nào của nó cũng đi xuống. Vậy hoặc định luật sai, hoặc các con số sai.

Các con số sai. Đây là điều nên học sớm: một người chưa từng ở trong phòng thí nghiệm vẫn có thể xét một bảng số.

## Sai bao nhiêu thì đủ? {#sec:fre-how-wrong}

::: example ex:fre-a-number-that-lies (Một con số không thể đúng)
Bước 5 biến dihydroxyacetone phosphate thành glyceraldehyde 3-phosphate. Nó có $\Delta G^{\circ\prime} = +7{,}56$ kJ/mol. Bảng của tế bào ghi 0,14 mmol/L chất thứ nhất và 0,019 mmol/L chất thứ hai. Tỉ số ấy phải sai bao nhiêu?

*Nó sẽ nghỉ ở đâu:* hằng số là $e^{-7{,}56/2{,}579} = 0{,}053$.

*Bảng nói nó đang ở đâu:* $Q = 0{,}019/0{,}14 = 0{,}136$. Số này lớn hơn $K'$, và $\Delta G = 2{,}579 \times \ln(0{,}136/0{,}053) = +2{,}4$ kJ/mol. Với các con số này, bước ấy chạy ngược.

*Cái gì sửa được:* một tỉ số nhỏ hơn $0{,}136/0{,}053 = 2{,}6$ lần. Chẳng hạn, glyceraldehyde 3-phosphate là 0,007 mmol/L thay vì 0,019 thì vừa.
:::

Hệ số 2,6 nghe như một cái sai rất tệ. Với một chất mà tế bào chỉ có vài micromol trong một lít thì không phải vậy. Người ta phải mở các tế bào ra, làm mọi enzyme ngừng lại cùng một lúc, và tìm chất loãng ấy giữa cả trăm chất khác. Nếu các enzyme chạy thêm một giây, các con số đã đổi. Ngoài ra, một phần các phân tử đang ngồi trên enzyme chứ không bơi tự do, mà phép đo thì đếm tất cả. Giá trị chuẩn cũng có độ không đảm bảo của nó: 1 kJ/mol là một hệ số 1,5 trong $K'$.

Vậy một tỉ số chắc đến đâu? Giả sử mỗi nồng độ có thể sai 20 phần trăm. Trong trường hợp xấu nhất, một số quá cao và số kia quá thấp, và tỉ số sai $1{,}2/0{,}8 = 1{,}5$ lần. Đó là $2{,}579 \times \ln 1{,}5 = 1{,}0$ kJ/mol. @fig:fre-how-sure cho thấy điều này làm gì với bước 5, và những độ không đảm bảo lớn hơn làm gì.

::: figure fig:fre-how-sure {fig=b2-02-how-sure-is-a-ratio width=1}
$\Delta G$ của bước 5 trong hồng cầu, với bốn độ không đảm bảo khác nhau cho mỗi nồng độ trong hai nồng độ, ở trường hợp xấu nhất. Chỉ khi mỗi con số có thể sai một hệ số 1,6 thì vạch mới xuống tới dưới số không. Tính ra.
:::

Logarit rộng lượng với những người đi đo. Sai 50 phần trăm trong một tỉ số chỉ là một kilôjun. Vì thế các cột *lớn* trong @fig:fre-ten-bars là chắc chắn, dù phòng thí nghiệm có làm gì đi nữa. Cũng vì thế mà không ai nên cãi nhau về dấu của một cột nhỏ.

::::: lab lab:fre-ten-steps-first-look (Những dấu nào là chắc?) {kind=data data=red-cell-steps}

**Số liệu.** Các nồng độ trong một hồng cầu, tính bằng mmol/L, và các giá trị chuẩn ở pH 7. Trang ấy lấy các bảng của mình từ một cuốn giáo trình, và chính nó nói rằng một số nồng độ chưa được biết rõ. Nó không in độ không đảm bảo cho con số nào. Vì vậy ta lấy 20 phần trăm cho mỗi số. Đây là phỏng đoán của chúng tôi.

| Chất | mmol/L | Chất | mmol/L |
| ------------------------ | -----: | ------------------------ | -----: |
| glucose 6-phosphate | 0,083 | phosphoenolpyruvate | 0,023 |
| fructose 6-phosphate | 0,014 | pyruvate | 0,051 |
| 3-phosphoglycerate | 0,12 | ATP | 1,85 |
| 2-phosphoglycerate | 0,030 | ADP | 0,14 |

| Bước | Nó làm gì | $\Delta G^{\circ\prime}$ (kJ/mol) |
| ---: | -------------------------------------------- | -----: |
| 2 | glucose 6-phosphate → fructose 6-phosphate | +1,67 |
| 8 | 3-phosphoglycerate → 2-phosphoglycerate | +4,4 |
| 10 | phosphoenolpyruvate + ADP → pyruvate + ATP | −31,7 |

**Việc cần làm.**

1. Trước khi tính, hãy đoán giá trị thực của mỗi bước nằm trên hay dưới số không.
2. Tính $Q$, rồi từ đó tính $\Delta G$ ở 37 °C, với $RT = 2{,}579$ kJ/mol.
3. $\Delta G$ có thể lệch bao xa, nếu mỗi nồng độ có thể sai 20 phần trăm, tất cả đều theo hướng xấu? Với các bước 2 và 8 có hai nồng độ, với bước 10 có bốn.
4. Viết một danh sách: những dấu nào là chắc?
5. Con đường chạy xuôi. Điều này cho bạn biết gì về bước có dấu chưa chắc?

:::::

### Chúng tôi tìm được gì

| Bước | $Q$ | $\Delta G$ (kJ/mol) | Độ không đảm bảo | Dấu có chắc không? |
| ---: | -----: | -----: | -----: | ---------------- |
| 2 | 0,17 | −2,9 | ±1,0 | có, dưới số không |
| 8 | 0,25 | +0,8 | ±1,0 | không |
| 10 | 29 | −23,0 | ±2,1 | có, dưới số không rất xa |

Hỗn hợp lật được con dốc của bước 2, và với độ không đảm bảo 20 phần trăm, dấu ấy vẫn chắc. Ở bước 8, hỗn hợp chỉ thiếu một chút nữa là lật được. Với bước này, chính con đường cho câu trả lời tốt hơn. Nó chạy xuôi, nên giá trị đúng nằm hơi thấp hơn số không, và tỉ số nhỏ hơn 0,18. Ở bước 10, ngay cả một phòng thí nghiệm tồi cũng không đổi được dấu.

### Kết quả của bạn bác bỏ điều gì

- Giá trị chuẩn quyết định chiều. Với bước 2, nó mang dấu sai.
- Một dấu ở gần số không cũng đáng tin như một dấu ở xa số không.

### Kết quả ấy không nói gì về

- Nó không nói nồng độ nào sai, và cũng không nói có phải cái sai nằm ở nồng độ hay không. Giá trị chuẩn cũng có thể lệch.
- Nó không nói một bước nhanh đến đâu. Bước 10 có đường đi xuống dài nhất, còn tốc độ của nó là một câu hỏi khác. Chương 13 kể toàn bộ câu chuyện.
- Ta đã lấy một bảng cho 25 °C và dùng nó ở 37 °C.

Chưa có người nào làm hết bài thực hành này theo bài viết. Nếu bạn làm, hãy cho chúng tôi biết bạn bị mắc ở đâu.

::: check chk:fre-liar
@fig:fre-check-liar có một con đường trong một tế bào tự đặt ra, từ A sang B, sang C, sang D. Con đường chạy xuôi. Một trong bốn nồng độ đã bị ghi lệch đi mười lần.

1. Tính $Q$ cho ba bước, và so mỗi số với $K'$. Bước nào không thể có được?
2. Hai nồng độ nào có thể là kẻ nói dối?
3. Hãy thử cả hai. Với nồng độ nào thì *mọi* bước đều đi xuống?
:::

::: figure fig:fre-check-liar {fig=b2-02-check-liar width=1}
Cho @chk:fre-liar. Một con đường ba bước với các hằng số và các nồng độ tính bằng mmol/L. Một nồng độ là sai. Tự đặt ra.
:::

## Ta đang ở đâu trên bản đồ {#sec:fre-map}

Ta chưa mở cánh cửa của tấm bản đồ, nhưng đã nhìn qua lỗ khoá. Chương này đã gọi tên bốn con phố trong đó (@fig:fre-map). Ở chương sau, ta gặp phân tử đã làm bạn ghép của ta ở đây, và hỏi vì sao ATP nằm cao đến thế.

::: figure fig:fre-map {fig=b2-02-map-four-steps width=1}
Tấm bản đồ của tập sách này với các bước của chương: bước 2, 5, 8 và 10 của đường phân.
:::
