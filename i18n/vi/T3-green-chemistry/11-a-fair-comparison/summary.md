---
title: Tóm tắt
source: content/T3-green-chemistry/11-a-fair-comparison/summary.md
source_hash: e2e4490a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy che nửa bên phải của @fig:fpr-summary. Bạn hỏi gì ở mỗi cánh cửa trong năm cánh cửa, trước khi tin rằng A tốt hơn B?

::: figure fig:fpr-summary {fig=t3-11-summary-ask-the-comparison width=1}
Năm cánh cửa mà qua đó người ta có thể dắt một cuộc so sánh sang phía bên kia, và câu nói còn lại ở cuối.
:::

- *Trước hết là công việc.* Hãy đặt một tháng đi chợ bên cạnh một tháng đi chợ, chứ không phải một chiếc túi bên cạnh một chiếc túi (@sec:fpr-fair-unit).
- *Một thứ bền bắt đầu bằng một món nợ.* Mỗi lần dùng trả lại hiệu $I_1 - I_\mathrm{w}$ (@thm:fpr-break-even-uses).
- *Chỗ hoà có thể chạy mất.* Khi việc rửa đến gần mức của thứ dùng một lần, một thay đổi nhỏ làm chỗ hoà dời đi rất xa (@eq:fpr-runs).
- *Bốn con số, bốn câu hỏi.* 131, 173, 327 và 393 lần dùng đến từ một báo cáo, và số nào cũng đúng (@ex:fpr-one-report-four-numbers).
- *Chỗ hoà phải nằm gọn trong một đời.* Một chiếc túi rách trước chỗ hoà của nó thì không bao giờ đi trước (@sec:fpr-fits).
- *Gánh nặng chung cần một quy tắc.* Theo khối lượng, theo tiền hay theo mol: 1,16; 0,89 hoặc 0,62 kWh cho cùng một kilôgam chlorine (@def:fpr-allocation, @ex:fpr-salt-and-current).
- *Một đường ranh giới lớn hơn có thể giúp bạn khỏi phải cắt.* Khi ấy phải nói nếu không có nó thì cái gì đã làm công việc thứ hai (@rem:fpr-larger-line).
- *Hai ngọn đồi đè lên nhau.* Ở tỉ số 1,1 và độ rộng 0,30, bên lớn hơn chỉ lớn hơn ở 59 trong 100 lần rút (@ex:fpr-how-sure).
- *Những gì cả hai có chung thì không tính.* Hãy so sánh bên trong một bảng cân đối, và hiệu sẽ chắc hơn từng con số (@sec:fpr-in-common).
- *Sáu dòng trên một tấm thẻ.* Đơn vị, ranh giới, cách chia, dữ liệu, năm, bên trả tiền. Có bên trả tiền là một lí do để đọc (@sec:fpr-six-lines, @sec:fpr-sponsor).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $n^* = \dfrac{I_0}{I_1 - I_\mathrm{w}}$ | @eq:fpr-tie | mỗi lần dùng, cả hai thứ làm cùng một công việc, lần nào cũng tốn như lần trước, và $I_1 > I_\mathrm{w}$ |
| $\dfrac{\Delta n^*}{n^*} \approx \dfrac{\Delta I_\mathrm{w}}{I_1 - I_\mathrm{w}}$ | @eq:fpr-runs | thay đổi của việc rửa là nhỏ so với $I_1 - I_\mathrm{w}$ |
| $x_i = \dfrac{w_i}{\sum_j w_j}$ | @eq:fpr-share | mọi sản phẩm có trọng số cùng một loại, và không trọng số nào âm |

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Vải bông tốt hơn, nó tự nhiên mà." | Tuỳ số lần dùng (@mis:fpr-cotton). |
| "Lon có con số nhỏ nhất." | Cho một lon. Còn cho một lít? (@sec:fpr-what-came-out) |
| "Nó hoà sau 30 lần dùng." | Với việc rửa nào? (@sec:fpr-runs-away) |
| "Dấu chân của chlorine của chúng tôi là 0,62 kWh." | Theo mol. Theo khối lượng là 1,16 (@mis:fpr-right-sharing). |
| "3,0 so với 2,6, vậy B thắng." | Ở 63 trong 100 lần rút, nếu cả hai có độ rộng 0,30 (@mis:fpr-difference). |
| "Các hãng đã trả tiền, vậy là sai." | Hãy nhìn câu hỏi mà họ đã đặt (@mis:fpr-sponsor). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $n^*$ | số lần dùng hoà vốn, không có đơn vị | @eq:fpr-tie |
| $I_0$ | tác động của việc làm ra và kết thúc một thứ bền, kg CO₂e | @eq:fpr-tie |
| $I_\mathrm{w}$ | tác động của một lần dùng thứ bền, chẳng hạn một lần rửa, kg CO₂e | @eq:fpr-tie |
| $I_1$ | tác động của một thứ dùng một lần, kg CO₂e | @eq:fpr-tie |
| $B$ | gánh nặng mà nhiều sản phẩm có chung, kg CO₂e hoặc kWh; chỉ trong chương này | @def:fpr-allocation |
| $w_i$ | trọng số của sản phẩm $i$ trong quy tắc: kilôgam, euro hoặc mol | @eq:fpr-share |
| $x_i$ | phần của sản phẩm $i$, không có đơn vị; không phải là phần mol | @eq:fpr-share |

## Sáu câu hỏi cho ngày mai

1. Vì sao một báo cáo có thể in bốn con số cho một chiếc túi mà không có lỗi nào?
2. Khi nào một thứ bền không bao giờ đuổi kịp?
3. Ai thích chia theo khối lượng, và ai thích chia theo tiền?
4. Một đường ranh giới lớn hơn giúp ta khỏi phải làm gì, và nó đòi lại điều gì?
5. Vì sao hai kết quả có những ngọn đồi rộng vẫn có thể có một thứ tự chắc chắn?
6. Một nghiên cứu do bên thắng trả tiền. Bạn đọc năm dòng nào trước dòng thứ sáu?
