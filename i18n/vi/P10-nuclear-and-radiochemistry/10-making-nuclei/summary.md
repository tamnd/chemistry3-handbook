---
title: Tóm tắt
source: content/P10-nuclear-and-radiochemistry/10-making-nuclei/summary.md
source_hash: eeda18cd
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn bắt đầu với một chiếc hộp không rỗng vào thứ ba. Bây giờ bạn biết rằng nó chưa bao giờ là một cái kho. *Trong nó, lúc nào cũng có thứ gì đó đang sinh ra, và lúc nào cũng có thứ gì đó đang mất đi.*

::: figure fig:mkn-summary {fig=p10-10-summary-hit-limit-milk width=1}
Cả chương trong bốn hình: hai phép cộng, cú trúng hiếm hoi, giới hạn, và người mẹ ở lại trong khi con ra đi.
:::

- *Hai phép cộng* đúng trong mọi phản ứng: tổng số proton và tổng số khối (@sec:mkn-two-sums). Chúng nói cái gì có thể đi ra.
- *Người ta nhận ra một nguyên tố mới nhờ hoá học của nó.* Năm 1934, độ phóng xạ rời khỏi nhôm và đi cùng một chất khí (@sec:mkn-chemists-proof).
- *Bắn trúng là chuyện hiếm,* vì các hạt nhân rất nhỏ. Tiết diện hạt nhân nói một phản ứng nào đó xảy ra thường xuyên đến đâu, dưới dạng một diện tích (@def:mkn-cross-section).
- *Các khối lượng nói ai trả tiền* (@sec:mkn-who-pays). Một neutron gặp nitrogen-14 (nitơ) thì giải phóng 0,63 MeV.
- *Tạo ra và phân rã cùng lúc thì dẫn đến một giới hạn,* $R\tau$. Sau một, hai và ba chu kì bán rã đã có 50; 75 và 87,5 phần trăm của nó (@ex:mkn-limit).
- *Bầu trời giữ khoảng 60 tấn carbon-14,* và mỗi năm nó làm ra và mất đi khoảng 7,5 kg (@ex:mkn-stock-of-the-air).
- *Một máy phát* giữ mẹ và cho con đi, vì hai bên là hai nguyên tố khác nhau (@sec:mkn-one-stays). Đỉnh đến sau 22,8 giờ, và mỗi buổi sáng cho 78 phần trăm của buổi sáng trước (@ex:mkn-twenty-three-hours, @ex:mkn-friday).
- *Một đồng phân* là cùng hạt nhân ấy với nhiều năng lượng hơn, và nó có cùng hoá học (@def:mkn-isomer).
- *Technetium làm được nhiều việc* vì nó có nhiều số oxi hoá, và một cái lồng cho nó địa chỉ (@sec:mkn-address).
- *Không ai giữ được một kho* chứa thứ cứ 66 giờ lại giảm một nửa (@sec:mkn-no-stock).

## Dự đoán của bạn

Bạn đã viết ra khi nào chiếc hộp chứa nhiều nhất: sau 6 giờ, sau một ngày, hay sau một tuần. Sau 6 giờ, nó có 61 phần trăm của đỉnh. Đỉnh ở 22,8 giờ. Sau một tuần, nếu không ai rửa, còn 24 phần trăm của đỉnh. Nếu bạn viết "sau một tuần" thì bạn đã nghĩ đến một cái kho đang đầy dần. Lúc đầu, phần lớn mọi người đều nghĩ thế.

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $R = N\sigma\phi$ | @eq:mkn-rate | lớp mỏng, và không hạt nhân nào đứng trong bóng của hạt nhân khác |
| $Q = (m_\text{trước} - m_\text{sau}) \times 931{,}494\ \mathrm{MeV/u}$ | @eq:mkn-q | điện tích hai bên bằng nhau, nhờ vậy được dùng cả nguyên tử |
| $N_\mathrm{lim} = R\tau$ | @eq:mkn-limit | tốc độ đều đặn, trong nhiều chu kì bán rã |
| $N = \frac{R}{\lambda}(1 - \mathrm{e}^{-\lambda t})$ | @eq:mkn-stock | tốc độ đều đặn, và lúc đầu không có gì |
| $\mathcal{A}_2 = f\mathcal{A}_1(0)\frac{\lambda_2}{\lambda_2-\lambda_1}(\mathrm{e}^{-\lambda_1 t} - \mathrm{e}^{-\lambda_2 t})$ | @eq:mkn-daughter | lần rửa không để sót lại chút con nào |
| $t_\mathrm{max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2-\lambda_1}$ | @eq:mkn-top | cũng như trên, và hai hằng số khác nhau |

## Chỗ hay sai, và cách tránh

| Chỗ trượt | Điều giúp được |
| ------------------------------ | -------------------------------------------- |
| Quên rằng một electron tính là $-1$ trong tổng số proton | Viết con số ấy dưới electron |
| Coi một $Q$ dương là một lời hứa | Hỏi điều gì giữ hai bên cách xa nhau |
| Để cho lượng có sẵn tăng theo đường thẳng | Nhìn khoảng cách đến giới hạn, rồi giảm nửa nó |
| Để cho con giảm theo chu kì của chính nó khi mẹ còn đó | Sau đỉnh, cả hai giảm theo chu kì của mẹ |
| Cộng dồn những gì chưa rửa ra | Cái bạn để lại thì phân rã |
| Tìm một hoá học tách được hai dạng của technetium-99 | Đếm proton: 43 và 43 |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $R$ | tốc độ tạo ra, số hạt nhân trong một giây, 1/s | @eq:mkn-rate |
| $\sigma$ | tiết diện hạt nhân, cm² hoặc barn | @def:mkn-cross-section |
| $\phi$ | số hạt đi qua một xentimét vuông trong một giây, 1/(cm² s) | @def:mkn-cross-section |
| $Q$ | năng lượng mà một phản ứng giải phóng, MeV | @eq:mkn-q |
| $N_\mathrm{lim}$ | lượng có sẵn ở giới hạn | @eq:mkn-limit |
| $f$ | phần các phân rã dẫn đến con | @eq:mkn-daughter |
| $t_\mathrm{max}$ | thời gian từ một lần rửa đến đỉnh, h | @eq:mkn-top |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng sau một ngày. Nếu có câu nào không nhớ ra, hãy đến mục ghi phía sau nó.

1. Năm 1934, điều gì cho thấy máy đếm đang nghe một *nguyên tố* mới chứ không phải một loại nhôm mới? Xem @sec:mkn-chemists-proof.
2. Vì sao tiết diện không phải là kích thước của hạt nhân? Xem @sec:mkn-not-a-size.
3. Vì sao lượng carbon-14 của Trái Đất không tăng mãi? Xem @sec:mkn-tap-and-drain.
4. Hai điều nào xảy ra trong hộp từ thứ hai đến thứ ba? Xem @sec:mkn-why-tuesday.
5. Vì sao molybdenum ở lại trên cột, và vì sao technetium ra đi? Xem @sec:mkn-one-stays.
6. Vì sao người ta gửi mẹ chứ không gửi con? Xem @sec:mkn-ice.
