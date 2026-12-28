---
title: Tóm tắt
source: content/Q2-computational-chemistry/09-balls-and-springs/summary.md
source_hash: "a5accb8a"
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:spr-summary có cả chương trong bốn ô. Hãy che ba ô lại và nói xem trong mỗi ô có gì.

::: figure fig:spr-summary {fig=q2-09-summary-balls-and-springs width=1}
Năng lượng gồm những gì, một bước đi ra sao, mô hình không bao giờ làm gì, và bạn thử một lần chạy như thế nào.
:::

- *Một công thức thay cho các electron.* Một trường lực cho một năng lượng ứng với các vị trí của nguyên tử (@def:spr-force-field). Với butane, nó rẻ hơn một phiếm hàm mật độ khoảng một triệu lần.
- *Một tổng của những đường cong nhỏ.* Lò xo cho các liên kết và các góc, cosin cho các phép xoắn, và một quy tắc cho các cặp ở xa (@law:spr-terms). Một phần của tổng không phải là một tính chất của phân tử (@sec:spr-left).
- *Điều nó không bao giờ làm.* Không liên kết nào đứt, không điện tích nào chuyển chỗ, không loại nguyên tử mới nào đi vào (@sec:spr-no-break).
- *Từng bước một.* Vị trí cho lực, và lực cho vị trí mới. Quy tắc tốt hơn lấy trung bình của lực cũ và lực mới (@law:spr-verlet).
- *Bước.* Bước ngắn đi một nửa thì sai số của năng lượng toàn phần còn một phần tư (@ex:spr-half-the-step). Phỏng đoán đầu tiên là một phần mười của chu kì nhanh nhất (@alg:spr-shortest-wave).
- *Một cái hộp không có vách.* Quanh nó là các bản sao của chính nó, và mỗi quả cầu gặp bản sao gần nhất của mỗi quả khác (@def:spr-periodic).
- *Phép thử.* Cái hộp 108 quả cầu có hai lớp của argon lỏng, nằm xa quá 2 đến 3 % (@sec:spr-beside). Chạy lâu hơn không chữa được điều này.

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| --- | --- | --- |
| $E = \sum k_r(r-r_0)^2 + \ldots$ | @eq:spr-terms | ở gần các hình dạng đã dùng để khớp, với cùng các liên kết |
| $\tfrac12V_1(1+\cos\varphi) + \ldots$ | @eq:spr-twist | dạng anti lấy số không |
| $u = 4\varepsilon_\mathrm{LJ}[(\sigma_\mathrm{LJ}/r)^{12} - (\sigma_\mathrm{LJ}/r)^6]$ | @eq:spr-pair | cặp không có chung liên kết nào, và không nguyên tử nào khác làm nó thay đổi |
| $x_\mathrm{new} = x + v\Delta t + F\Delta t^2/(2m)$ | @eq:spr-verlet | lực thay đổi ít trong một bước |
| $v^2 + (1-\tfrac14h^2)x^2$ giữ nguyên | @eq:spr-kept | một quả cầu trong một thung lũng tròn |
| $\sum\tfrac12mv^2 = \tfrac32(N-1)k_\mathrm{B}T$ | @eq:spr-temperature | cả cái hộp đứng yên |

Những con số nên thuộc lòng. Một liên kết OH đung đưa trong 9 fs, nên bước cho một phân tử có hydrogen phải ngắn hơn 1 fs. Một cái hộp 108 quả cầu có 5778 cặp. Argon có độ sâu 1 kJ/mol và điểm thấp nhất ở 0,39 nm.

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| --- | --- | --- |
| $k_r$, $r_0$ | độ cứng của một liên kết, kJ/(mol pm²), và độ dài khi nghỉ, pm | @eq:spr-terms |
| $k_\theta$, $\theta_0$ | độ cứng của một góc, kJ/(mol độ²), và góc khi nghỉ | @eq:spr-terms |
| $V_1$, $V_2$, $V_3$ | chiều cao của ba cosin, kJ/mol | @eq:spr-twist |
| $\varphi$ | góc xoắn, độ | @eq:spr-twist |
| $\sigma_\mathrm{LJ}$, $\varepsilon_\mathrm{LJ}$ | cỡ, nm, và độ sâu, kJ/mol, của một cặp | @law:spr-pair |
| $\Delta t$ | bước thời gian, ps hoặc fs | @def:spr-time-step |
| $F$ | lực lên một quả cầu, kJ/(mol nm) | @eq:spr-verlet |
| $h$ | bước tính theo đơn vị của lần đung đưa, không có đơn vị | @der:spr-second-order |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Câu nào không nhớ ra thì mở mục ghi trong ngoặc.

1. Những câu hỏi nào còn lại khi các electron đã bị bỏ đi? (@sec:spr-survive)
2. Vì sao bạn không được lấy phép xoắn của trường lực này và các cặp của trường lực khác? (@sec:spr-left)
3. Ở độ dài gấp đôi của một liên kết, một lò xo làm gì, và liên kết làm gì? (@sec:spr-no-break)
4. Vì sao quy tắc đơn giản làm nóng một cái hộp, còn quy tắc của Verlet thì không? (@sec:spr-mean)
5. Bạn chứng tỏ một bước thời gian đủ ngắn bằng cách nào? (@sec:spr-step)
6. Nêu ba lí do vì sao lần chạy với 108 quả cầu không phải là một phép đo argon. (@sec:spr-reasons)
