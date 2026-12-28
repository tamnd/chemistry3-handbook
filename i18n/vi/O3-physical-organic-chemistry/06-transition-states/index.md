---
title: Trạng thái chuyển tiếp
source: content/O3-physical-organic-chemistry/06-transition-states/index.md
source_hash: 9ea0818e
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:tsx-opening-two-lines {fig=o3-06-opening-two-lines width=1}
Một phản ứng, hỏi hai lần. Bên trái, có người làm nóng cái bình. Bên phải, có người nén nó. Maleic anhydride với 9,10-dimethylanthracene trong toluene. Số liệu của Kiselev [@kiselev2013].
:::

Hai phân tử trong một chất lỏng ấm trở thành một. Một nhà hoá học đo xem việc ấy nhanh đến đâu. Đầu tiên chị làm nóng cái bình, rồi chị nén nó, mạnh hơn cả đáy biển sâu nhất. Chị được hai dãy điểm, và dãy nào cũng gần như nằm trên một đường thẳng (@fig:tsx-opening-two-lines). (Maleic anhydride gây bỏng da và mắt, bụi của nó có thể gây hen. Toluene dễ bắt cháy, hơi của nó làm người ta chóng mặt [@pubchem2026]. Chúng ta chỉ cần các con số của chúng.)

Rồi chị đặt bút chì xuống và nói: "Trạng thái chuyển tiếp thì chặt, và nó nhỏ hơn hai phân tử đã tạo ra nó."

Hãy dừng chị lại ở đó. Không ai có một cái chai đựng trạng thái chuyển tiếp. Không ai lấy nó ra mà đo bằng thước được. Chưa đến một phần triệu của một phần triệu giây là nó đã biến mất. Thế mà chị nói tỉnh bơ rằng nó được dựng nên như thế nào. *Chị lấy điều đó ở đâu ra?*

Chị có hai độ dốc, và mỗi độ dốc là một sự thật về một thứ không giữ lại được. Chương này dạy bạn đọc chúng, và biết khi nào một độ dốc nói ít hơn điều bạn muốn. Sau đó là cách hỏi thứ ba. Bạn đổi một nhóm trong phân tử, rồi nhìn trên bản đồ xem ngọn đèo đi về đâu.

::: figure fig:tsx-three-views-pass {fig=o3-06-three-views-pass width=1}
Vẫn phản ứng ấy, nhìn theo ba cách. Một cái bình đứng trong bể nước ấm. Hai liên kết hình thành được một nửa, trong chốc lát. Và có một độ cao, với một kí hiệu mà bạn đã biết từ Tập P4. Chỉ cách nhìn thứ nhất là thứ bạn sờ được.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- phân biệt một cái đỉnh với một thung lũng, và nói vì sao giữ lại được cái này mà không giữ được cái kia;
- tìm $\Delta H^\ddagger$ và $\Delta S^\ddagger$ từ vài hằng số tốc độ, cùng với sai số mà hai con số ấy có chung, và nói khi nào sự khác nhau giữa hai phản ứng là có thật;
- tính xem một áp suất làm gì với một tốc độ, và đọc dấu của thể tích hoạt hoá một cách cẩn thận;
- vẽ bản đồ có hai con đường cho một phản ứng tách, và dời ngọn đèo trên bản đồ ấy;
- nói quy tắc Hammond làm gì trên bản đồ này, và ở đâu thì xảy ra điều ngược lại.

## Bạn đã sẵn sàng chưa?

1. Một giai đoạn có một phân tử có $k = \qty{1.0}{1/s}$ ở 25 °C. Ngọn đèo của nó cao bao nhiêu?
2. Hai phân tử thành một ở trên đèo. Bạn nghĩ $\Delta S^\ddagger$ sẽ có dấu gì?
3. Người ta làm một alkene theo E2 hoặc theo E1. Trong mỗi cách, liên kết nào đứt trước?
4. Một giai đoạn đi xuống rất xa. Ngọn đèo của nó trông giống điểm đầu hay điểm cuối?

Đáp án là: câu 1, $RT\ln(k_\mathrm{B}T/hk) = 73{,}0$ kJ/mol (@def:pas-gibbs-energy-of-activation). Câu 2, dấu trừ, vì hai chất tham gia đang tự do thì mất tự do (@sec:pas-sign). Câu 3: trong E2 cả hai liên kết đứt trong một giai đoạn (@def:eli-e2), còn trong E1 nhóm rời đi trước (@def:eli-e1). Câu 4: ngọn đèo nằm sớm và trông giống điểm đầu (@mod:hil-hammond).

> **Ba từ bạn cần.** *Ngọn đèo*, hay trạng thái chuyển tiếp, là điểm cao nhất của một giai đoạn. *Chất trung gian* nằm trong một thung lũng giữa hai ngọn đèo. *Phương trình Eyring* đổi một hằng số tốc độ thành độ cao của ngọn đèo, $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$.

> **Một kí hiệu thuộc về ngọn đèo.** Dấu ‡ nói "ở trên đèo trừ đi ở điểm đầu". Vậy $\Delta V^\ddagger$ là hiệu của hai thể tích, và cứ thế với các chữ khác. Không con số nào có dấu này là tính chất của riêng ngọn đèo.

## Dự đoán

Hai phân tử thành một ở trên đèo. Cái bình đang ở áp suất của không khí. Bây giờ bạn nén chất lỏng với 260 MPa, mạnh gấp khoảng 2600 lần. Phản ứng sẽ

- chậm hơn, vì các phân tử có ít chỗ để chuyển động hơn;
- nhanh như trước, vì chất lỏng hầu như không nén được;
- nhanh hơn một chút, vài phần trăm;
- nhanh gấp nhiều lần?

Hãy chọn một, và ghi lí do của bạn ra giấy. Câu trả lời nằm ở @sec:tsx-one-real-case.
