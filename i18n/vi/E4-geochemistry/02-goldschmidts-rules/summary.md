---
title: Tóm tắt
source: content/E4-geochemistry/02-goldschmidts-rules/summary.md
source_hash: 20424605
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tố ở nơi có đối tác của nó. Đó là cả chương này trong một câu, và mọi con số của chương chỉ nói *bao nhiêu*.

Hãy lấy lời dự đoán của bạn ra. Lớp vỏ đã mất phần lưu huỳnh của mình nhiều nhất, rồi đến nickel, rồi đến vàng, và trong bốn nguyên tố thì sắt mất ít nhất. Nếu bạn đặt vàng lên đầu, bạn đã nghĩ đến chữ hiếm chứ không nghĩ đến chữ mất. @fig:gds-summary đặt bốn nhóm bạn lên một trang.

::: figure fig:gds-summary {fig=e4-02-summary-four-companions width=1}
Bốn nhóm, điều quyết định mỗi nhóm, và hai nguyên tố làm bằng chứng.
:::

- *So với một người bạn.* Một phần có thể giảm dù chẳng có gì bỏ đi. Hệ số làm giàu chia cho nhôm, thứ ở lại (@def:gds-enrichment-factor).
- *Lớp vỏ đã mất* 1449 trong 1450 phần nickel, 363 trong 364 phần vàng và 31 trong 32 phần sắt (@ex:gds-nickel-lost).
- *Bốn nhóm:* bạn của sắt, của đá, của lưu huỳnh và của không khí (@def:gds-goldschmidt-classification). Liên kết quyết định, không phải sức nặng (@ex:gds-uranium-stays).
- *Thang oxide* quyết định giữa đá và kim loại. Ai giữ oxygen chặt hơn sắt thì ở lại trong đá (@fig:gds-ladder).
- *Trái Đất có quá ít oxygen* cho toàn bộ sắt của mình, và vì thế nó có lõi (@sec:gds-too-little-oxygen).
- *Cuộc đổi với lưu huỳnh* tuỳ vào phần mất: một kim loại về với lưu huỳnh nếu nó trả ít hơn 144 kJ/mol (@eq:gds-trade).
- *Hai cánh cửa* dẫn ra khỏi lớp vỏ: vào lõi, và trở lại lớp manti (@sec:gds-two-doors). Hệ số không nói là cửa nào.
- *Các chất khí* đã mất từ sớm, vì không chất rắn nào giữ chúng (@sec:gds-lost-gases).
- *Còn bỏ ngỏ:* vì sao đá có nhiều vàng hơn mức một lựa chọn nguội để lại. Đá đến muộn, hay một lựa chọn nóng, hay cả hai (@sec:gds-two-stories).

@fig:gds-map đặt các nguyên tố của chương vào một tấm bản đồ, theo nhóm và theo những gì lớp vỏ đã giữ được. Hãy tìm hai nguyên tố màu xanh lá nằm sai chỗ.

::: figure fig:gds-map {fig=e4-02-map-of-lost-and-kept width=1}
Những gì lớp vỏ đã giữ được, đã mất một phần và đã mất gần hết, cho bốn nhóm. Theo các hệ số làm giàu của @fig:gds-against-aluminium.
:::

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| --- | --- | --- |
| $\mathcal{F}_i = \dfrac{(w_i/w_\mathrm{Al})_\text{đá}}{(w_i/w_\mathrm{Al})_\text{chondrite}}$ | @eq:gds-factor | luôn luôn; nó chỉ có nghĩa là "giữ được" hay "mất đi" nếu nhôm đã ở lại |
| $\ce{Fe + NiO -> FeO + Ni}$ | @eq:gds-nickel | kim loại và đá chạm nhau, đủ lâu; $K$ là cho hỗn hợp lí tưởng |
| $\ce{MO + FeS -> MS + FeO}$ | @eq:gds-trade | kim loại có mặt ở dạng oxide; nếu liên kết trong một silicate, nó giữ oxygen chặt hơn |
| $w_\text{lõi} = D\,w_\text{đá}$ | @ex:gds-too-much | sự lựa chọn đã xong, và mọi kim loại đã gặp mọi phần đá; $D$ thay đổi theo nhiệt độ và áp suất |

## Hay sai ở đâu, và điều gì giúp bạn

| Hay sai ở đâu | Điều gì giúp bạn |
| --- | --- |
| So sánh các phần mà không có người bạn | Trước hết chia cả hai cho nhôm |
| Dùng phần trăm cho nguyên tố này và ppm cho nguyên tố kia | Đưa tất cả về ppm: 1,118 phần trăm là 11 180 ppm |
| So sánh năng lượng tính cho một công thức, $\ce{Al2O3}$ với $\ce{NiO}$ | Chia cho số nguyên tử oxygen |
| "Hệ số thấp, vậy nó nằm trong lõi" | Tìm chỗ của nó trên thang, và hỏi xem có mẫu của lớp manti không |
| Coi nhóm là một tính chất của nguyên tử | Hỏi còn có ai ở đó: kim loại, sulfide, đá, khí |

## Kí hiệu

| Kí hiệu | Ý nghĩa |
| --- | --- |
| $\mathcal{F}_i$ | hệ số làm giàu của nguyên tố $i$ so với nhôm, không có đơn vị |
| $w_i$ | phần khối lượng của nguyên tố $i$, tính bằng phần trăm hoặc ppm |
| $\Delta_\mathrm{f} G^\circ$ | năng lượng Gibbs tạo thành, tính bằng kJ/mol |
| $\Delta G^\circ$, $K$ | năng lượng Gibbs và hằng số của một cuộc đổi |
| $D$ | phần trong kim loại chia cho phần trong đá |
| $x$ | phần khối lượng là kim loại |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày nữa hãy trả lời.

1. Vì sao ta chia cho nhôm, và một người bạn *không* được làm gì? (@sec:gds-a-friend)
2. Uranium và vàng đặc như nhau. Vì sao một thứ ở trong lớp vỏ còn thứ kia ở trong lõi? (@sec:gds-four-classes)
3. Từ một bảng năng lượng, làm sao biết một oxide có tồn tại được bên cạnh sắt không? (@sec:gds-ladder)
4. Chì giữ oxygen chặt hơn giữ lưu huỳnh. Vì sao nó về với lưu huỳnh? (@sec:gds-who-gains)
5. Magnesium có hệ số 0,025. Nó có nằm trong lõi không? (@sec:gds-two-doors)
6. Về số vàng trong đá, điều gì là đo được, và điều gì là một câu chuyện? (@sec:gds-surplus-and-story)
