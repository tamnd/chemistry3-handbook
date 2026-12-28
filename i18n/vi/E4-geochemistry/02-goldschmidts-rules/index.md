---
title: Những quy tắc của Goldschmidt
source: content/E4-geochemistry/02-goldschmidts-rules/index.md
source_hash: ecf0264e
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn bếp có một chiếc nhẫn vàng và một cái chảo nhôm. Ban đêm người ta khoá chiếc nhẫn lại, còn cái chảo thì không. Trong đá dưới nền nhà, lượng nhôm nhiều gấp khoảng hai mươi triệu lần lượng vàng. Trong vật liệu đã dựng nên Trái Đất, nó chỉ nhiều gấp năm mươi sáu nghìn lần [@parker1967; @lodders2025]. *Vàng đã đi đâu?*

::: figure fig:gds-opening {fig=e4-02-opening-ring-and-pan width=1}
Một chiếc nhẫn và một cái chảo trên bàn. Bên dưới, bạn thấy lượng vàng ứng với 1 kg nhôm, vẽ thành một giọt: một lần cho vật liệu của Trái Đất, một lần cho đá của lớp vỏ. Kích thước hai giọt đúng tỉ lệ với nhau. Các con số nằm ở @ex:gds-ring-and-pan.
:::

Nó không ở trong đá, và nó cũng không rời hành tinh. Chương 1 đã chỉ cho bạn một chỗ giấu, một chỗ chứa đến một phần ba khối lượng Trái Đất (@sec:wtc-the-rest). Khi Trái Đất còn trẻ và nóng, sắt chảy xuống qua đá nóng chảy, và nó kéo theo bạn đồng hành. Nickel đi cùng, vàng cũng vậy. Nhôm thì không, uranium cũng không, dù uranium nặng chẳng kém gì vàng.

Vậy quy tắc không nằm ở sức nặng. *Thế thì ở đâu?* Đó là chuyện chọn bạn. Nguyên tử nào giữ chặt oxygen thì ở lại với đá. Nguyên tử nào giữ oxygen kém thì đi theo kim loại, theo lưu huỳnh, hoặc bay vào không khí. Ta có thể gán con số cho chuyện này, và các con số ấy lấy từ chính những bảng năng lượng mà bạn đã quen trong phòng thí nghiệm.

::: figure fig:gds-three-views {fig=e4-02-three-views-iron-takes-nickel width=1}
Ba góc nhìn về cùng một lựa chọn. Bên trái là một thiên thạch sắt đã cắt, hình vẽ, với kim loại sáng. Ở giữa là các nguyên tử nickel nằm xen giữa các nguyên tử sắt. Bên phải là cuộc trao đổi đã đưa chúng tới đó: sắt lấy oxygen, còn nickel vào chỗ của sắt trong kim loại.
:::

Ở chương này bạn học cách nói về một nguyên tố: lớp vỏ đã giữ nó hay đã mất nó, và mất bao nhiêu. Sau đó bạn học vì sao. Đến cuối chương bạn biết vàng ở đâu, và còn biết rằng trong đá có hơi quá nhiều vàng. Không ai ngờ điều đó, và đến nay người ta vẫn tranh luận về nguyên nhân.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính xem lớp vỏ đã giữ lại hay mất đi bao nhiêu của một nguyên tố, khi so với nhôm và với chondrite;
- xếp một nguyên tố vào một trong bốn nhóm, và nói điều gì quyết định việc đó;
- xếp thứ tự các kim loại theo độ chặt khi giữ oxygen, và theo mức sẵn lòng đổi oxygen lấy lưu huỳnh;
- nói vàng và nickel đã đi ra qua cánh cửa nào, và vì sao có đến hai cánh cửa;
- phân biệt một phần dư đã đo được với câu chuyện dùng để giải thích nó.

## Bạn đã sẵn sàng chưa?

1. Trong các nguyên tử sau, nguyên tử nào hút electron của liên kết mạnh nhất, nguyên tử nào yếu nhất: magnesium, sắt, oxygen, vàng?
2. Một phản ứng có $\Delta G^\circ = \qty{-20}{kJ/mol}$ ở 25 °C. Bên nào thắng? Giá trị $+80$ kJ/mol nói lên điều gì?
3. Năng lượng Gibbs tạo thành của $\ce{NiO}$ và $\ce{CoO}$ là −211 và −214 kJ/mol. $\Delta G^\circ$ của $\ce{NiO + Co -> Ni + CoO}$ bằng bao nhiêu?
4. Lớp vỏ có 5,63 phần trăm sắt, còn chondrite CI có 18,5 phần trăm. Chondrite có nhiều sắt hơn bao nhiêu lần? Phần sắt còn lại của Trái Đất ở đâu?

Câu 1: oxygen hút mạnh nhất, magnesium yếu nhất; vàng hút mạnh đến bất ngờ so với một kim loại (@def:pul-electronegativity). Câu 2: bên phải thắng, còn với $+80$ thì bên trái thắng xa đến mức bạn khó tìm thấy chút sản phẩm nào (@eq:far-gibbs-constant). Câu 3: $-214 + 211 = -3$ kJ/mol, vì đơn chất ở dạng thường gặp của nó được tính bằng không (@def:gib-gibbs-energy). Câu 4: 3,3 lần, và phần còn lại nằm trong lõi (@ex:wtc-iron-in-the-core). Bạn có bị dừng ở câu 3 không? Nếu có, hãy làm lại với các con số khác. Gần như phép tính nào trong chương này cũng giống nó.

## Dự đoán

Hãy so sánh đá của lớp vỏ với chondrite. Lớp vỏ đã mất nhiều nhất nguyên tố nào: sắt, nickel, vàng hay lưu huỳnh? Hãy viết ra thứ tự của bạn, từ mất ít nhất đến mất nhiều nhất. Câu trả lời nằm ở @sec:gds-kept-and-lost.
