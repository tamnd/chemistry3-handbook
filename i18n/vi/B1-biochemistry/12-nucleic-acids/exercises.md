---
title: Bài tập
source: content/B1-biochemistry/12-nucleic-acids/exercises.md
source_hash: 63cf3927
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy lấy 0,332 nm, 618 g/mol và hai điện tích cho một cặp, và 10,5 cặp cho một vòng.

Mọi mạch ở trang này đều do chúng tôi tự đặt ra và đều ngắn. Chúng không thuộc về sinh vật nào.

## Những bước đầu tiên

::: exercise exr:dna-other-strand {level=1 kind=context views=true}
Một mạch có các chữ 5′-ACGGATTCAG-3′.

1. Viết mạch ghép đôi ở bên dưới, chữ dưới chữ, và đánh dấu cả hai đầu.
2. Viết mạch ghép đôi một lần nữa, từ 5′ đến 3′.
3. Vẽ mạch kép như một cái thang. Đặt hai chấm giữa A và T, và ba chấm giữa G và C. Có bao nhiêu liên kết hydrogen?
4. Hình nào cho bạn thấy nhanh hơn rằng hai mạch chạy ngược chiều nhau: hàng chữ hay cái thang?
:::

::: exercise exr:dna-thousand {level=1 kind=computation}
**Bao nhiêu?** Một mạch kép có 1000 cặp.

1. Nó dài bao nhiêu, và có bao nhiêu vòng?
2. Nó có bao nhiêu điện tích âm? Hai đầu không đáng kể.
3. Khối lượng mol của nó ở dạng acid là bao nhiêu, và là bao nhiêu khi mỗi điện tích có một $\ce{Na+}$?
4. Một protein có 1000 amino acid nặng khoảng 110 000 g/mol. Hãy so sánh hai chuỗi theo từng mắt xích.
:::

::: exercise exr:dna-thirty {level=1 kind=computation}
Trong một mạch kép, 30 phần trăm số chữ là A.

1. T, G và C chiếm bao nhiêu phần?
2. Bao nhiêu liên kết hydrogen giữ 1000 cặp của mạch này?
3. Có người nói rằng một trong hai mạch của nó có 40 phần trăm A. Điều đó có thể đúng không? Khi ấy mạch kia có bao nhiêu?
:::

::: exercise exr:dna-circle-parts {level=1 kind=context views=true}
Hãy lấy @fig:dna-parts làm mẫu.

1. Vẽ mắt xích của DNA có base T. Khoanh ba phần, và viết các số từ 1′ đến 5′ ở đường.
2. Sửa hình vẽ của bạn thành mắt xích đứng ở cùng chỗ ấy trong RNA. Bạn đã phải đổi bao nhiêu nguyên tử?
3. Đánh dấu hai chỗ mà chuỗi đi tiếp.
4. Có thể bỏ phần nào trong ba phần, nếu chuỗi chỉ cần dính liền mà không phải mang lời nhắn nào?
:::

## Hai ý cùng một lúc

::: exercise exr:dna-short-test {level=2 kind=data}
**Ba đường cong.** @fig:dna-short-test cho thấy sự nóng chảy của ba chuỗi xoắn ở 1 µmol/L mạch, trong cùng một lượng muối. Các mạch là GGCCGGCC, CGATATCG và ATACGTAT. Mỗi mạch ghép đôi với một bản sao của chính nó.

1. Đọc ba nhiệt độ nóng chảy.
2. Đường nào thuộc về mạch nào? Nêu một lí do mà không cần tính tổng.
3. Kiểm tra câu trả lời của bạn cho CGATATCG bằng @eq:dna-melt và bảng ở @sec:dna-sum.
4. Bao nhiêu liên kết hydrogen giữ mỗi chuỗi trong ba chuỗi xoắn? Bậc thứ nhất trong dãy số liên kết đi từ 18 đến 20, và bậc thứ hai từ 20 đến 24. Hãy so sánh với các bậc của nhiệt độ.
:::

::: figure fig:dna-short-test {fig=b1-12-problem-short-test width=1}
Cho @exr:dna-short-test. Ba đường cong tính ra cho ba mạch tự đặt.
:::

::: exercise exr:dna-eight {level=2 kind=computation}
Hãy lấy mạch 5′-ACGTTGCA-3′ và mạch ghép đôi của nó, tức hai mạch *khác nhau*.

1. Viết mạch ghép đôi từ 5′ đến 3′, và liệt kê bảy bậc.
2. Tính $\Delta G^\circ$ ở 37 °C.
3. Tính $\Delta H^\circ$, $\Delta S^\circ$ và nhiệt độ nóng chảy khi tổng cộng có 1 µmol/L mạch.
4. Lượng mạch tăng lên mười lần. Bây giờ $T_\mathrm{m}$ là bao nhiêu?
:::

::: exercise exr:dna-no-match {level=2 kind=data}
**Những phần không khớp.** Bảng này có các số đếm từ năm 1952 [@wikipediachargaff2026], tính bằng phần trăm.

| Nguồn | A | G | C | T |
| ------ | ---: | ---: | ---: | ---: |
| bạch tuộc | 33,2 | 17,6 | 17,6 | 31,6 |
| người | 29,3 | 20,7 | 20,0 | 30,0 |
| một virus của vi khuẩn | 24,0 | 23,3 | 21,5 | 31,2 |

1. Tính A/T và G/C trong mỗi hàng.
2. Ở hàng nào sự khác biệt lớn hơn sai số của phép đếm? Căn cứ vào hai hàng kia, sai số ấy có vẻ lớn bao nhiêu?
3. Điều này nói gì về DNA của virus?
4. Giả sử có người ghép mạch này với một mạch bổ sung trọn vẹn. Khi ấy bốn phần trong mạch kép là bao nhiêu?
:::

::: exercise exr:dna-dry-fibre {level=2 kind=data}
**Một sợi khô.** Cũng DNA ấy, trong không khí khô hơn, cho một hình chữ thập khác. Trên tấm phim ở 100 mm, vạch thứ nhất nằm cao hơn chỗ giữa 5,5 mm, và vết đậm của bậc nằm cao hơn chỗ giữa 76 mm. Bước sóng là 0,154 nm. Các độ cao được tính riêng cho bài này.

1. Tìm độ cao một vòng $P$ và độ cao một bậc $h$.
2. Một vòng có bao nhiêu cặp? Vết đậm nằm trên vạch nào?
3. Ở dạng này, một mạch có 1000 cặp dài bao nhiêu? Nó ngắn hơn bao nhiêu so với trong sợi ẩm?
4. Các base phẳng dày 0,34 nm. Làm sao các bậc của chúng chỉ cao 0,25 nm được?
:::

::: exercise exr:dna-absorbance {level=2 kind=computation}
**Từ ánh sáng đến lượng chất.** DNA mạch kép với 50 µg trong một mililít có độ hấp thụ bằng 1 ở 260 nm, trong một cốc đo dày 1 cm [@wikipedianucquant2026]. Một dung dịch cho 0,30.

1. Trong một mililít có bao nhiêu micrôgam DNA?
2. Trong một lít có bao nhiêu micrômol *cặp*?
3. Dung dịch được làm ấm cho đến khi mọi chuỗi xoắn đã mở. Độ hấp thụ trở thành bao nhiêu?
4. Có người đo được 0,35 ở một nhiệt độ nằm giữa. Bao nhiêu phần số cặp đang mở? Bạn phải giả định điều gì?
:::

::: exercise exr:dna-change-one-atom {level=2 kind=context views=true}
**Đổi một nguyên tử.** Trên giấy, hãy lấy nhóm 2′-OH của một mắt xích trong chuỗi RNA và đặt $\ce{CH3}$ vào chỗ nguyên tử H của nó. Bây giờ nhóm ấy là $\ce{OCH3}$.

1. Vẽ mắt xích này cùng mối nối của nó với mắt xích tiếp theo. Mối nối có đứt được theo cách của @fig:dna-oh-attacks không? Hãy đi qua ba bước.
2. Base có còn ghép đôi được không?
3. Một chuỗi có mười mắt xích, và mắt xích số 4 mang nhóm đã đổi. Trong chín mối nối của chuỗi, bao nhiêu mối nối vẫn đứt được theo cách này?
4. Bây giờ hãy vẽ ba mắt xích cạnh nhau: DNA, RNA và RNA đã đổi. Ở carbon 2′, nguyên tử nào mới là đáng kể: nguyên tử oxygen, hay nguyên tử hydrogen gắn vào nó?
:::

::: exercise exr:dna-hot-springs {level=2 kind=context}
**Suối nước nóng.** Có những vi khuẩn sống trong nước đủ nóng để mở nhiều chuỗi xoắn ngắn của chương này. An nói: "Vậy DNA của chúng phải có nhiều G và C hơn DNA của các loài khác."

1. Trong chương này có gì ủng hộ An?
2. Một bài báo năm 2001 so sánh nhiều vi sinh vật, và tên bài nói rằng phần G và C cao *không phải* là một sự thích nghi với nhiệt độ cao [@hurst2001]. Chúng tôi chỉ đọc tên bài. Hãy nêu ba thứ khác có thể giữ một chuỗi xoắn dài đóng lại trong nước nóng.
3. DNA của một tế bào như thế là một vòng tròn không có đầu. Vì sao điều đó giúp được?
4. Các RNA trong ribosome cuộn gấp với những thân ngắn. Bạn có nghĩ rằng phần G và C đối với chúng quan trọng hơn đối với DNA không? Hãy nêu một lí do.
:::

::: exercise exr:dna-oldest {level=2 kind=estimation}
**Sợi chỉ lâu đời nhất.** Nước cắt DNA, một cách chậm chạp, cả ở trong xương. Giả sử mỗi năm, trong mỗi mạch, cứ một triệu mối nối thì có một mối nối đứt. Con số này do chúng tôi tự đặt ra cho bài này.

1. Sau bao lâu thì một nửa số mối nối đã đứt?
2. Sau 10 000 năm, các mảnh dài trung bình bao nhiêu? Và sau 100 000 năm?
3. Một mảnh phải có khoảng 35 chữ, nếu không thì không ai nói được nó thuộc về đâu. Khi nào chiều dài trung bình giảm xuống 35? Hãy so sánh với chu kì bán rã của một mối nối.
4. DNA lâu đời nhất mà con người từng đọc được có tuổi khoảng hai triệu năm và nằm trong đất đóng băng ở Greenland [@wikipediaancientdna2026]. Ở đó việc đứt phải chậm đến đâu, nếu mảnh trung bình vẫn còn 35 chữ? Như vậy là chậm hơn bao nhiêu lần?
:::

## Những câu hỏi dài hơn

::: exercise exr:dna-melt-derive {level=3 kind=derivation}
**Nóng chảy gọn đến đâu?** Một mạch ghép đôi với một bản sao của chính nó. Nồng độ mạch tổng cộng là $C$, và phần $f$ của chúng nằm trong chuỗi xoắn.

1. Hãy chỉ ra rằng $KC = f/[2(1-f)^2]$. Ở nhiệt độ nóng chảy, $KC$ bằng bao nhiêu?
2. Dùng $\mathrm{d}\ln K/\mathrm{d}T = \Delta H^\circ/(RT^2)$ để tìm $\mathrm{d}f/\mathrm{d}T$ tại $f = 1/2$.
3. Tính $1/|\mathrm{d}f/\mathrm{d}T|$ cho CGCGCGCG. Đó là khoảng bề rộng của sự nóng chảy, tính bằng độ.
4. Một chuỗi xoắn có 1000 cặp có $\Delta H^\circ$ khoảng $-35\,000$ kJ/mol và nóng chảy gần 360 K. Sự nóng chảy sẽ hẹp đến đâu, nếu chuỗi xoắn chỉ có thể đóng hoặc mở toàn bộ?
5. Khoảng đo được ở những chuỗi xoắn dài như thế là vài độ. Giả định nào sai?
:::

::: exercise exr:dna-equal-shares {level=3 kind=derivation}
**Những phần bằng nhau nói gì, và không nói gì.** Một mạch của một chuỗi kép có $a$ chữ A, $c$ chữ C, $g$ chữ G và $t$ chữ T.

1. Viết phần của bốn chữ trong cả chuỗi kép. Hãy chỉ ra rằng A bằng T, và rằng chỉ riêng phần của A đã cho biết ba phần kia.
2. Hãy chỉ ra bằng một ví dụ rằng các phần trong *một* mạch có thể là bất kì.
3. Bây giờ hãy đếm các bậc hai chữ, trên cả hai mạch, từ 5′ đến 3′. Hãy chỉ ra rằng AA có nhiều bằng TT, và CA có nhiều bằng TG. Những bậc nào không ghép với một bậc khác? Còn lại bao nhiêu loại khác nhau?
4. Một mạch đơn có số A bằng số T, và số G bằng số C. Điều đó có chứng minh rằng nó đã ghép đôi không? Hãy cho một ví dụ.
5. Các số đếm của Chargaff không nói điều gì về cấu trúc?
:::

::: exercise exr:dna-library {level=3 kind=estimation}
**Một thư viện trong một hạt.** Cần bao nhiêu DNA để chứa mọi quyển sách của một thư viện lớn?

1. Hãy lấy một quyển sách có 300 trang, mỗi trang 2000 chữ cái và 8 bit cho một chữ cái. Nó cần bao nhiêu cặp, nếu mỗi cặp giữ hai bit?
2. Thư viện có một triệu quyển sách. DNA của nó, kèm sodium, có khối lượng bao nhiêu? Sợi chỉ dài bao nhiêu?
3. Số cặp ấy bằng của bao nhiêu tế bào người?
4. Văn bản nén được: một chương trình thông thường làm nó nhỏ đi khoảng ba lần. Và một kho lưu trữ cần các bản sao, cứ cho là một nghìn bản của mỗi mảnh. Bây giờ khối lượng là bao nhiêu?
5. Hãy nêu hai điều mà một giá sách làm tốt hơn.
:::

::: exercise exr:dna-chance {level=3 kind=estimation}
**Do tình cờ.** Văn bản của người có 3,1 tỉ cặp. Hãy coi nó như một hàng chữ gieo ra bằng một con xúc xắc có bốn mặt như nhau.

1. Một từ có 12 chữ có thể bắt đầu ở bao nhiêu chỗ, nếu bạn đọc cả hai mạch?
2. Chỉ do tình cờ, một từ 12 chữ cho trước xuất hiện khoảng bao nhiêu lần?
3. Một từ phải dài bao nhiêu để chỉ do tình cờ, trung bình nó xuất hiện ít hơn một lần?
4. Có những từ giống hệt nhau trên cả hai mạch khi đọc từ 5′ đến 3′, như CGCGAATTCGCG. Câu 2 có đúng cho chúng không?
5. Văn bản thật không được gieo bằng xúc xắc. Điều đó làm câu trả lời của bạn ở câu 3 thay đổi theo hướng nào?
:::
