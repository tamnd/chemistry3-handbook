---
title: Những áp suất của Morse
source: content/P3-chemical-thermodynamics/11-salt-on-the-road/09-the-pressures-of-morse.md
source_hash: 6e20f3e3
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cây bút chì và một máy tính bỏ túi có $\ln$. Các áp suất lấy từ cuốn sách mà Harmon Northrop Morse xuất bản năm 1914 [@morse1914]. Chưa có người nào làm bài này.

## Câu hỏi

Có ba công thức để tính áp suất thẩm thấu. Công thức thứ nhất lấy số mol trong một lít *dung dịch*, công thức thứ hai lấy số mol trong một kilôgam *nước*, và công thức thứ ba lấy điểm đông đặc. Bạn tin được công thức nào, và đến nồng độ nào?

Trước khi bắt đầu, hãy viết ra điều bạn đoán. Với 1 mol đường trong 1 kg nước ở 25 °C, công thức $cRT$ sai khoảng ______ phần trăm.

::: lab lab:osm-morse (Ba mươi nồng độ và ba công thức) {kind=data data=P3/morse-1914 materials=none}

@fig:osm-lab-morse là một trang từ bảng của ông, cho ba trong mười hai nhiệt độ. Ở 80 °C, ông chỉ có giá trị cho ba dung dịch đặc nhất.

::: figure fig:osm-lab-morse {fig=p3-11-lab-morse-page width=1}
Áp suất thẩm thấu của đường mía, tính bằng atm. Cột thứ nhất là số mol đường trong 1 kg nước. Cột thứ hai là thể tích của dung dịch ứng với 1 kg nước ở 0 °C. Cột thứ ba là độ hạ điểm đông đặc. Dữ liệu: [@morse1914].
:::

**Việc của bạn.**

1. Tính $c$ cho 0,1; 0,5 và 1,0 mol/kg từ các thể tích ở cột thứ hai.
2. Tính $\Pi = cRT$ bằng atm cho ba nồng độ này ở 0 và 25 °C. Dùng $R = 0{,}08206$ L atm/(mol K).
3. Tính công thức thứ hai, $\Pi = b\,RT$, với $b$ ở chỗ của $c$. Nó coi 1 kg nước như thể đó là 1 L dung dịch.
4. Tính công thức thứ ba từ các điểm đông đặc. Khi độ hạ nhỏ, $-\ln a_\mathrm{w} = 0{,}00969\,\Delta T/\mathrm{K}$, và $\Pi = -\frac{RT}{V_\mathrm{m}}\ln a_\mathrm{w}$ với $V_\mathrm{m} = 0{,}01807$ L/mol.
5. Chia mỗi giá trị đo được cho $bRT$. Làm việc này cho 0,8; 0,9 và 1,0 mol/kg ở cả ba nhiệt độ. Chuyện gì xảy ra ở 80 °C?

:::

## So sánh

- **Bước 1.** 0,0980; 0,4533 và 0,8287 mol/L.
- **Bước 2 và 3.** Bảng này có mọi giá trị, tính bằng atm.

| $b$, mol/kg | 0,1 | 0,5 | 1,0 |
| --- | --- | --- | --- |
| 0 °C: $cRT$ | 2,20 | 10,16 | 18,57 |
| 0 °C: $bRT$ | 2,24 | 11,21 | 22,41 |
| 0 °C: từ nước đá | 2,34 | 11,8 | 24,8 |
| 0 °C: đo được | 2,462 | 11,895 | 24,826 |
| 25 °C: $cRT$ | 2,40 | 11,09 | 20,27 |
| 25 °C: $bRT$ | 2,45 | 12,23 | 24,47 |
| 25 °C: từ nước đá | 2,56 | 12,9 | 27,1 |
| 25 °C: đo được | 2,634 | 12,943 | 27,053 |

- **Bước 4.** Ở 0,5 và 1,0 mol/kg, các hàng "từ nước đá" chỉ lệch 1 phần trăm so với số đo. Ở 0,1 mol/kg, chúng thấp hơn 3 đến 5 phần trăm.
- **Bước 5.** Các tỉ số:

| $b$, mol/kg | 0,8 | 0,9 | 1,0 |
| --- | --- | --- | --- |
| 0 °C | 1,086 | 1,096 | 1,108 |
| 25 °C | 1,086 | 1,096 | 1,106 |
| 80 °C | 0,995 | 0,994 | 0,994 |

Công thức với $c$ là tệ nhất, mà lại là công thức có trong hầu hết các sách. Công thức với $b$ tốt hơn, nhờ may nhiều hơn là nhờ lí lẽ: nó bỏ sót một phép hiệu chỉnh và tình cờ được bù bằng một phép khác. Còn điểm đông đặc thì chẳng cần quy tắc nào cho dung dịch loãng cả.

Vì sao 0,1 mol/kg không khớp với nước đá? Độ hạ 0,195 K rất khó đọc, và chỉ một phần trăm kelvin đã là 5 phần trăm. Áp suất ở 0 °C cũng đáng ngờ. Morse để riêng con số này trong ngoặc, vì nó không hợp với các số khác [@morse1914]. Vậy khoảng chênh không cho bạn biết bên nào sai.

Điều bất ngờ nằm ở bảng thứ ba. Từ 0 đến 25 °C, tỉ số giữ nguyên. Vậy áp suất tăng theo $T$ như áp suất của một chất khí, và Morse nói điều này trong sách của ông. Sau đó tỉ số giảm, và ở 80 °C, cả ba nồng độ có tỉ số gần bằng 1. Ông nghĩ rằng đường giữ nước trong một hydrate, và hydrate này tan rã khi ấm lên [@morse1914]. Nói theo cách của chúng ta: ở 80 °C, các phép hiệu chỉnh bù trừ nhau. Chúng tôi không biết các bình đo có góp phần vào chuyện đó hay không.

## Thay đổi một điều

- Tính $cRT$ cho 1,0 mol/kg ở 80 °C. Nó lệch bao nhiêu phần trăm so với giá trị đo được 28,818 atm?
- Có người đọc "0,8287 mol trong một lít" rồi trộn 283,7 g đường với 1 L nước. Đó là nồng độ molan nào, và áp suất cao hơn hay thấp hơn mức mong muốn?

Các câu trả lời là: $cRT$ bằng 24,0 atm, thấp hơn 17 phần trăm. Hỗn hợp kia có 0,829 mol/kg chứ không phải 1,0, nên áp suất của nó thấp hơn khoảng một phần năm, gần 22 atm ở 25 °C.
