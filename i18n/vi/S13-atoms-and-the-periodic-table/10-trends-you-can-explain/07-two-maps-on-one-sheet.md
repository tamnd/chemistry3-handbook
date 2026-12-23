---
title: Hai bản đồ trên một tờ giấy
source: content/S13-atoms-and-the-periodic-table/10-trends-you-can-explain/07-two-maps-on-one-sheet.md
source_hash: 24819304
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình nhỏ đã làm ra đồ thị và các tích số. Chưa có ai vẽ tờ giấy này bằng tay.

## Câu hỏi

Nguyên tử nhỏ giữ electron của mình chặt hơn. Trong câu ấy có hai con số, một kích thước và một cái giá. Đó chỉ là một câu nói áng chừng, hay đằng sau nó có một con số? Bạn có 26 nguyên tố để tìm ra.

Trước khi bắt đầu, hãy phác ra điều bạn chờ đợi. Bán kính đi sang bên phải, và giá đi lên trên. Các điểm nằm trên một đường thẳng, trên một đường cong, hay thành một đám mây?

::: lab lab:tre-two-maps (Nhỏ và đắt) {kind=data data=covalent-radii materials=none}

Bài thực hành mất khoảng một giờ. Bạn cần một tờ giấy kẻ ô vuông, một cây bút chì và một máy tính bỏ túi. Các bán kính lấy từ một danh sách năm 2008 [@cordero2008], và giá của electron thứ nhất lấy từ danh sách năm 1958 [@moore1958]. Các nguyên tố là những nguyên tố của các nhóm chính từ lithium đến strontium.

| | Bán kính, pm | Giá | Tích | | Bán kính, pm | Giá | Tích |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Li | 128 | \qty{5.39}{eV} | | S | 105 | \qty{10.4}{eV} | |
| Be | 96 | \qty{9.32}{eV} | | Cl | 102 | \qty{13.0}{eV} | |
| B | 84 | \qty{8.30}{eV} | | Ar | 106 | \qty{15.8}{eV} | |
| C | 76 | \qty{11.3}{eV} | | K | 203 | \qty{4.34}{eV} | |
| N | 71 | \qty{14.5}{eV} | | Ca | 176 | \qty{6.11}{eV} | |
| O | 66 | \qty{13.6}{eV} | | Ga | 122 | \qty{6.00}{eV} | |
| F | 57 | \qty{17.4}{eV} | | Ge | 120 | \qty{7.88}{eV} | |
| Ne | 58 | \qty{21.6}{eV} | | As | 119 | \qty{9.81}{eV} | |
| Na | 166 | \qty{5.14}{eV} | | Se | 120 | \qty{9.75}{eV} | |
| Mg | 141 | \qty{7.65}{eV} | | Br | 120 | \qty{11.8}{eV} | |
| Al | 121 | \qty{5.99}{eV} | | Kr | 116 | \qty{14.0}{eV} | |
| Si | 111 | \qty{8.15}{eV} | | Rb | 220 | \qty{4.18}{eV} | |
| P | 107 | \qty{10.5}{eV} | | Sr | 195 | \qty{5.69}{eV} | |

1. Vẽ hai trục, bán kính từ 0 đến 230 pm và giá từ 0 đến 23 eV. Đặt 26 điểm vào, và viết kí hiệu bên cạnh mỗi điểm.
2. Nhìn hình dạng. Nếu một nguyên tử có bán kính gấp đôi một nguyên tử khác thì giá đã ra sao?
3. Nhân hai con số của mỗi nguyên tố với nhau. Ghi tích vào bảng, làm tròn thành số nguyên.
4. Tính trung bình của 26 tích ấy.
5. Tìm ba nguyên tố có tích nằm xa trung bình nhất. Hãy nghĩ ra một lí do cho một trong ba.

:::

## So sánh

Hãy làm xong tờ giấy của bạn rồi mới nhìn @fig:tre-lab-two-maps.

::: figure fig:tre-lab-two-maps {fig=s13-10-lab-two-maps width=1}
26 nguyên tố. Trên đường cong, bán kính nhân với giá bằng 1040. Ba vòng tròn rỗng nằm xa nó nhất.
:::

- **Hình dạng.** Các điểm đi theo một đường cong, không theo đường thẳng nào. Nó đi xuống nhanh ở bên trái và chậm ở bên phải. Bán kính gấp đôi thì giá còn khoảng một nửa.
- **Con số.** Các tích nằm giữa 690 và 1675, và trung bình của chúng là khoảng 1040. Vậy bạn đoán được cho mọi nguyên tử của các nhóm chính: chia 1040 cho bán kính tính bằng picômét, và bạn có giá của nó tính bằng electronvolt. Với selenium (selen), cách này cho $1040/120 = 8{,}67$, còn số đo là 9,75.
- **Ba nguyên tố xa nhất.** Đó là argon với 1675, krypton với 1624 và bromine với 1416. Cả ba đứng ở cuối một hàng hoặc ngay cạnh cuối hàng, và cả ba quá đắt so với kích thước của mình.
- **Một lí do.** Hãy đi dọc theo hàng 3 từ natri đến argon. Bán kính giảm từ 166 xuống \qty{106}{pm}, tức là giảm 1,57 lần. Giá tăng từ 5,14 lên \qty{15.8}{eV}, tức là tăng 3,07 lần. Vậy giá được lợi từ điện tích cộng đang tăng nhiều hơn kích thước. Tích số leo lên dọc theo mỗi hàng, và ở cuối hàng nó lớn nhất.

Có phải lỗi tại kích thước của argon không? Người ta hầu như không biết nó, như bạn đã thấy ở @sec:tre-a-map-of-sizes. Nhưng thanh sai số của nó chỉ dài 10 pm về mỗi phía. Điều đó có thể làm tích số thay đổi một phần mười, mà argon thì cao hơn đến quá nửa. Vậy là không, lí do phải là một điều khác.

Bạn có chọn lithium hay boron vào nhóm ba nguyên tố của mình không? Tích của chúng là 690 và 697, và như thế là thấp hơn một phần ba. Trung bình chia cho 690 được 1,51, còn 1416 chia cho trung bình được 1,36. Vậy nếu dùng thương số thì lithium ở xa hơn bromine. "Xa nhất" là một từ mà bạn phải định nghĩa trước khi dùng.

## Đổi một thứ

- Chỉ lấy các kim loại trong bảng. Tích số của chúng có giống nhau hơn không?
- Hãy báo trước giá của caesium từ bán kính của nó, \qty{244}{pm}. @fig:tre-price-map cho thấy lời đoán tốt đến đâu.
