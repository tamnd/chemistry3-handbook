---
title: Phép thử dung dịch đệm
source: content/O3-physical-organic-chemistry/12-catalysis-by-acids-bases-and-neighbours/02-the-buffer-test.md
source_hash: 77366b5c
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy đo pH cho bạn biết trong nước có bao nhiêu proton đang chờ sẵn. Nó không cho biết còn bao nhiêu proton vẫn ngồi trên acid của chúng, sẵn sàng lên đường. Trong một dung dịch đệm có pH 5, số proton tự do là mười phần triệu mol trong một lít. Số proton còn trên acid có thể nhiều gấp mười nghìn lần.

Những proton ấy có đáng kể không? Với một số phản ứng thì không, với những phản ứng khác thì có. Đó là một sự thật về *ngọn đèo*, và bạn có thể tìm ra nó bằng một cái pipette và bốn cái bình.

## Cùng pH, nhiều đệm hơn {#sec:nbr-four-flasks}

::: figure fig:nbr-four-flasks {fig=o3-12-four-flasks-one-ph width=1}
Bốn cái bình có cùng một pH, còn dung dịch đệm thì ngày càng nhiều. Số proton tự do, màu xanh dương, bằng nhau trong mọi bình. Acid HA, màu cam, tăng từ bình này sang bình khác, và base A⁻ của nó cũng vậy. Các số đếm là một mô hình.
:::

Trong @fig:nbr-four-flasks, tỉ số giữa acid và base bằng nhau ở mọi bình, nên pH cũng bằng nhau. Chỉ có một thứ tăng lên, đó là lượng. Bây giờ hãy cho phản ứng của bạn chạy trong từng bình và vẽ $k_\mathrm{obs}$ theo $[\mathrm{HA}]$. Cả phép thử chỉ có thế. Có những câu trả lời nào?

::: figure fig:nbr-flat-or-rising {fig=o3-12-flat-or-rising width=1}
Hai phản ứng trong cùng bốn cái bình. Các điểm của A nằm trên một đường nằm ngang, các điểm của B nằm trên một đường đi lên. Cả hai đường đều bịa ra cho cuốn sách này. Chỗ một đường gặp trục ở bên trái là chỗ không có dung dịch đệm.
:::

*Nằm ngang.* Chỉ các proton tự do là quan trọng. Acid nào tạo ra chúng cũng như nhau.

*Đi lên.* Chính acid HA mang proton của nó đến ngọn đèo. Độ dốc của đường thẳng là $k_\mathrm{HA}$. Khi lượng đệm bằng 0 vẫn còn lại một phần, và đó là tổng của mọi con đường khác ở pH này.

::: definition def:nbr-specific (Xúc tác acid đặc trưng) {lean="none: một cái tên cho một loại phương trình tốc độ"}
Trong **xúc tác acid đặc trưng**, tốc độ phụ thuộc vào nồng độ của $\ce{H3O+}$, và không acid nào khác trong dung dịch có số hạng riêng.
:::

::: definition def:nbr-general (Xúc tác acid tổng quát) {lean="none: một cái tên cho một loại phương trình tốc độ"}
Trong **xúc tác acid tổng quát**, mỗi acid HA trong dung dịch có số hạng riêng $k_\mathrm{HA}[\mathrm{HA}]$ trong phương trình tốc độ.
:::

Hai cái tên này đã cũ, và chúng không dễ nhớ. *Đặc trưng* nghĩa là: chỉ một acid, acid mà nước tạo ra. *Tổng quát* nghĩa là: các acid nói chung. Với base cũng có hai từ như thế.

Bây giờ hãy nhìn lại dòng bạn đã đánh dấu ở phần dự đoán. Câu trả lời thứ nhất thuộc về xúc tác đặc trưng. Hai câu kia là xúc tác tổng quát, với điểm xuất phát khác nhau. Nếu các con đường khác chẳng là gì bên cạnh HA, thì lượng đệm gấp đôi làm tốc độ gấp đôi. Nếu không phải vậy, tốc độ tăng nhưng không gấp đôi.

::: example ex:nbr-buffer (Bốn cái bình và một đường thẳng)
Một phản ứng mô hình chạy trong bốn cái bình có cùng một pH. Dạng acid của dung dịch đệm là 0,02; 0,04; 0,06 và 0,08 mol/L. Đồng hồ cho $k_\mathrm{obs}$ = 1,4; 1,8; 2,2 và 2,6, mỗi số nhân với $10^{-3}$ trên giây.

*Độ dốc.* Từ bình này sang bình kế tiếp, nó tăng $0{,}4 \times 10^{-3}$ trên giây cho 0,02 mol/L. Vậy $k_\mathrm{HA} = 0{,}4 \times 10^{-3}/0{,}02 = 0{,}020$ L/(mol s).

*Điểm xuất phát.* Từ bình thứ nhất hãy lùi một bước: $1{,}4 - 0{,}4 = 1{,}0$, tức là $1{,}0 \times 10^{-3}$ trên giây khi không có dung dịch đệm.

*Ý nghĩa.* Đây là xúc tác tổng quát. Trong bình thứ tư, acid làm $1{,}6/2{,}6$, tức là 62 phần trăm công việc. Ai chỉ đo bình này rồi gọi tốc độ của nó là "tốc độ ở pH 5" thì sai 2,6 lần.
:::

## Trước, hay trong lúc? {#sec:nbr-first-or-during}

Vì sao phản ứng này hỏi ai mang proton đến, còn phản ứng kia thì không? Hãy nghĩ đến một cánh cửa. Trong trường hợp thứ nhất, có người đã mở nó từ lâu trước khi bạn đến. Bạn thấy cửa mở hay đóng, và bạn không biết ai đã mở. Trong trường hợp thứ hai, có người mở nó *trong lúc* bạn đi qua. Khi ấy, ai cầm tay nắm cửa là điều quan trọng.

::: figure fig:nbr-two-mechanisms {fig=o3-12-proton-first-or-proton-during width=1}
Hai phản ứng cần một proton. Ở trên là một acetal: proton đến và đi nhanh, rồi liên kết mới đứt chậm. Ở dưới là α-methoxystyrene, một alkene có một nguyên tử oxygen cạnh liên kết đôi: proton đi đến carbon, và chính việc này là giai đoạn chậm. Mỗi mũi tên là một cặp electron.
:::

Ở phần trên của @fig:nbr-two-mechanisms, proton đến *trước*. Nó ngồi trên nguyên tử oxygen trong một cân bằng nhanh, và giai đoạn chậm đến sau. pH định ra phần phân tử có proton. Trên ngọn đèo có phân tử và một proton, còn kẻ mang cũ đã đi từ lâu. Vì thế ta được xúc tác đặc trưng.

Ở phần dưới, proton đến *trong lúc* giai đoạn chậm diễn ra. Trên ngọn đèo nó nằm giữa hai chủ, nguyên tử carbon và nguyên tử oxygen của acid. Vậy acid là một phần của ngọn đèo. Acid mạnh nhường proton dễ hơn acid yếu, và mỗi acid có hằng số riêng. Vì thế ta được xúc tác tổng quát.

Phản ứng ở dưới là một phản ứng đã đo. J. P. Richard và Kathleen Williams đo tốc độ của nó với α-methoxystyrene và năm acid trong nước ở 25 °C [@richard2007]. Các sản phẩm là một ketone và một alcohol. Hãy lấy một dung dịch ở pH 4,60. Hằng số cho $\ce{H3O+}$ là 85 L/(mol s), còn cho ethanoic acid (acetic acid) là 0,13. Proton tự do giúp tốt hơn 650 lần. Nhưng nó có quá ít:
$$ 85 \times 10^{-\qty{4.60}{}} = \qty{0.0021}{}\ \mathrm{s}^{-1}, \qquad \qty{0.13}{} \times \qty{0.10}{} = \qty{0.013}{}\ \mathrm{s}^{-1}\ \text{với 0,10 mol/L ethanoic acid.} $$
Acid yếu làm được gấp sáu lần acid mạnh. "Xúc tác acid" và "pH thấp" không phải là một.

Ở đây cần một dòng về mối nguy. Ethanoic acid không lẫn nước gây bỏng da và mắt, và nó bắt lửa [@pubchem2026]. Chúng tôi không tìm thấy dòng cảnh báo nào cho α-methoxystyrene, và điều đó không có nghĩa là nó vô hại. Ta cần các hằng số tốc độ của nó, không cần chính chất ấy.

## Nửa nào của dung dịch đệm? {#sec:nbr-which-half}

Một dung dịch đệm có hai nửa, acid và base của nó. Khi thêm dung dịch đệm, bạn thêm cả hai. Vậy một đường đi lên cũng có thể là công của *base*. Làm sao tìm ra?

Hãy làm lại phép thử ở một pH khác.

::: figure fig:nbr-three-ph {fig=o3-12-buffer-lines-at-three-ph width=1}
Hằng số tốc độ theo *toàn bộ* lượng đệm, acid cộng với base, ở ba giá trị pH. Bên trái là một phản ứng được nửa acid giúp: đường dốc nhất là ở nơi phần lớn lượng đệm là acid. Bên phải là một phản ứng được nửa base giúp. Các hằng số là mô hình; dung dịch đệm có p$K_\mathrm{a}$ 5,0.
:::

Trục của @fig:nbr-three-ph ghi toàn bộ lượng đệm. Ở pH thấp phần lớn là acid, ở pH cao phần lớn là base. Nếu các đường dốc hơn về phía pH thấp, thì acid là chất giúp sức. Nếu chúng dốc hơn về phía pH cao, thì đó là base. Và nếu độ dốc như nhau ở mọi pH, thì hai nửa giúp tốt ngang nhau.

Đôi khi cần cả hai cùng lúc, một nửa cho một proton và một nửa nhận một proton. Khi đó phương trình tốc độ có một số hạng với $[\mathrm{HA}][\mathrm{A}^-]$, và đường không còn thẳng nữa. Nó cong lên.

## Bốn thứ làm hỏng phép thử {#sec:nbr-spoil}

Phép thử trông dễ, nhưng có bốn cách để tự lừa mình.

::: figure fig:nbr-salt {fig=o3-12-salt-spoils-the-test width=1}
Một phản ứng, ba cách làm phép thử. Ở hàng thứ nhất, nhiều đệm hơn cũng có nghĩa là nhiều ion hơn, và đường đi lên vì một lí do sai. Ở hàng thứ hai, một muối không làm gì khác bù cho đủ ion, để mọi bình có lượng ion như nhau. Hàng thứ ba cho thấy pH trượt đi một chút từ bình này sang bình khác. Các con số là mô hình.
:::

*Nhiều ion hơn.* Dung dịch đệm mang theo ion, và ion làm đổi tốc độ của mọi phản ứng giữa các chất tham gia mang điện (@law:cro-salt). Vì vậy các nhà hoá học thêm một muối không tham gia, cho đến khi mọi bình có cùng lượng ion. Trong các thí nghiệm với α-methoxystyrene, muối ấy là potassium chloride, và lực ion bằng 1,0 mol/L trong mọi bình.

*pH trượt đi.* Khi có nhiều ion hơn, p$K_\mathrm{a}$ của dung dịch đệm cũng dời, và pH dời theo. Vì vậy bạn đo pH trong từng bình. Đừng lấy nó từ nhãn.

*Quá ít.* Nếu HA thêm 5 phần trăm mà đồng hồ của bạn chỉ đúng đến 5 phần trăm, bạn thấy một đường nằm ngang và viết "đặc trưng". Nhưng đường nằm ngang chỉ nói "$k_\mathrm{HA}$ nhỏ hơn chừng này". Hãy nói rõ chừng nào.

*Dung dịch đệm không hợp.* Có những base không chỉ nhận một proton. Chúng tự tấn công phân tử, như một chất tham gia chứ không phải chất giúp sức. Đôi khi sản phẩm khác đi, và khi ấy bạn phát hiện ra. Thường thì không, vì sau đó nước mở phần mới gắn vào, và cuối cùng bạn vẫn có những sản phẩm như khi có chất giúp sức. Khi ấy chỉ có chất ở giữa mới cho thấy điều đó. Hoặc bạn lấy một base có những nhóm chen chúc, nhận được proton mà không tấn công được.

::: figure fig:nbr-stepwise {fig=o3-12-buffer-test-by-step width=1 interactive=buffer-test-by-step}
Phép thử, từng bước một. Trên giấy: các điểm sau hai, ba và bốn bình, cùng với dải các đường thẳng vẫn còn khớp. Trên màn hình, bạn pha hết bình này đến bình khác và thấy dải ấy hẹp lại. Các hằng số tốc độ là của @ex:nbr-buffer, với sai số 5 phần trăm.
:::

Với hai bình, bạn muốn vẽ đường thẳng nào cũng được. Trong @fig:nbr-stepwise bạn thấy bình thứ ba và thứ tư dùng để làm gì.

## Phép thử loại bỏ điều gì {#sec:nbr-what-out}

Hãy nói như ở Chương 1, với "loại bỏ" và "phù hợp với".

Một đường *đi lên* loại bỏ ý nghĩ rằng proton chỉ ngồi sẵn ở đó trước giai đoạn chậm và không có gì khác giúp sức. Một đường *nằm ngang* phù hợp với "proton đến trước". Nhưng nó cũng phù hợp với một điều khác: proton có thể đến trong giai đoạn chậm, và $\ce{H3O+}$ làm việc ấy giỏi hơn acid yếu của bạn đến mức bạn không thấy được acid yếu. Ở mục sau bạn sẽ học khi nào điều đó phải xảy ra.

Và một đường đi lên cũng không nói "acid cho proton của nó trong giai đoạn chậm". Có một người anh em sinh đôi. Trước hết $\ce{H+}$ ngồi vào thật nhanh, rồi *base* $\ce{A-}$ lấy đi một proton khác trong giai đoạn chậm. Hãy đếm các nguyên tử trên ngọn đèo: phân tử, $\ce{H+}$ và $\ce{A-}$. Gộp lại, đó là phân tử và HA. Hai con đường, một phương trình tốc độ. Ở Chương 1 bạn đã gặp những cặp sinh đôi như thế, và chỉ một thí nghiệm khác mới tách được chúng (@exr:nbr-twins).

## Trước khi bạn đi tiếp {#sec:nbr-check-two}

::: figure fig:nbr-check-buffer {fig=o3-12-check-general-or-specific width=1}
Ba phản ứng mô hình, mỗi phản ứng trong hai dung dịch đệm có cùng pH. Điểm đặc: ethanoic acid. Điểm rỗng: một dung dịch đệm có acid mạnh hơn.
:::

::: check chk:nbr-buffer
1. Trong ba phản ứng của @fig:nbr-check-buffer, phản ứng nào là tổng quát và phản ứng nào là đặc trưng? Hãy nhìn cả hai dung dịch đệm.
2. Ở phản ứng B, hai đường bắt đầu từ cùng một chỗ. Vì sao phải như vậy?
3. Ở phản ứng C, hai đường bắt đầu từ hai chỗ khác nhau. Điều gì đã sai?
4. Ở pH 5, một phản ứng cần 0,1 mol/L dung dịch đệm để tốc độ gấp đôi. Bạn làm gì nếu có người hỏi "tốc độ ở pH 5"?
:::
