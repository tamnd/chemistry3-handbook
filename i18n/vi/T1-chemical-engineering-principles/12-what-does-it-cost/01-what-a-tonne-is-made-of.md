---
title: Một tấn gồm những gì?
source: content/T1-chemical-engineering-principles/12-what-does-it-cost/01-what-a-tonne-is-made-of.md
source_hash: deb4adb3
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đứng trong một cửa hàng, và một ổ bánh mì giá 3 euro. 3 euro ấy đi đâu? Một ít đến tay người nông dân. Nhiều hơn thì đến cối xay, lò nướng, người lái xe, tiền thuê cửa hàng và những người làm ở đó. Giá trên nhãn là một con số, và đằng sau nó là cả một danh sách.

Với ammonia cũng vậy, chỉ khác là danh sách ngắn hơn.

## Giá và chi phí {#sec:cos-price-and-cost}

Trước hết là hai từ. *Giá* là số tiền người mua trả. *Chi phí* là số tiền người làm ra nó đã bỏ ra. Khi nói chuyện hằng ngày, người ta hay lẫn hai từ này. Trong chương này thì không. Khi giá cao hơn chi phí, người làm ra có lãi. Khi giá thấp hơn, họ lỗ theo từng tấn rời cổng nhà máy. Hai con số ấy sinh ra ở hai nơi khác nhau: chi phí đến từ nhà máy, còn giá đến từ thị trường, nơi còn có những người khác cùng bán.

Một cái giá có ba cái nhãn: đồng tiền, năm và nguồn. Con số thiếu ba thứ ấy không phải là giá. Nó là tin đồn.

::: example ex:cos-five-years (Năm năm, một đơn vị)
*Câu hỏi.* Các cột của @fig:cos-opening-five-bars tính bằng đô la cho một *tấn ngắn*, tức là 907,18 kg. Đổi ra cho một tấn 1000 kg thì là bao nhiêu? Và từ 2020 đến 2022, giá tăng gấp mấy lần?

*Một cột.* Một tấn lớn hơn một tấn ngắn, nên giá của nó phải cao hơn. Với năm 2024:
$$ \frac{440 \text{ đô la}}{\qty{0.90718}{t}} = 485 \text{ đô la cho một tấn.} $$

*Cả năm cột:*

| Năm | Đô la cho một tấn ngắn | Đô la cho một tấn |
| ---: | ---: | ---: |
| 2020 | 213 | 235 |
| 2021 | 578 | 637 |
| 2022 | 1070 | 1179 |
| 2023 | 470 | 518 |
| 2024 | 440 | 485 |

*Hệ số.* $1070/213 = 5{,}0$. Với cả hai đơn vị, hệ số ấy như nhau, vì đơn vị rút gọn mất.

*Nhìn lại.* Ai bỏ sót chữ "ngắn" thì sai 10 phần trăm, và không phép cân bằng nào báo cho người ấy biết. Con số của năm 2024 là số ước tính của nguồn [@usgsnitrogen2025].
:::

## Thanh của một tấn {#sec:cos-bar-of-a-tonne}

Bây giờ hãy nhìn vào bên trong. Ta lấy một nhà máy làm ra 1000 t ammonia mỗi ngày, trong 350 ngày của một năm. Đây là các số tròn của chúng tôi, không phải số của công ty nào.

- *Khí:* 30 GJ cho mỗi tấn. Với giá 5 đô la một gigajun thì thành 150 đô la.
- *Người, sửa chữa, bảo hiểm:* 17,5 triệu đô la mỗi năm. Nhà máy làm ra 350 000 t mỗi năm, vậy là 50 đô la cho mỗi tấn.
- *Bản thân nhà máy:* 168 đô la cho mỗi tấn. Nhà máy chỉ trả tiền một lần, sao tấn nào cũng phải gánh một phần? Đó là chuyện của @sec:cos-one-axis. Lúc này hãy cứ nhận con số ấy.

Cộng lại là 368 đô la (@fig:cos-bar-of-a-tonne).

::: figure fig:cos-bar-of-a-tonne {fig=t1-12-bar-of-a-tonne width=1}
Một tấn ammonia tách ra từng phần, theo số tròn của chúng tôi. Bên trái, khí giá 5 đô la một gigajun, bên phải, khí đắt gấp bốn lần. Chỉ có một phần lớn lên.
:::

Giả sử khí đắt lên gấp bốn. Mọi người vẫn lĩnh lương như cũ, nhà máy vẫn là nhà máy cũ. Phần khí đi từ 150 lên 600 đô la, và một tấn đi từ 368 lên 818. Nó không đắt lên gấp bốn, mà chỉ gấp 2,2 lần. Vậy khi một cái giá thay đổi, hãy hỏi cái thanh: *phần nào của bạn thay đổi?*

::: figure fig:cos-three-views-cost {fig=t1-12-three-views-cost width=1}
Cùng một tấn nhìn theo ba cách. Người khách thấy gì từ ngoài đường, sơ đồ dòng biết gì, và cuốn sổ tiền biết gì. Bề rộng các phần giống như trong @fig:cos-bar-of-a-tonne.
:::

## Vì sao lại là khí? {#sec:cos-why-gas}

30 GJ khí cho một tấn là rất nhiều. Đó là năng lượng của khoảng 900 L xăng. Có phải là lãng phí không? Các nhà máy được xây kém chăng? Phép cân bằng hydrogen có câu trả lời.

::: example ex:cos-hydrogen-in-ammonia (Hydrogen trong một tấn)
*Câu hỏi.* Trong 1000 kg ammonia có bao nhiêu hydrogen? Nếu có người đem đốt lượng hydrogen ấy thì được bao nhiêu nhiệt?

*Lượng.* $1000/17{,}031 = 58{,}7$ kmol $\ce{NH3}$. Mỗi phân tử có 3 nguyên tử hydrogen, nên cần 1,5 phân tử $\ce{H2}$: $1{,}5 \times 58{,}7 = 88{,}1$ kmol, tức là 177,6 kg.

*Nhiệt.* Một kmol hydrogen cho 241,8 MJ, khi nước đi ra ở thể hơi. Vậy
$$ \qty{88.1}{kmol} \times \qty{241.8}{MJ/kmol} = \qty{21.3}{GJ} . $$

*Trả lời.* Để làm một tấn ammonia, cần lượng hydrogen mà nếu dùng làm nhiên liệu thì đáng 21,3 GJ.

*Có mức sàn không?* Có. Bản thân ammonia khi cháy vẫn cho 18,6 GJ. (Đó là 58,7 kmol, mỗi kmol 316,8 MJ. Phần còn lại của 21,3 GJ đã đi ra thành nhiệt khi hydrogen trở thành ammonia.) Một nhà máy dùng ít hơn 18,6 GJ khí thì sẽ làm ra năng lượng từ con số không.

*Nhìn lại.* Một nhà máy tốt của những năm 1990 dùng khoảng 28 GJ cho một tấn [@appl1997]. Vậy hydrogen chiếm ba phần tư. Phần còn lại chạy máy và bù cho những gì bị mất.

*Hai cách tính.* Cả ba con số của ví dụ này tính nhiệt khi nước ở thể hơi. Hoá đơn khí thì tính khác. Nó cộng thêm phần nhiệt có được khi nước ngưng tụ, và với methane của khí thiên nhiên thì thành gấp $0{,}890/0{,}802 = 1{,}11$ lần. Vậy 28 GJ của nhà máy tốt là 31 GJ trên hoá đơn. 30 GJ của ta là số trả theo hoá đơn. Đó là số tròn cho một nhà máy tốt, tính theo cách người ta bán khí.
:::

Vậy nhìn từ xa, nhà máy ammonia là một cỗ máy đổi khí sang một dạng khác. Khi giá khí thay đổi thì sớm hay muộn giá ammonia cũng phải đi theo. Có đúng thế không? @fig:cos-gas-and-ammonia có mười một năm của cả hai.

::: figure fig:cos-gas-and-ammonia {fig=t1-12-gas-and-ammonia width=1}
Ở trên là giá ammonia ở Hoa Kỳ. Ở dưới là giá của 30 GJ khí, cho những nơi dùng nhiều ở Liên minh châu Âu và tại Henry Hub ở Hoa Kỳ. Chưa điều chỉnh theo lạm phát. Nguồn: Cục Khảo sát Địa chất Hoa Kỳ [@usgsnitrogen2020; @usgsnitrogen2024; @usgsnitrogen2025; @usgsnitrogen2026] và Eurostat [@eurostatgas2026].
:::

Chỗ nhô lên nằm ở cùng một năm. Nhưng hãy nhìn độ lớn. Năm 2022, khí cho một tấn ở Hoa Kỳ tốn 189 đô la, còn một tấn bán được 1179. 990 đô la kia đi đâu? Hãy giữ câu hỏi này. Bạn có thể tìm câu trả lời với các con số trong @lab:cos-ammonia.

## Cây thước từ một xu đến một trăm nghìn đô la {#sec:cos-ruler}

Đặt cạnh những thứ khác thì ammonia đắt đến đâu? Hãy đặt tất cả lên một cây thước, mỗi bước là một luỹ thừa của mười (@fig:cos-ruler-of-prices).

::: figure fig:cos-ruler-of-prices {fig=t1-12-ruler-of-prices width=1}
Giá một kilôgam ở Hoa Kỳ năm 2024, chưa có thuế, tại cổng nhà máy hoặc trên thị trường. Tất cả là số ước tính của Cục Khảo sát Địa chất Hoa Kỳ [@usgsstone2025; @usgssulfur2025; @usgssalt2025; @usgscement2025; @usgslime2025; @usgssodaash2025; @usgsnitrogen2025; @usgs2025; @usgscopper2025; @usgsnickel2025; @usgssilver2025; @usgsplatinum2025; @usgsgold2025].
:::

Giữa một kilôgam đá dăm và một kilôgam vàng là hơn sáu luỹ thừa của mười. Có ba điều đẩy một chất sang phải.

- *Nó hiếm đến đâu trong đá.* Ai muốn có một kilôgam vàng thì phải đào và nghiền nhiều đá hơn hẳn so với một kilôgam đồng.
- *Nó cần bao nhiêu năng lượng.* Nhôm là một trong những kim loại phổ biến nhất của vỏ Trái Đất. Nó đắt hơn xi măng, vì phải dùng điện mới kéo được từng kilôgam ra khỏi oxide.
- *Nó cần bao nhiêu công.* Muối mỏ thì đào lên, còn muối tinh chế thì phải hoà tan, làm sạch rồi đun đến khô. Cùng là $\ce{NaCl}$ mà giá gấp bốn lần.

Ở đầu bên trái lại có một thứ khác quyết định. Một tấn đá giá 17,50 đô la tại mỏ. Chở nó đi đủ xa thì tiền xe đắt hơn tiền đá. Vì thế nơi nào cũng có mỏ đá, còn mỏ vàng thì ít.

::: figure fig:cos-check-which-part {fig=t1-12-check-which-part width=1}
Cho câu hỏi 1 ở dưới. Cùng một tấn, trước và sau một thay đổi. Có ba lần thay đổi, và lần nào cũng có một phần lớn lên.
:::

::: check chk:cos-tonne
1. Trong @fig:cos-check-which-part, phần nào đã lớn lên ở A, ở B và ở C? Hãy nghĩ ra một lí do cho mỗi trường hợp.
2. Một bản báo cáo ghi một cái giá: "ammonia, 500". Bạn hỏi ba điều nào?
3. Giá khí giảm một nửa, từ 5 xuống 2,50 đô la một gigajun. Bây giờ một tấn của ta tốn bao nhiêu? Giảm bao nhiêu phần trăm?
4. Một người bạn nói: "Năm 2022, chi phí của ammonia là 1179 đô la." Từ nào sai, và vì sao?
:::
