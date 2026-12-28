---
title: Tóm tắt
source: content/A3-instrumental-analysis/02-noise/summary.md
source_hash: f6695cfc
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao chữ số cuối run? Vì ánh sáng, dòng điện và hơi ấm đều gồm những hạt, và vì đèn với căn phòng hay đổi ý. @fig:noi-summary hỏi câu duy nhất quan trọng: khi tôi đọc lại, nó có co lại không?

::: figure fig:noi-summary {fig=a3-02-summary-shrinks-or-grows width=1}

Bốn kiểu run, và trung bình của nhiều số đọc làm gì với mỗi kiểu. Đây là hình vẽ.

:::

- *Một số đếm run bằng căn bậc hai của nó.* 100 photon run 10 phần trăm, 10 000 photon run 1 phần trăm. Không đầu dò nào làm tốt hơn được (@law:noi-count).
- *Nhiễu* là thứ thay đổi giữa các lần đo lặp, dù trong mẫu không có gì thay đổi. *Nhiễu hạt* là nhiễu của chính việc đếm (@def:noi-noise).
- *Tỉ số tín hiệu trên nhiễu* là tín hiệu chia cho độ lệch chuẩn của nhiễu (@def:noi-signal-to-noise).
- *Dòng tối* thì trừ đi được, còn độ run của nó thì không (@sec:noi-dark).
- *Một sợi dây ấm* cũng gây nhiễu. Mức nhiễu tuỳ vào nhiệt độ và điện trở, không tuỳ vào vật liệu (@sec:noi-warm-wire).
- *Ba bản ghi có thể phân tán như nhau* mà lại là lông tơ, là sóng và là một đường đi về một phía. Hãy nhìn chúng theo thứ tự thời gian (@sec:noi-three-records).
- *Trung bình của $n$ số đọc* phân tán $s/\sqrt{n}$, nếu các số đọc không biết gì về nhau. Thêm một chữ số thì tốn thời gian gấp một trăm (@law:noi-mean, @sec:noi-price).
- *Sự trôi* không co lại khi đo lặp. Nó lớn lên theo số lần đo, nên có một số lần đọc tốt nhất (@def:noi-drift, @sec:noi-when-to-stop).
- *Một mẫu trắng trước và một mẫu trắng sau* bắt được sự trôi đều. Một chùm sáng thứ hai bắt được cái đèn (@sec:noi-between, @sec:noi-two-beams).
- *Làm trơn không đem lại ánh sáng mới.* Nó mua đường êm ả bằng chiều cao của các pic hẹp (@sec:noi-smooth, @sec:noi-no-new-light).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $s = \sqrt{N}$ | @eq:noi-count | các sự kiện không biết gì về nhau, và nhịp trung bình của chúng không đổi |
| $s_I = \sqrt{2qI\,\Delta f}$ | @eq:noi-shot | các electron của dòng điện đến từng hạt một |
| $s_V = \sqrt{4k_\mathrm{B}TR\,\Delta f}$ | @eq:noi-warm | một điện trở có cùng một nhiệt độ ở mọi chỗ |
| $s_\mathrm{mean} = s/\sqrt{n}$ | @eq:noi-mean | các số đọc không biết gì về nhau |
| $n = (r_\mathrm{goal}/r)^2$ | @eq:noi-scans | như trên, và máy không trôi giữa các lượt quét |
| $n_\mathrm{best} = (2s^2/d^2)^{1/3}$ | @eq:noi-best-n | một mẫu trắng ở đầu, và máy trôi đều |
| $y_\mathrm{sample} - (y_\mathrm{B1} + y_\mathrm{B2})/2$ | @eq:noi-between | máy trôi đều giữa hai mẫu trắng |

## Điều gì hỏng, và điều gì có ích

| Bạn đọc hoặc làm | Cái bẫy | Điều có ích |
| --- | --- | --- |
| "Độ phân tán nhỏ, nên máy ổn định." | mười số đọc nhanh giấu mất sự trôi | vẽ các số đọc của cả một giờ |
| "Tôi đã lấy trung bình của một nghìn số." | máy có đủ thời gian để trôi | trở lại mẫu trắng sau $n_\mathrm{best}$ lần đọc |
| "Đường này trơn, nên tôi tin nó." | cửa sổ đã ăn mất pic | nhìn bản ghi gốc |
| "Càng lâu càng tốt." | còn sót nửa sóng của điện lưới | lấy trọn các sóng, chẳng hạn 100 ms |
| "Tôi đã trừ số đọc tối." | mức tối vẫn run | làm lạnh đầu dò, hoặc thêm ánh sáng |
| "Một trăm số đọc trong một ngày." | cả trăm số có chung một ngày | đo thêm nhiều ngày |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | một số đếm photon, ion hoặc electron | @eq:noi-count |
| $s$ | độ lệch chuẩn của các số đọc đơn lẻ, cùng đơn vị với số đọc | @def:noi-noise |
| $S/N$ | tỉ số tín hiệu trên nhiễu, không có đơn vị; ở đây $N$ *không phải* là một số đếm | @def:noi-signal-to-noise |
| $\Delta f$ | bề rộng của dải được cho qua, Hz | @eq:noi-shot |
| $q$, $k_\mathrm{B}$ | điện tích của một electron, $1{,}602\times 10^{-19}$ C; hằng số Boltzmann, $1{,}381\times 10^{-23}$ J/K | @eq:noi-shot, @eq:noi-warm |
| $n$ | số lần đọc hoặc số lượt quét | @eq:noi-mean |
| $d$ | độ trôi từ số đọc này đến số đọc tiếp theo | @eq:noi-error-of-mean |
| $y_\mathrm{B}$ | số đọc của mẫu trắng | @eq:noi-between |

## Sáu câu hỏi cho ngày mai

Hãy gập sách lại và trả lời sau một ngày. Mục ghi trong ngoặc có câu trả lời.

1. Hai cái mái bằng nhau, một phút, và hai số giọt khác nhau. Mái nào bị đếm sai? (@sec:noi-two-roofs)
2. Muốn biết một lượng ánh sáng chính xác đến 1 phần trăm thì cần bao nhiêu photon? (@sec:noi-root)
3. Bạn đã trừ dòng tối. Còn lại gì? (@sec:noi-dark)
4. Từ $S/N = 3$ lên 30: bạn phải đo lâu gấp mấy lần? (@sec:noi-scans)
5. Vì sao một trăm số đọc có thể tệ hơn một số đọc? (@sec:noi-when-to-stop)
6. Một đường trơn giấu điều gì? (@sec:noi-smooth)
