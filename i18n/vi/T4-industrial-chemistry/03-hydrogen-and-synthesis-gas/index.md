---
title: Hydrogen và khí tổng hợp
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/index.md
source_hash: 2f68eeb1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rfm-opening {fig=t4-03-opening-where-is-the-hydrogen width=1}
Ba chỗ để tìm hydrogen (hiđro): một ống dẫn khí, một vòi nước và không khí. Dưới mỗi chỗ là lượng hydrogen có trong đó.
:::

Mỗi năm thế giới dùng khoảng một trăm triệu tấn hydrogen. Nó có mặt trong phân bón của một cánh đồng, trong xăng dầu của một chiếc xe buýt và trong keo của một cái kệ. Thế nhưng hầu như chẳng ai từng thấy một bồn hydrogen, và trong không khí thì gần như không có: nửa mililít trong một mét khối [@wikipediahydrogen2026].

Vậy tất cả chỗ ấy đến từ đâu (@fig:rfm-opening)?

Nó đang gắn với một thứ khác, và phải có người lấy nó ra khỏi đó. Nước có rất nhiều hydrogen và giữ nó rất chặt. Khí thiên nhiên có một phần tư khối lượng là hydrogen, và nó đến qua một đường ống đã có sẵn. Thế là đủ để quyết định. Khoảng một nửa lượng hydrogen của thế giới được làm từ khí thiên nhiên và hơi nước [@wikipediahydrogenproduction2026].

Hoá đơn cho việc này đến dưới dạng một chất khí thứ hai. Cứ một tấn hydrogen thì phương trình đặt lên bàn ít nhất năm tấn rưỡi carbon dioxide (cacbon đioxit). Bạn sẽ tự tính con số này ở Mục 3.5, và chỉ cần bốn nguyên tử khối.

::: figure fig:rfm-three-views {fig=t4-03-three-views-a-reformer width=1}
Cỗ máy lấy hydrogen ra khỏi methane (metan). Thứ bạn thấy, việc các phân tử làm, và điều sổ sách nói.
:::

Trong đó còn có một câu đố. Methane và hơi nước có thể nằm cạnh nhau cả năm mà chẳng có gì xảy ra. Các bảng số cũng nói vậy: ở 25 °C, phản ứng không đi. Thế mà nó đi trong hàng trăm nhà máy, ngày cũng như đêm, trong những cái ống đứng giữa lửa (@fig:rfm-three-views). Ngọn lửa đã thay đổi điều gì?

## Mục tiêu

Học xong chương này, bạn có thể:

- từ hai con số trong bảng, tính xem một phản ứng đổi chiều ở nhiệt độ nào;
- nói vì sao phản ứng thứ nhất của nhà máy phải nóng còn phản ứng thứ hai kết thúc trong mát;
- đọc trên đồ thị xem còn lại bao nhiêu methane;
- nói vì sao áp suất lại cao, tuy nó làm hại cân bằng;
- tính lượng carbon dioxide của một tấn hydrogen, phần của phương trình và phần của ngọn lửa;
- đặt đúng câu hỏi khi có người gọi hydrogen là xám, xanh lam hay xanh lục.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng nhận 100 kJ/mol nhiệt, và entropy của nó tăng 100 J/(K mol). Năng lượng Gibbs của nó ở 300 K là bao nhiêu?
2. Một mol methane cháy, và nước đi ra ở thể hơi. Bao nhiêu nhiệt toả ra?
3. Một chất khí có 2 mol hydrogen, 1 mol carbon monoxide (cacbon oxit) và 1 mol hơi nước ở 20 bar. Phần áp suất nào là của hydrogen?

Đây là các câu trả lời. Ở câu 1, đó là $100 - 300 \times 0{,}100 = +70$ kJ/mol, nên phản ứng không tự đi (@sec:why-gibbs-energy). Ở câu 2, đó là 802 kJ, nhiệt trị thấp (@def:enr-heating-value). Ở câu 3, đó là một nửa, 10 bar.

> **Năng lượng Gibbs và hằng số cân bằng.** $\Delta G^\circ = \Delta H^\circ - T\,\Delta S^\circ$, và $\Delta G^\circ = -RT \ln K$ (@der:ext-k-from-g). $\Delta G^\circ$ âm nghĩa là $K > 1$, và khi ấy các sản phẩm thắng, nếu mọi chất khí đều có 1 bar.

> **Hai cách đẩy một cân bằng.** Tăng áp suất thì có lợi cho phía có ít phân tử khí hơn. Tăng nhiệt thì có lợi cho phía nhận nhiệt (@sec:far-piston, @sec:far-heat).

> **Dấu.** Nhiệt đi *vào* hộp thì dương. Mọi nhiệt, entropy và nhiệt dung của chương này là cho 25 °C và 1 bar [@wagman1968].

## Dự đoán

Hai cái ống chứa methane và hơi nước, một phần methane và ba phần hơi nước. Cả hai đều ở 850 °C, và cả hai đã được để yên cho đến khi không còn gì thay đổi nữa. Ống thứ nhất có áp suất 1 bar, ống thứ hai 25 bar. Trong ống nào còn lại nhiều methane hơn? Hay là bằng nhau?

Hãy viết ra câu trả lời của bạn và một câu nói lí do. @sec:rfm-left có lời giải.
