---
title: Tóm tắt
source: content/B1-biochemistry/09-inhibitors/summary.md
source_hash: cb5e74c0
translator: agent:vi-2026-12
reviewed_by: ""
---

Chất ức chế làm chậm một enzyme bằng cách ngồi xuống nó. Nó ngồi ở đâu và có rời đi hay không, hai điều ấy quyết định bạn thấy gì trong ống (@fig:inh-summary).

::: figure fig:inh-summary {fig=b1-09-summary-brakes width=1}
Cả chương trên một tấm thẻ: ba loại phanh, đường cong của mỗi loại, và phép thử phân biệt nó với các loại kia.
:::

- *Chất ức chế.* Nó làm enzyme chậm đi bằng cách gắn vào enzyme, và ta chỉ thấy nó trong một phép so sánh (@def:inh-inhibitor, @sec:inh-what-not).
- *Cùng một chỗ.* $K_\mathrm{M}$ biểu kiến lớn lên và tốc độ cao nhất ở nguyên. Nhiều cơ chất đẩy cái phanh ra (@der:inh-same-seat, @fig:inh-more-wins).
- *Hằng số.* Ở $[\mathrm{I}] = K_\mathrm{I}$, bạn cần gấp đôi cơ chất để có cùng một tốc độ, như @eq:inh-apparent-km nói.
- *Một chỗ khác.* Tốc độ cao nhất giảm và thêm cơ chất không giúp gì, như @eq:inh-other-seat nói.
- *Cả hai đầu.* Muốn phân biệt hai loại, hãy đo khi ít cơ chất và khi nhiều cơ chất (@ex:inh-two-kinds).
- *Sản phẩm là những cái phanh.* Chúng có hình dạng của một phần cơ chất, và ở invertase, chúng ngồi vào chỗ của cơ chất (@fig:inh-runs, @lab:inh-two-products).
- *Khớp không phải là nhân chứng.* Các lần đo trọn vẹn của năm 1913 khớp với cả hai định luật. Những ống có thêm sản phẩm mới quyết định (@sec:inh-lab-compare).
- *Một liên kết ở lại.* Tốc độ giảm theo thời gian, và rửa không đem nó trở lại (@def:inh-irreversible, @fig:inh-lost).
- *Aspirin* trao nhóm acetyl của nó cho một serine, và mảnh nhỏ này chắn một cái kênh (@fig:inh-acetyl, @fig:inh-door).
- *Enzyme mới.* Sau một liên kết ở lại, tác dụng chấm dứt khi enzyme mới đã được làm ra (@ex:inh-new-cells).
- *Bản sao của cái đỉnh.* Nhiều vị khách ngồi chắc trông giống giai đoạn mới xong một nửa của phản ứng (@sec:inh-hold-best).
- *Chắc hơn mười lần* là 5,7 kJ/mol ở 25 °C, bằng khoảng một chỗ tiếp xúc tốt (@fig:inh-tight).

Đây là lịch sử và hoá học. Những câu hỏi về thuốc là để hỏi bác sĩ hoặc dược sĩ.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi nào |
| ------------------------ | ------------ | ------------------------------ |
| $K_\mathrm{M,app} = K_\mathrm{M}(1 + [\mathrm{I}]/K_\mathrm{I})$ | @eq:inh-apparent-km | enzyme giữ S hoặc I, không bao giờ cả hai; I nhiều hơn enzyme rất nhiều |
| $r = r_\mathrm{max}[\mathrm{S}]/([\mathrm{S}] + K_\mathrm{M,app})$ | @eq:inh-same-seat | như trên, lúc bắt đầu lần đo |
| $r_\mathrm{max}$ thành $r_\mathrm{max}/(1 + [\mathrm{I}]/K_\mathrm{I})$ | @eq:inh-other-seat | cái phanh ngồi dễ như nhau trên enzyme đầy và trống, và các enzyme ấy không làm việc |
| thời gian của cả một lần đo | @eq:inh-integrated-other | các sản phẩm làm phanh từ một chỗ khác, và enzyme không chết dần |
| phần còn làm việc $= \mathrm{e}^{-kt}$ | @ex:inh-for-good | chất ức chế nhiều hơn enzyme rất nhiều, không có cơ chất cản đường |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $a$ | cái phanh của các sản phẩm, L/mmol | @sec:inh-lab-start |
| $e$ | phần các enzyme không mang gì, từ 0 đến 1 | @der:inh-same-seat |
| $[\mathrm{I}]$ | nồng độ của chất ức chế, mmol/L | @def:inh-competitive |
| $k$ | hằng số tốc độ của việc mất enzyme, 1/min | @ex:inh-for-good |
| $K_\mathrm{I}$ | hằng số ức chế, mmol/L | @def:inh-competitive |
| $K_\mathrm{M}$, $K_\mathrm{M,app}$ | hằng số Michaelis khi không có và khi có phanh, mmol/L | @eq:inh-apparent-km |
| $P$ | sản phẩm đã sinh ra, mmol/L | @sec:inh-lab-start |
| $r$, $r_\mathrm{max}$ | tốc độ và tốc độ cao nhất, mmol/(L min) | @eq:inh-same-seat |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Bạn cần ba ống nào trước khi được phép nói rằng một chất là chất ức chế? (@sec:products-are-brakes)
2. Cơ chất thừa ra rất xa làm gì với một cái phanh ngồi cùng chỗ, và vì sao? (@sec:the-same-seat)
3. Trong hai con số của định luật, con số nào thay đổi khi cái phanh có chỗ riêng? (@sec:another-seat)
4. Về sau nhóm acetyl của aspirin nằm ở đâu, và ở đó nó chặn điều gì? (@sec:a-bond-that-stays)
5. Làm sao một tác dụng có thể kéo dài hơn phân tử đã gây ra nó? (@sec:a-bond-that-stays)
6. Vì sao một cái phanh tốt thường trông giống một thứ mới làm xong một nửa? (@sec:look-like-the-top)
