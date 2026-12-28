---
title: Không có ngọn lửa
source: content/T4-industrial-chemistry/13-industry-as-an-ecosystem/04-without-the-flame.md
source_hash: 9373b6c4
translator: agent:vi-2026-12
reviewed_by: ""
---

"Từ năm 2035, chúng tôi sẽ chạy bằng điện xanh." Câu kiểu này có trong nhiều tờ quảng cáo. Nghe như thể có ai rút một cái phích ra rồi cắm một cái khác vào. Trong nhà máy phải thay đổi những gì, và việc ấy tốn bao nhiêu kilôoát giờ?

## Ba cách, và mỗi cách một cái giá {#sec:twn-three-ways}

Mục trước đã tìm ra ba chỗ mà carbon dioxide (cacbon đioxit) đi ra. Vậy cũng có ba cách để thoát khỏi nó.

::: figure fig:twn-ways {fig=t4-13-three-ways-out width=1}
Ba lối thoát, mỗi lối ở đúng chỗ mà nó giúp được. Bên dưới mỗi cách là thứ nó đòi hỏi.
:::

| Cách | Bỏ đi phần nào | Đòi hỏi gì |
| --- | --- | --- |
| Dòng điện thay cho ngọn lửa | phần của lửa | điện có ít carbon |
| Hydrogen (hiđro) từ nước thay cho khí | phần của phương trình, ở nơi nguyên liệu thô đem hydrogen đến | nhiều loại điện ấy hơn hẳn |
| Bắt khí lại | cả hai, nhưng không bao giờ hết | nhiệt và công, và một nơi để khí ở lại mãi mãi |

Bây giờ hãy đối chiếu bảng với danh sách các sản phẩm. Một lò vôi có thể nhận dây nung điện, và đá của nó vẫn thải ra 0,78 t. Chúng tôi không biết nguyên liệu thô nào khác cho nhiều vôi đến thế, nên với phần này chỉ còn cách thứ ba. Ammonia (amoniac) đi được cách thứ hai, vì trong nó không có carbon. Methane (metan) chỉ đem hydrogen đến mà thôi. Còn ethene (etilen) thì *làm bằng* carbon. Nó có thể bỏ ngọn lửa, nhưng hai nguyên tử carbon của nó phải đến từ đâu đó.

## Hydrogen từ nước {#sec:twn-hydrogen}

Hãy lấy cách thứ hai cho sản phẩm cần nó nhất.

::: example ex:twn-green-ammonia (Một tấn ammonia không cần khí)
*Câu hỏi.* Hydrogen cho một tấn ammonia đến từ nước và điện. Đó là bao nhiêu điện, và bao nhiêu cho toàn bộ ammonia của thế giới?

*Phần hydrogen.* $\ce{N2 + 3H2 -> 2NH3}$ cần $3 \times 2{,}016/(2 \times 17{,}03) = 0{,}178$ t hydrogen cho mỗi tấn.

*Phần điện.* Một tấn hydrogen từ nước cần khoảng 50 MWh [@schueth2026]. Vậy một tấn ammonia cần $50 \times 0{,}178 = 8{,}9$ MWh.

*Cả thế giới.* Năm 2023, thế giới làm 240 triệu tấn ammonia [@wikipediaammoniaproduction2026]. Số ấy cần
$$ 240\times10^{6}\ \mathrm{t} \times \qty{8.88}{}\ \mathrm{MWh/t} = 2130\times10^{6}\ \mathrm{MWh} = 2130\ \mathrm{TWh} . $$
Đó là 7 phần trăm toàn bộ điện mà thế giới làm ra năm 2024 [@wikipediaworldenergy2026].

*Điều đó nghĩa là gì.* Khi cháy, tấn này trả lại 18,6 GJ, tức 5,2 MWh. Vậy 8,9 đi vào và còn lại 5,2, tức 58 phần trăm. Hydrogen từ nước không phải là một nguồn năng lượng. Nó là một cách cất điện vào một phân tử, và phải trả phí ngay ở cửa.

*Nhìn lại.* Mỗi tấn ammonia cần 1,59 t nước làm nguyên liệu thô. Nitơ thì cần thêm một nhà máy tách không khí, và các máy nén cần điện. Chúng tôi bỏ qua cả hai, nên 8,9 là mức ít nhất.
:::

Theo con đường từ khí thiên nhiên, cũng một tấn ấy thải ra 1,54 t carbon dioxide. Con đường mới có thật là không thải gì không? Điều đó tuỳ vào ổ cắm.

::: figure fig:twn-set-the-current {fig=t4-13-set-the-current width=1 interactive=twn-set-the-current}
Carbon dioxide của một tấn ammonia làm bằng hydrogen từ nước, theo lượng carbon của điện. Đường nằm ngang là một nhà máy dùng khí thiên nhiên. Các chấm tô đặc là các nước và thế giới năm 2025.
:::

Hãy đi dọc theo đường ở @fig:twn-set-the-current. Hai con đường gặp nhau ở
$$ \frac{1540\ \mathrm{kg}}{8880\ \mathrm{kWh}} = \qty{0.173}{}\ \mathrm{kg/kWh} . $$ {#eq:twn-even}
Bên trái điểm này, con đường mới tốt hơn, còn bên phải thì nó tệ hơn. Đây là các con số cho năm 2025 [@owidcarbonintensity2026]:

| Điện của | g cho 1 kWh | t cho 1 t ammonia | So với khí, 1,54 t |
| --- | --: | --: | --- |
| Na Uy | 28 | 0,25 | một phần sáu |
| Pháp | 41 | 0,37 | một phần tư |
| Đan Mạch | 114 | 1,02 | hai phần ba |
| Đức | 330 | 2,93 | gần gấp đôi |
| Việt Nam | 461 | 4,09 | gấp 2,7 lần |
| Thế giới | 458 | 4,07 | gấp 2,6 lần |

Bảng này cần kèm hai lời nhắc. Các con số của điện được đếm từ mỏ đến ổ cắm, kể cả việc xây nhà máy điện. Còn 1,54 t chỉ đếm những gì rời nhà máy, và phần khí rò ra trên đường từ giếng đến thì không nằm trong đó (@sec:rfm-colours). Vậy một đường công bằng cho khí thiên nhiên phải nằm cao hơn, và điểm gặp nhau nằm xa hơn về bên phải.

Lời nhắc thứ hai là lưới điện thay đổi. Đan Mạch ở mức 204 g năm 2022 và 152 g năm 2023 [@owidcarbonintensity2026]. Ở giữa hai năm ấy, nước này đã đi qua đường ranh giới, mà chẳng nhà hoá học nào làm gì cả. Một nhà máy như thế còn phải hỏi mình chạy *lúc nào*. Cùng một lưới điện, vào một đêm gió nó sạch hơn vào một buổi tối lặng gió, nên nhà máy nên chạy theo gió, như một bình điện phân làm chlorine (clo) có thể làm (@sec:brn-grid). Nhưng một tháp tổng hợp ở 450 °C được làm ra để chạy cả ngày lẫn đêm, nên ở giữa phải có người trữ hydrogen.

## Dòng điện trong lò {#sec:twn-furnace}

Cách thứ nhất đòi hỏi ít hơn. Ở đây dòng điện chỉ đem nhiệt đến, và không phân tử nào phải bị tách ra mà trước đây không bị tách.

::: figure fig:twn-current-for-a-tonne {fig=t4-13-current-for-a-tonne width=1}
Lượng điện ít nhất cho một tấn của năm sản phẩm, tính từ các phương trình và từ những con số đã công bố. Màu đỏ là đem nhiệt đến, màu xanh lam là tách một phân tử ra.
:::

@fig:twn-current-for-a-tonne xếp thứ tự các sản phẩm. Đá cho một tấn vôi cần 3,18 GJ để phân huỷ, tức 880 kWh. Các liên kết của một tấn ethene cần 1360 kWh (@ex:crk-one-tonne). Chlorine thì xưa nay vẫn chạy bằng điện. Rồi đến một cú nhảy. Ammonia và methanol (metanol) cần hydrogen, và mỗi chất tốn khoảng chín megaoát giờ.

Và ở đây ổ cắm cũng là bên quyết định. Một ngọn lửa khí thiên nhiên thải ra 55 kg carbon dioxide cho mỗi gigajun, tức 0,20 kg cho một kilôoát giờ nhiệt. Vậy dây nung điện chỉ hơn được một ngọn lửa tốt ở nơi mà một kilôoát giờ điện đi kèm với ít hơn khoảng 200 g. Với điện của thế giới năm 2025, một lò vôi dùng dây nung điện sẽ thải ra nhiều hơn một lò dùng lửa.

Đó không phải là lí do để chờ. Một cái lò xây hôm nay sẽ đứng đó nhiều thập kỉ, và lưới điện dưới chân nó sạch dần lên. Nhưng đó là một lí do để xây các nhà máy điện trước, hoặc xây cùng lúc.

::: figure fig:twn-world {fig=t4-13-world-in-terawatt-hours width=1}
Bốn thay đổi sẽ tốn bao nhiêu, đặt cạnh toàn bộ điện mà thế giới làm ra năm 2024. Bốn khối nhỏ được vẽ cùng tỉ lệ với ô lớn.
:::

Hãy cộng bốn thay đổi ở @fig:twn-world: 2130 TWh cho ammonia, 920 cho methanol (@ex:mtl-world), 370 cho 424 triệu tấn vôi [@usgslime2025] và 320 cho ethene. Cộng lại là 3740 TWh, một phần tám toàn bộ điện trên thế giới. Chỉ cho bốn chất. Nhà cửa, xe cộ và thép cũng muốn đúng dòng điện sạch ấy.

## Bắt khí lại {#sec:twn-caught}

Cách thứ ba để nguyên nhà máy và đặt một chỗ rửa khí ở phía sau. Một chất lỏng nhận lấy carbon dioxide, rồi nhiệt đuổi nó ra lại dưới dạng một chất khí tinh khiết. Việc này đắt đến đâu thì trước hết tuỳ vào một điều: khí ấy đến cùng với những ai.

Trong khói của một nhà máy điện hay một lò nung, nó lẫn với rất nhiều nitơ. Trong một nhà máy ammonia, phần từ phương trình thì đã được tách ra sẵn, vì chất xúc tác không chịu được nó (@sec:rfm-catch). Với một dòng tinh khiết như thế, chỉ còn lại việc làm khô, nén và bơm đi. Các chi phí đã công bố cho thấy sự khác nhau: 15 đến 25 đô la một tấn khi khí đậm đặc, 40 đến 120 khi khí loãng [@wikipediaccs2026].

Vậy hiện nay thế nào rồi? Tháng Bảy năm 2024, có 44 nhà máy cỡ thương mại bắt giữ carbon dioxide. Mười sáu trong số đó làm sạch khí thiên nhiên thô, và bảy làm hydrogen, ammonia hoặc phân bón [@wikipediaccs2026]. Người ta lấy những dòng dễ trước. Và khoảng 80 phần trăm lượng khí bắt được trong một năm được ép xuống các mỏ dầu cũ để đẩy thêm dầu lên [@wikipediaccs2026]. Thế có tính là đã biến mất không? Dầu đi lên rồi cũng bị đốt.

Không chỗ rửa nào lấy được hết. Phần lớn các nghiên cứu giả định 85 đến 90 phần trăm, và trong số các nhà máy đã được thông báo, khoảng 70 phần trăm không bao giờ được xây [@wikipediaccs2026]. Khi có người hứa với bạn cách này, hãy hỏi ba điều: dòng nào, phần bao nhiêu, và đưa đi đâu.

::: check chk:without-the-flame
1. Trong ba cách, cách nào đưa được carbon dioxide của xi măng xuống dưới 0,56 t cho một tấn? Vì sao hai cách kia thì không?
2. Ở @fig:twn-set-the-current, một nước có 100 g cho một kilôoát giờ. Ở đó bao nhiêu carbon dioxide thuộc về một tấn ammonia từ nước? Có đáng làm không?
3. "Thay ngọn lửa bằng dây nung điện thì lúc nào cũng giúp cho khí hậu." Hãy sửa lại câu này.
4. Một nhà máy ammonia bắt lại toàn bộ dòng tinh khiết của mình và cất giữ mãi mãi. Bao nhiêu vẫn đi ra cho mỗi tấn?
:::

Cách nào trong ba cách cũng làm được, và đã có người chứng tỏ điều ấy. Thế mà phần lớn hydrogen vẫn đến từ khí thiên nhiên và than, như Chương 3 đã kể. Lí do không nằm trong phương trình. Nó nằm trong hoá đơn.
