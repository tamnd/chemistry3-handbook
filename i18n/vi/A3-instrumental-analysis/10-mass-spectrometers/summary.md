---
title: Tóm tắt
source: content/A3-instrumental-analysis/10-mass-spectrometers/summary.md
source_hash: 8a20892e
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy đo phổ khối lượng không cân gì cả. Nó cho các ion chạy qua một căn phòng trống, rồi nói ion nào đã đến và đến lúc nào. @fig:msp-summary-which-proves-what cho biết mỗi câu trả lời của nó đáng giá bao nhiêu.

::: figure fig:msp-summary-which-proves-what {fig=a3-10-summary-which-proves-what width=1}
Một thời gian, một khối lượng, một khối lượng chính xác và một cặp khối lượng nói được điều gì, và chất nào khác vẫn còn có thể đứng sau con số ấy.
:::

- *Năm cái hộp:* nguồn tạo ra ion, mẫu đi vào ở dạng khí hoặc dạng giọt, bộ phân tích lựa chọn, đầu dò đếm, và một danh sách được in ra (@def:msp-mass-spectrometer).
- *Trống* nghĩa là trên đường đi, ion không gặp gì cả. Ở $10^{-3}$ Pa, quãng đường tự do trung bình là 5,8 m (@def:msp-vacuum và @sec:msp-how-empty).
- *Hai loại nguồn:* một electron bay nhanh đánh bật một electron ra khỏi một phân tử khí (@def:msp-electron-ionization), và các giọt mang điện khô dần cho đến khi còn lại các ion (@def:msp-electrospray).
- *Bốn thanh* chỉ cho một loại đi qua. Một điện áp không đổi và một điện áp dao động tăng cùng nhau, và ion nằm ngay dưới cái đỉnh thì đi lọt (@def:msp-quadrupole và @law:msp-quadrupole-tip).
- *Một cuộc đua:* một cú đẩy, một chiều dài, và thời gian tỉ lệ với căn bậc hai của khối lượng (@law:msp-flight). Sau cú đẩy 20 000 V, caffeine cần 7,110 µs cho một mét.
- *Độ phân giải* cho biết hai ngọn đồi được phép gần nhau đến đâu. Vị trí thì chính xác hơn bề rộng rất nhiều, nhưng chỉ khi bên dưới ngọn đồi có đúng một ion (@sec:msp-place-and-width).
- *Khối lượng chính xác cho một công thức và không cho cái tên nào.* Glucose và fructose có cùng một khối lượng (@sec:msp-same-mass).
- *Một cặp khối lượng* đặt cho ion câu hỏi thứ hai. Tín hiệu nhỏ đi, còn nền nhỏ đi nhiều hơn hẳn (@sec:msp-pair).
- *Người anh em sinh đôi mang nguyên tử nặng* chịu những mất mát giống hệt chất cần đo. Tỉ số với nó vẫn đúng khi mẫu nuốt mất một nửa tín hiệu (@sec:msp-twin).

## Các công thức

| Công thức | Ý nghĩa | Ở đâu |
| ----------------------------- | ------------------------------------------ | ---------------- |
| $\ell \propto 1/p$ | quãng đường tự do trung bình và áp suất, 58 nm ở $10^5$ Pa | @eq:msp-mean-way |
| $(M + z \times 1{,}0073)/z$ | vị trí của một phân tử mang $z$ proton | @eq:msp-protonated |
| $a/q = 2U/V$ | tỉ số của hai điện áp; cái đỉnh có $q = 0{,}706$ và $a = 0{,}237$ | @eq:msp-a-and-q |
| $t = L\sqrt{m/2zeU}$ | thời gian của một chuyến bay | @law:msp-flight |
| $\sqrt{m/z} = k(t - t_0)$ | thang đo từ hai ion đã biết | @eq:msp-clock |
| $R = (m/z)/\Delta(m/z) = t/2\Delta t$ | độ phân giải, từ bề rộng hoặc từ thời gian | @eq:msp-resolution |

## Năm câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này sau một ngày. Mục trong ngoặc có câu trả lời.

1. Vì sao cái ống phải trống, còn cái kim phun thì không? (@sec:msp-how-empty)
2. Chuyện gì xảy ra với một ion hơi quá nhẹ đối với các thanh, và với một ion hơi quá nặng? (@sec:msp-rods)
3. Một ion ở 780 bay qua ống. Nó cần thời gian gấp mấy lần caffeine ở 195? (@sec:msp-one-push)
4. Một ngọn đồi ở 180,0634 cho một công thức. Vì sao nó không cho một cái tên? (@sec:msp-same-mass)
5. Mẫu nuốt mất một nửa tín hiệu. Làm thế nào bạn vẫn có con số đúng? (@sec:msp-twin)
