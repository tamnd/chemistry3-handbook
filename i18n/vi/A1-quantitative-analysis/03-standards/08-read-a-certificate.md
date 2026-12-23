---
title: Đọc một giấy chứng nhận
source: content/A1-quantitative-analysis/03-standards/08-read-a-certificate.md
source_hash: 176cdbbb
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai muối, hai tờ giấy {#sec:std-papers-question}

Bạn có một cây bút chì, một máy tính bỏ túi và hai giấy chứng nhận của NIST. Bạn không chạm vào chất nào cả. Một câu hỏi dẫn đường cho bạn: *khi tôi cân một trong hai muối này, cái gì giới hạn kết quả của tôi, muối hay cái cân?*

::: lab lab:std-read-a-certificate (Đọc một giấy chứng nhận) {kind=data data=srm-certificates}

Đây là một phần của những gì hai tờ giấy nói [@srm84l; @srm136f].

| | SRM 84L | SRM 136f |
| --- | --- | --- |
| Muối | potassium hydrogen phthalate | potassium dichromate |
| Giá trị được chứng nhận | 99,9934 % | 99,9954 % |
| Độ không đảm bảo đo mở rộng | 0,0076 % | 0,0044 % |
| Hệ số $k$ | 2,04 | 2,00 |
| Phần mẫu | hơn 300 mg | từ 250 mg trở lên |
| Cách sấy | nghiền, 2 giờ ở 120 °C | 2 giờ ở 110 °C |
| Ngày cấp | 5 tháng 2 năm 2024 | 23 tháng 1 năm 2023 |
| Có giá trị đến | 1 tháng 4 năm 2029 | 1 tháng 2 năm 2028 |

Muối thứ hai độc và có thể gây ung thư [@pubchem2026]. Ở đây bạn chỉ gặp nó dưới dạng những con số.

1. *Chia hệ số trở lại.* Tính độ không đảm bảo đo chuẩn của mỗi giá trị, theo phần trăm và theo miligam cho một gam muối.
2. *Phần mẫu nhỏ nhất.* Bạn cân phần nhỏ nhất mà mỗi tờ giấy cho phép, trên một cái cân có độ không đảm bảo đo chuẩn 0,15 mg cho một lần cân lấy hiệu. Độ không đảm bảo đo tương đối của khối lượng lớn bao nhiêu? Nó lớn gấp mấy lần của muối?
3. *Ai thắng?* Gộp hai độ không đảm bảo đo ấy lại cho mỗi muối. Nếu muối hoàn hảo thì kết quả sẽ tốt hơn bao nhiêu?
4. *Lật ngược lại.* Từ khối lượng nào trở đi thì cái cân tốt bằng muối? Bạn có cân nhiều đến thế cho một lần chuẩn độ không?
5. *Tờ lịch.* Hôm nay là ngày trên tờ lịch của bạn. Tờ nào trong hai tờ giấy còn lên tiếng?
6. *Một dòng bị thiếu.* Một người bạn chép cột thứ nhất của bảng vào vở và bỏ sót một dòng. Với muối này, base nào trông cũng mạnh hơn thực tế, nhiều nhất là 0,05 phần trăm. Đó là dòng nào?

:::

## So sánh {#sec:std-papers-compare}

**Hệ số.** 0,0037 phần trăm với phthalate và 0,0022 phần trăm với dichromate. Trong một gam muối, đó là 0,037 mg và 0,022 mg. Không cái cân nào hiện đến 0,1 mg lại thấy được điều này.

**Phần mẫu nhỏ nhất.** Với 300 mg, khối lượng còn ngờ 0,050 phần trăm, gấp 13 lần của muối. Với 250 mg là 0,060 phần trăm, gấp 27 lần.

**Ai thắng?** Với phthalate là $\sqrt{0{,}050^2 + 0{,}0037^2} = 0{,}0501$ phần trăm, còn nếu muối hoàn hảo thì là 0,0500. Với dichromate thì không phân biệt được hai con số. Vậy cái cân giới hạn kết quả, còn muối thì không. Một chất chuẩn nên như thế: một thứ mà bạn có thể quên đi sau khi đã đọc tờ giấy của nó.

**Lật ngược lại.** Với phthalate là $0{,}15 \text{ mg}/0{,}000037 = 4{,}0$ g, và với dichromate là 6,8 g. Không ai cân nhiều đến thế cho một lần chuẩn độ 25 mL. Nhưng còn một cách khác. Có thể hoà tan 5 g trong một kilôgam nước đã cân rồi lấy ra từng phần có cân. Khi đó một lần cân lớn dùng được cho mười lần chuẩn độ.

**Tờ lịch.** Chúng tôi viết dòng này vào tháng 12 năm 2026, và cả hai tờ đều còn lên tiếng. Khi bạn đọc nó, một hoặc cả hai có thể đã im lặng.

**Dòng bị thiếu.** Cách sấy, với chữ *nghiền*. Những tinh thể đã sấy mà không nghiền cho 99,94 đến 99,99 phần trăm, vậy ít hơn giá trị ghi trên giấy, nhiều nhất là 0,05 phần trăm. Phần muối có ít acid hơn thì cần ít base hơn, và ai không biết điều đó thì tưởng rằng base mạnh.

## Thay đổi một điều {#sec:std-papers-change}

Hãy đưa sodium chloride của SRM 919b vào bảng: 99,835 phần trăm, độ không đảm bảo đo mở rộng 0,020 phần trăm với hệ số 2, và phần mẫu từ 170 mg trở lên [@srm919b]. Hãy làm lại các câu 1 đến 4. Phần mẫu nhỏ nhất của muối này là nhẹ nhất trong ba muối, và độ không đảm bảo đo của nó là lớn nhất. Bây giờ ai giới hạn kết quả, và gấp mấy lần?
