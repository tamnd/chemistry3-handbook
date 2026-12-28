---
title: Tóm tắt
source: content/E3-food-chemistry/06-enzymes-at-work/summary.md
source_hash: 3a6c8472
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã bắt đầu với một quả táo nâu và một bát nước đáng lẽ phải thành thạch. Bây giờ bạn biết rằng cả hai là cùng một câu chuyện: một cánh cửa đã mở, và một enzyme đã tìm thấy cơ chất của nó.

::: figure fig:cut-summary {fig=e3-06-summary-enzymes width=1}
Cả chương trong một hình. Con dao mở các căn phòng, và enzyme làm việc. Bốn cách chặn nó hoặc làm nó chậm lại. Ở bên phải là cuộc đua giữa tốc độ và sự mất đi, với ngọn đồi của nó.
:::

- *Ba bên.* Một enzyme, một phenol và oxygen phải gặp nhau. Trong quả còn nguyên, các bức vách giữ chúng xa nhau, chứ không phải vì thiếu không khí (@def:cut-enzymatic-browning).
- *Hai phần.* Enzyme làm ra o-quinone nhờ đồng và oxygen. Rồi từ chúng, màu nâu tự làm ra mình (@sec:cut-pigment).
- *Bằng chứng.* Khoai tây có một gen đã đổi thì hoạt tính thấp hơn đến 69 phần trăm và màu nâu ít hơn đến 73 phần trăm, trong cùng không khí ấy (@sec:cut-the-test).
- *Bốn cách làm chậm.* Lấy đi oxygen, tốc độ, proton ở đúng chỗ hoặc hình dạng. Chỉ cách cuối cùng là mãi mãi (@sec:cut-heat).
- *Vitamin C cho thêm thời gian.* Nó đưa các quinone trở lại và bị dùng hết. Thời gian tỉ lệ với lượng của nó (@ex:cut-ascorbic).
- *Âm ấm có thể đánh thức enzyme.* Nước táo ở 45 đến 55 °C có hoạt tính cao hơn nước táo tươi (@sec:cut-heat).
- *Món thạch.* Bromelain cắt các chuỗi gelatin nhanh hơn chúng quấn được các nút. Trong hộp, enzyme không còn hình dạng (@sec:cut-tin).
- *Thứ tự là quan trọng.* Nhiệt chấm dứt một enzyme và không làm lại được việc nó đã làm (@sec:cut-order).
- *Phô mai.* Một nhát cắt trong kappa-casein làm ra sữa đông. Nhiều nhát cắt chậm làm ra phô mai chín (@sec:cut-ripening).
- *Nhiệt độ tốt nhất là một cuộc đua.* Nó tuỳ vào thời gian của phép thử. Ở đỉnh, phần enzyme còn lại là $\mathrm{e}^{-E_\mathrm{a}/E_\mathrm{d}}$ (@der:cut-optimum). Một số enzyme có cái đỉnh mà cuộc đua không giải thích được (@sec:cut-model-breaks).

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $A = A_0\,\mathrm{e}^{-E_\mathrm{a}/(RT)}\,\mathrm{e}^{-k_\mathrm{d}t}$ | @law:cut-race | sự mất đi có bậc một và không quay lại được, và có đủ cơ chất |
| $k_\mathrm{d}(T_\mathrm{opt})\,t = E_\mathrm{a}/E_\mathrm{d}$ | @der:cut-optimum | như trên, và hoạt tính được đọc ở cuối thời gian $t$ |
| $k_\mathrm{d} = \ln 2/t_{1/2}$ | @ex:cut-bromelain | sự mất đi có bậc một |
| $t_\text{còn trắng} = c_\text{vitamin C}/v$ | @ex:cut-ascorbic | enzyme giữ nguyên tốc độ, và vitamin C chỉ dùng cho quinone |

## Hay sai ở đâu, và điều gì giúp bạn

| Hay sai ở đâu | Điều giúp bạn |
| ------------------------------ | -------------------------------------------- |
| Nêu nhiệt độ tốt nhất mà không kèm thời gian | Luôn viết thời gian của phép thử ở phía sau |
| Đặt °C vào phương trình Arrhenius | Đổi sang kelvin trước |
| Lẫn lộn $E_\mathrm{a}$ và $E_\mathrm{d}$ | Số lớn hơn thuộc về sự mất đi |
| Thấy "chưa có màu" thì cho là "enzyme đang nghỉ" | Vitamin C che việc làm của enzyme đi. Hãy hỏi cái gì đang bị dùng hết |
| Nói rằng nhiệt đưa màu nâu hay nhát cắt trở lại | Nó chấm dứt enzyme. Sản phẩm thì ở lại |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $A$, $A_0$ | hoạt tính sau thời gian $t$, và hằng số đứng trước nó, cùng đơn vị | @sec:cut-hill |
| $E_\mathrm{a}$ | năng lượng hoạt hoá của phản ứng, J/mol hoặc kJ/mol | @sec:cut-hill |
| $E_\mathrm{d}$ | năng lượng hoạt hoá của sự mất đi, J/mol hoặc kJ/mol | @sec:cut-hill |
| $k_\mathrm{d}$, $k_0$ | hằng số tốc độ của sự mất đi, và hằng số đứng trước nó, mỗi phút | @sec:cut-hill |
| $t_{1/2}$ | chu kì bán huỷ của enzyme, min hoặc h | @ex:cut-bromelain |
| $T_\mathrm{opt}$ | nhiệt độ ở đỉnh đồi, K | @der:cut-optimum |
| $v$ | tốc độ làm ra quinone hoặc sản phẩm, mmol/(L min) | @ex:cut-ascorbic |
| $x$ | $k_\mathrm{d}t$, không có đơn vị | @exr:cut-top-of-the-product |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời sau một ngày nữa. Câu nào không nhớ ra thì đến mục ghi trong ngoặc.

1. Ba bên nào làm quả táo hoá nâu, và cái gì giữ chúng xa nhau? (@sec:cut-rooms)
2. Vitamin C làm gì, và không làm gì? (@sec:cut-vitamin-c)
3. Vì sao dứa hộp đông với gelatin? (@sec:cut-tin)
4. Vì sao việc làm âm ấm có thể khiến nước quả nâu hơn? (@sec:cut-heat)
5. Vì sao một nhát cắt làm sữa chắc lại, còn nhiều nhát cắt làm phô mai mềm đi? (@sec:cut-one-bond, @sec:cut-ripening)
6. Trong phép thử mười phút, một enzyme tốt nhất ở 68 °C. Trong một giờ thì nó tốt nhất ở đâu, cao hơn hay thấp hơn? Vì sao? (@sec:cut-moving-top)
