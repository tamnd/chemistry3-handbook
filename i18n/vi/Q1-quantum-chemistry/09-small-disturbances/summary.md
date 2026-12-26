---
title: Tóm tắt
source: content/Q1-quantum-chemistry/09-small-disturbances/summary.md
source_hash: 5c0ed58b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:nud-summary. Bạn có kể được cả chương bằng bốn hình này mà không dùng công thức nào không?

::: figure fig:nud-summary {fig=q1-09-summary-small width=1}
Một đám mây cũ trên một cái sàn mới, hai mức đẩy nhau, một đám mây nghiêng trong trường, và hai mức bằng nhau mở ra như một cái kéo.
:::

- *Giữ lấy đáp án cũ.* Hãy viết toán tử thành bài toán đã giải và một nhiễu loạn (@eq:nud-split). Rồi hỏi xem nhiễu loạn thêm vào điều gì.
- *Bậc một.* Đó là trung bình của nhiễu loạn trong trạng thái cũ (@law:nud-first-order). Với mức thấp nhất, nó không bao giờ quá thấp.
- *Đám mây ở đâu.* Một cái bướu ở chỗ nút thì gần như không làm gì (@sec:nud-where). Một trung bình cũng có thể bằng 0 vì hình dạng, như với một đám mây tròn trong trường.
- *Một láng giềng.* Một láng giềng ở khoảng cách $D$ có độ ghép $b$ trộn vào với phần góp $-b/D$ và dời mức đi $b^2/D$ (@der:nud-one-neighbour).
- *Một nửa.* Đám mây được lợi gấp đôi độ dời và trả lại một nửa phần lợi cho việc trộn (@sec:nud-half).
- *Dấu.* Các láng giềng đẩy một mức ra xa chúng. Vậy bậc hai hạ mức thấp nhất xuống, với mọi nhiễu loạn (@sec:nud-always-down).
- *Độ mềm.* Một nguyên tử chỉ có lưỡng cực khi ở trong trường. Vậy năng lượng của nó giảm theo bình phương của trường, và độ phân cực hoá của hydrogen là $4{,}5\,a_0^3$ (@eq:nud-hydrogen).
- *Các mức bằng nhau.* Chúng trộn nửa này nửa kia ngay lập tức, và chúng tách ra theo luỹ thừa thứ nhất của nhiễu loạn. Hãy giải ma trận nhỏ của chúng trước (@sec:nud-full-mixing).
- *Nhỏ so với khoảng chênh.* Hãy so mỗi độ ghép với khoảng cách của hai mức mà nó nối, và không với gì khác (@prop:nud-small).
- *Khi nào dừng.* Ngay cả với một nhiễu loạn nhỏ, chuỗi cũng có thể trở nên xấu. Số hạng nhỏ nhất là chỗ để dừng, và nó cho bạn biết sai số (@sec:nud-turns-bad).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $E^{(1)} = \int\psi_0\,\hat H'\,\psi_0\,\mathrm{d}\tau$ | @eq:nud-first-order | trạng thái có mức của riêng mình |
| $c_j = -\frac{H'_{j0}}{E_j - E_0}$ | @eq:nud-shares | mỗi phần góp đều nhỏ |
| $E^{(2)} = -\sum_j\frac{\lvert H'_{j0}\rvert^2}{E_j - E_0}$ | @eq:nud-second-order | như trên, và tổng chạy qua cả các trạng thái tự do |
| $\sqrt{(D/2)^2 + b^2} - \tfrac D2$ | @eq:nud-exact-two | chỉ có hai mức, với $b$ lớn nhỏ tuỳ ý |
| $E - E_0 = -\tfrac12\alpha_\mathrm{p}\mathcal{E}^2$, $\mu = \alpha_\mathrm{p}\mathcal{E}$ | @eq:nud-polarizability | trường yếu, như nhau trong cả nguyên tử, trước đó không có lưỡng cực |
| $\frac{\alpha_\mathrm{p}}{4\pi\varepsilon_0} = \tfrac92a_0^3$ | @eq:nud-hydrogen | mức thứ nhất của hydrogen, proton là một điểm đứng yên |
| $\Delta E = \pm3F$ tính bằng hartree | @eq:nud-minus-three | mức thứ hai của hydrogen, $F$ theo đơn vị $\qty{5.142e11}{V/m}$, độ ghép lớn hơn các khoảng chênh nhỏ |
| $\frac{E}{E_\mathrm{h}} = -Z^2 + \tfrac58Z - 0{,}1577 + \frac{0{,}0087}{Z}$ | @eq:nud-family | hai electron ở một hạt nhân, $Z \ge 2$, không có thuyết tương đối |

Có ba con số đáng thuộc lòng: $4{,}5\,a_0^3$ hay 0,67 Å³ cho độ mềm của hydrogen, 1,6 meV cho độ dời của mức thứ hai của nó trong $10^7$ V/m, và một phần tư cho phần góp mà ở đó bậc hai lệch 6 phần trăm.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\hat H_0$, $\hat H'$ | bài toán đã giải, và nhiễu loạn | @eq:nud-split |
| $E^{(1)}$, $E^{(2)}$ | bậc một và bậc hai của năng lượng, J, eV hoặc $E_\mathrm{h}$ | @law:nud-first-order |
| $H'_{j0}$ | độ ghép của các trạng thái $j$ và 0 do nhiễu loạn | @eq:nud-coupling |
| $b$, $D$ | độ ghép và khoảng cách của hai mức | @der:nud-one-neighbour |
| $c_j$ | phần góp của trạng thái $j$ được trộn vào | @eq:nud-shares |
| $\mathcal{E}$ | điện trường, V/m | @eq:nud-field |
| $F$ | cũng trường ấy theo đơn vị $5{,}142\times10^{11}$ V/m | @der:nud-exact-cloud |
| $\alpha_\mathrm{p}$ | độ phân cực hoá; $\alpha_\mathrm{p}/(4\pi\varepsilon_0)$ là một thể tích, $a_0^3$ hoặc Å³ | @def:nud-polarizability |
| $\mu$ | moment lưỡng cực, C m hoặc debye | @def:nud-polarizability |
| $\chi$ | thay đổi của hàm ở bậc một | @eq:nud-one-equation |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và chờ một ngày. Nếu có câu nào bạn không nhớ ra, mục ghi trong ngoặc sẽ giúp bạn.

1. Bậc một cần biết gì về electron, và nó không biết điều gì? (@sec:nud-where)
2. Một mức có một láng giềng ở trên nó. Nó đi về phía nào, và hai điều gì quyết định nó đi bao xa? (@sec:nud-one-neighbour)
3. Vì sao một nguyên tử hydrogen trong trường chỉ có một nửa năng lượng mà bạn dự đoán từ lưỡng cực của nó? (@sec:nud-half)
4. Vì sao một quả bóng bay kéo một mẩu giấy, dù điện tích của nó mang dấu gì? (@sec:nud-how-small)
5. Mức thứ nhất của hydrogen dời theo bình phương của trường, còn mức thứ hai dời theo chính trường. Vì sao? (@sec:nud-full-mixing)
6. Có người nói với bạn rằng một nhiễu loạn 0,1 eV là nhỏ. Bạn hỏi lại điều gì? (@sec:nud-small)
