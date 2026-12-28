---
title: Hai cái ống nóng và một câu hỏi lạnh
source: content/B3-molecular-biology-for-chemists/05-damage-and-repair/07-two-hot-tubes.md
source_hash: 5c44447e
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi có phím ln và e.

## Câu hỏi {#sec:dmg-tubes-question}

Ở 25 °C, phải mất lâu hơn một đời người thì một nửa số base C trong một cái ống mới thành U. Không ai chờ được. Làm sao một bài báo in ra được tốc độ ở 25 °C? Tôi đoán rằng một nửa số ấy mất đi sau ______ năm.

::: lab lab:dmg-cold-and-warm (Hai cái ống nóng) {kind=data data=B3/cold-and-warm}

Đây là vài con số riêng lẻ từ một bài báo năm 2016 [@lewis2016]. Tất cả đều thuộc về base C tự do trong nước ở pH 7.

| Nhiệt độ | Hằng số tốc độ tính bằng s⁻¹ |
| ---: | ---: |
| 130 °C | 6,5 × 10⁻⁶ |
| 90 °C | 2,2 × 10⁻⁷ |
| 25 °C | ? |

**Việc của bạn.**

1. **Các chu kì bán huỷ.** Tính chu kì bán huỷ ở 130 °C theo giờ và ở 90 °C theo ngày. Với một công việc kéo dài một tuần, bạn sẽ chọn ống nào trong hai ống?
2. **Độ dốc.** Tính $E_\mathrm{a}$ từ hai hằng số tốc độ bằng
$$ \ln\frac{k_1}{k_2} = \frac{E_\mathrm{a}}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) . $$
3. **Đầu lạnh.** Tính $k$ ở 25 °C từ giá trị ở 90 °C.
4. **Câu trả lời.** Đổi nó thành chu kì bán huỷ theo năm.
5. **Một mối ngờ.** Giả sử tốc độ ở 130 °C sai 5 phần trăm. Điều đó làm gì với $k$ của bạn ở 25 °C?
6. **Một ống khác.** Trong một mạch đơn DNA ở 90 °C, hằng số là 9,7 × 10⁻⁸ s⁻¹. Mạch che chở chữ C của nó với hệ số bao nhiêu, và một mạch kép che chở ít nhất với hệ số bao nhiêu?
:::

## Hãy so sánh {#sec:dmg-tubes-compare}

::: figure fig:dmg-data-cold-warm {fig=b3-05-data-cold-and-warm width=1}
Hai cái ống nóng và đường thẳng đi qua chúng. Điểm rỗng ở 25 °C là giá trị mà bài báo tính từ nhiều ống. Mỗi nấc của thang bên trái là mười lần.
:::

*Bước 1.* 30 giờ và 36 ngày. Trong một tuần, chỉ ống nóng cho thấy một thay đổi rõ ràng.

*Bước 2.* $\ln(6{,}5 \times 10^{-6}/2{,}2 \times 10^{-7}) = 3{,}39$, và ngoặc bằng $\qty{2.73e-4}{K^{-1}}$. Vậy $E_\mathrm{a} = \qty{103}{kJ/mol}$. Bài báo cho $\Delta H^\ddagger = \qty{98}{kJ/mol}$ từ nhiều ống. Năng lượng hoạt hoá lớn hơn giá trị này một lượng $RT$, khoảng 3 kJ/mol (@law:pas-link-to-arrhenius). Hai điểm đã đến gần nó trong vòng 2 kJ/mol.

*Bước 3.* $1{,}3 \times 10^{-10}\ \text{s}^{-1}$. Bài báo có $1{,}6 \times 10^{-10}$.

*Bước 4.* 170 năm theo con số của bạn, và 137 năm theo con số của bài báo.

*Bước 5.* Nó xê dịch 10 đến 12 phần trăm, và theo chiều ngược lại. Nếu ống nóng quá nhanh 5 phần trăm thì đường thẳng dốc hơn và đầu lạnh nằm thấp hơn. Vậy một đường thẳng dài làm cho một sai sót nhỏ lớn lên.

*Bước 6.* Mạch đơn che chở chữ C của nó với hệ số 2,3. Với mạch kép, bài báo nói hơn một trăm, so với mạch đơn.

## Các con số này không làm được gì {#sec:dmg-tubes-limits}

*Một đường thẳng là một lời hứa.* Người ta đo giữa 90 và 130 °C mà nói về 25 °C. Điều đó chỉ đúng nếu ở cả hai đầu đều dùng cùng một ngọn đèo. Các bài báo khác tìm được những độ dốc khác, từ 12 đến 29 kcal/mol [@lewis2016]. Với độ dốc nhỏ nhất trong số đó, ống lạnh sẽ chạy nhanh hơn khoảng ba mươi lần. Đó là lí do các tác giả dùng nhiều ống như thế.

*Một base không phải là một tế bào.* C tự do trong nước sạch là trường hợp đơn giản nhất. Trong tế bào có các muối, các protein, và có khâu sửa chữa.

*Không bảng nào được chép lại.* Bài báo không có giấy phép mở. Vì vậy trang này cho vài con số riêng lẻ và chỉ bạn đến bài báo để xem phần còn lại.
