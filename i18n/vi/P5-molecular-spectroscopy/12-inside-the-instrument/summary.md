---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/summary.md
source_hash: c564134c
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:ftr-summary-map và che hàng dưới lại. Với mỗi trạm trong bốn trạm: người ngồi ở máy chọn được gì ở đó, và điều ấy làm phổ thay đổi ra sao?

::: figure fig:ftr-summary-map {fig=p5-12-summary-map width=1}
Từ quãng đường của gương đến phổ: quãng đường, sóng, tổng và tỉ số. Dưới mỗi trạm là cái mà bạn chọn ở đó và tác dụng của nó.
:::

- *Một màu, một sóng.* Khi gương di chuyển, ánh sáng của một màu sáng lên rồi tối đi. Số sóng trong mỗi xentimét quãng đường chính là con số gọi là số sóng (@law:ftr-one-colour).
- *Mọi màu, một tổng.* Đầu dò cộng các sóng của mọi màu. Chỉ ở nơi hai đường bằng nhau thì tất cả mới đồng ý, và đó là cú vọt (@law:ftr-sum-of-waves).
- *Vạch mảnh ngân lâu.* Thanh nóng im lặng sau một quãng đường ngắn. Cái còn dao động ở xa cú vọt thuộc về các vạch mảnh (@sec:ftr-where-is-the-gas).
- *Nhân rồi cộng.* Bạn hỏi lần lượt từng màu, bằng một sóng thử. Với một màu không có mặt, các tích triệt tiêu nhau (@law:ftr-back).
- *Mỗi sóng hai số đo.* Cái gì dao động nhanh hơn thì hiện ra ở một chỗ sai (@law:ftr-points-per-wave).
- *Quãng đường mua độ sắc.* Muốn tách hai vạch, hiệu đường đi phải khoảng bằng một chia cho khoảng cách của chúng (@law:ftr-way-and-lines).
- *Lượt quét mua sự yên tĩnh.* Số lượt quét gấp bốn cho một nửa nhiễu, và bề rộng vẫn thế (@law:ftr-root-of-the-scans).
- *Tỉ số.* Nó khử cái đèn, tấm tách chùm và không khí, nhưng chỉ khi chúng như nhau trong cả hai tín hiệu (@sec:ftr-empty).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $I(\delta) = \tfrac12I_0(1+\cos2\pi\tilde\nu\delta)$ | @eq:ftr-one-colour | một màu, một tấm chia đều, hai tấm gương thẳng |
| $I(\delta) = \int S(\tilde\nu)\cos(2\pi\tilde\nu\delta)\,\mathrm d\tilde\nu$ | @eq:ftr-sum | đã bỏ phần không đổi, và đầu dò chưa đầy |
| $S(\tilde\nu) \propto \sum_k I(\delta_k)\cos(2\pi\tilde\nu\delta_k)$ | @eq:ftr-back | các bước bằng nhau, cả hai phía của cú vọt |
| $\tilde\nu_\text{lớn nhất} = 1/(2\Delta\delta)$ | @eq:ftr-points | luôn luôn. Cái gì nằm trên đó thì phải chặn lại |
| $\delta_\text{max} \approx 1/\Delta\tilde\nu$ | @eq:ftr-way | một quy tắc có thừa số giữa khoảng 0,6 và 2 |
| $\text{nhiễu}_N = \text{nhiễu}_1/\sqrt N$ | @eq:ftr-scans | mỗi lượt quét có nhiễu riêng, và không có gì khác thay đổi |

Có hai cặp số đáng thuộc lòng. Một phần tư xentimét quãng đường cho 4 cm⁻¹, đủ cho một chất lỏng. Hai xentimét cho 0,5 cm⁻¹, đủ cho cặp sinh đôi của hydrogen chloride. Lần nào gương cũng chỉ đi một nửa chừng ấy.

## Những chỗ hay hỏng

| Bạn thấy gì | Đó là gì |
| ------------------------------ | ------------------------------------------ |
| các vạch mảnh gần 1600 và 3700 cm⁻¹, hướng lên hoặc hướng xuống | nước của căn phòng, và một chùm sáng trống đã cũ (@sec:ftr-empty) |
| mặt đất không nằm ở 0 | đèn đã thay đổi (@sec:ftr-empty) |
| một đỉnh phẳng | quá nhiều mẫu, hoặc một đầu dò đã đầy (@sec:ftr-full) |
| tai ở bên cạnh một vạch, xuống dưới 0 | tín hiệu bị cắt cụt (@sec:ftr-windows) |
| một dải ở chỗ không thể có dải nào | một bóng ma: quá ít số đo và không có tấm lọc (@sec:ftr-ruler) |
| mọi vạch rộng như nhau | đó là bề rộng của cái máy (@sec:ftr-melts) |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\delta$ | hiệu của hai đường đi, gấp đôi quãng đường của gương, cm | @sec:ftr-meets-itself |
| $\delta_\text{max}$ | giá trị lớn nhất của $\delta$ trong một lượt quét, cm | @eq:ftr-way |
| $\Delta\delta$ | bước từ số đo này đến số đo kế tiếp, cm | @eq:ftr-points |
| $I(\delta)$ | tín hiệu thô | @eq:ftr-one-colour |
| $S(\tilde\nu)$ | độ sáng ở một số sóng | @eq:ftr-sum |
| $\Delta\tilde\nu$ | khoảng cách của hai vạch mà bạn muốn tách, cm⁻¹ | @eq:ftr-way |
| $N$ | số lượt quét | @eq:ftr-scans |

## Sáu câu hỏi cho ngày mai

1. Vì sao tín hiệu thô có một cú vọt cao mà không phải hai?
2. Bạn cho gương dừng ở nửa đường. Nửa nào của phổ bị thiếu?
3. Hai vạch cách nhau một phần mười của một số sóng. Gương phải đi xa bao nhiêu?
4. Phổ của bạn nhiều nhiễu, và các vạch của nó quá rộng. Bạn vặn núm nào cho lỗi nào?
5. Vì sao máy ghi chùm sáng trống, nếu trong đó chẳng có gì?
6. Khi nào bạn thà dùng một cái khe?
