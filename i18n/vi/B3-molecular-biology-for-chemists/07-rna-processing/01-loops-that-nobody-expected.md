---
title: Những cái vòng không ai ngờ tới
source: content/B3-molecular-biology-for-chemists/07-rna-processing/01-loops-that-nobody-expected.md
source_hash: a6ded26e
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu muốn biết một lời nhắn đến từ phần nào của một gen, bạn có thể hỏi chính lời nhắn. Nó có các chữ của một mạch của gen, vì vậy nó ghép đôi với mạch kia. Hãy đặt hai thứ cạnh nhau, và mỗi chữ sẽ tìm ra bạn của mình. Ý tưởng là thế, và nó không cần gì hơn Chương 1.

## Một bức hình từ năm 1977 {#sec:rnp-picture-1977}

Năm 1977 hai nhóm đã làm việc này, một nhóm quanh Phillip Sharp và một nhóm quanh Richard Roberts. Họ dùng lời nhắn do một virus làm ra, vì thứ ấy có rất sẵn. Susan Berget, Claire Moore và Sharp nhìn các cặp bằng kính hiển vi điện tử, và Louise Chow cùng Thomas Broker ở nhóm của Roberts cũng làm như vậy [@wikipediarnasplicing2026; @wikipediasharp2026]. Ở đó, một mạch nucleic acid trông như một sợi chỉ, và một mạch kép trông như một sợi dày hơn.

Người ta chờ đợi một sợi dày với hai cái đuôi mảnh. Thứ họ thấy là một sợi dày mà từ đó có những vòng mảnh lồi ra. Lời nhắn bám vào gen ở một chỗ, rồi ở một chỗ khác cách xa đó, rồi ở chỗ thứ ba. Ở giữa là những đoạn gen mà lời nhắn không có gì để đáp lại. Vì vậy gen đi ra thành một cái vòng rồi quay về.

::: figure fig:rnp-loops {fig=b3-07-loops-of-1977 width=1}
Bức hình có nghĩa gì. Lời nhắn ghép đôi với gen ở ba chỗ. Phần gen nằm giữa các chỗ ấy không có bạn, và nó lồi ra thành vòng. Đây là hình của chúng tôi, vẽ theo ý của các bức hình, không phải bản sao của bức nào.
:::

Lời nhắn đầu tiên thuộc loại này có bốn mảnh [@berget1977]. Chúng đến từ những chỗ cách xa nhau trên DNA. Nhưng trong lời nhắn, chúng là láng giềng, không có khe hở. Hãy đưa ngón tay đi theo @fig:rnp-loops, một lần dọc theo lời nhắn và một lần dọc theo gen. Với ba mảnh thì bạn được mấy vòng? Hai. Mỗi vòng là một đoạn có trong gen mà không có trong lời nhắn.

Đoạn ấy chưa bao giờ được chép, hay nó đã được chép rồi bị lấy ra? Bức hình không nói. Nhưng một nhân chứa nhiều chuỗi RNA dài hơn hẳn các lời nhắn ở bên ngoài. Bây giờ chúng có nghĩa: những chuỗi dài ấy là thứ người ta có *trước* nhát cắt. Sharp và Roberts được giải Nobel năm 1993 cho các gen bị chia khúc [@wikipediasharp2026].

Walter Gilbert đặt tên cho các mảnh năm 1978 [@wikipediaintron2026]. Hai cái tên nghe na ná nhau, vì vậy hãy nhớ một mẹo. Các *ex*on ra khỏi nhân cùng với lời nhắn, như *ex*it là lối ra, còn các *in*tron ở lại bên trong, như *in* là trong.

::: definition def:rnp-intron (Intron) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **intron** là một đoạn của gen được chép thành RNA rồi bị cắt bỏ. Nó không có trong lời nhắn đã xong.
:::

::: definition def:rnp-exon (Exon) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **exon** là một đoạn của gen vẫn còn trong lời nhắn đã xong. Nó có thể chứa văn bản cho một protein, hoặc một phần của lời nhắn nằm trước hay sau văn bản ấy.
:::

Câu thứ hai về exon là câu quan trọng. Nhiều người nghĩ rằng exon là văn bản cho một protein. Gen của chúng ta cho thấy ngay rằng không phải thế.

## Gen insulin trong năm mảnh {#sec:rnp-five-pieces}

::: figure fig:rnp-insulin {fig=b3-07-insulin-with-introns width=1}
Gen insulin vẽ đúng tỉ lệ. Các hộp là ba exon, và phần đậm của chúng chứa văn bản cho protein. Các vạch mảnh là hai intron.
:::

Gen có 1431 chữ. Các chữ từ 1 đến 42 là exon 1, từ 43 đến 221 là intron 1, từ 222 đến 425 là exon 2, từ 426 đến 1212 là intron 2, và từ 1213 đến 1431 là exon 3 [@ensemblinsulin2026]. Văn bản cho protein bắt đầu bằng ATG ở chữ 239 (@fig:tfp-gene-of-insulin). Vậy exon 1 không có chút văn bản nào. Nó là một mảnh phía trước của lời nhắn, và nó ở lại vì về sau một cỗ máy ngồi xuống ở đó.

::: example ex:rnp-insulin-cut (Bao nhiêu phần của gen được đọc)
Intron 1 có $221 - 43 + 1 = 179$ chữ, và intron 2 có $1212 - 426 + 1 = 787$. Lời nhắn có
$$ 1431 - 179 - 787 = 465 $$
chữ. Đó là $465/1431 = 0{,}325$, tức là 32 phần trăm của bản chép. Phần còn lại, 966 chữ, được làm ra rồi vứt đi.

*Nhìn lại.* Ba exon có $42 + 204 + 219 = 465$ chữ. Bạn có quên số "+ 1" không? Từ chữ 43 đến chữ 221 có 179 chữ chứ không phải 178, cũng như từ thứ Hai đến thứ Tư là ba ngày.
:::

Gen của chúng ta nhỏ và có những intron nhỏ. Một gen người trung bình dành cho protein có khoảng mười intron, mỗi intron khoảng 6000 chữ [@wikipediahumangenome2026]. Intron lớn nhất mà chúng tôi đọc thấy là của một loài ruồi. Nó có ít nhất 3,6 triệu chữ, và cỗ máy chép nó cần ba ngày [@wikipediaintron2026]. Những intron ngắn nhất trong gen người có khoảng 30 chữ [@piovesan2019].

::: example ex:rnp-share-of-the-genome (Còn lại gì của ba tỉ chữ)
Có khoảng 20 000 gen người dành cho protein, và văn bản cho một protein có khoảng 1300 chữ. Văn bản này chiếm bao nhiêu phần của một bộ gen?
$$ \frac{\qty{20000}{} \times 1300}{\qty{3.055}{} \times 10^{9}} = \frac{\qty{2.6}{} \times 10^{7}}{\qty{3.055}{} \times 10^{9}} = \qty{0.0085}{} , $$
tức là khoảng 0,9 phần trăm. Các nguồn nói từ 1 đến 2 phần trăm [@wikipediahumangenome2026]. Vậy hai con số tròn của chúng ta có độ lớn đúng, và có lẽ hơi nhỏ. Các intron chiếm nhiều hơn gấp nhiều lần, vì chúng dài như thế.
:::

## Một intron bắt đầu ở đâu? {#sec:rnp-borders}

Một cỗ máy biết cắt phải biết cắt ở đâu. Vậy hãy nhìn các chữ ở bốn ranh giới của gen chúng ta.

::: figure fig:rnp-borders {fig=b3-07-borders-of-an-intron width=1}
Các chữ ở hai đầu của cả hai intron, lấy từ gen insulin. Mỗi intron bắt đầu bằng GT và kết thúc bằng AG.
:::

Cả hai intron bắt đầu bằng GT và kết thúc bằng AG. Trong RNA thì đó là GU và AG. Hơn 99 trong 100 intron của các lời nhắn đều như vậy [@wikipediarnasplicing2026]. Trước đoạn cuối một chút thường có một đoạn nhiều chữ C và T. Bạn thấy được nó trong @fig:rnp-borders, trước AG cuối cùng.

Vậy đó có phải là quy tắc không: tìm GT, tìm AG, rồi cắt? Hãy đếm trước đã.

::: example ex:rnp-gt-and-ag (Bảy mươi lần GT)
Trong một văn bản 1431 chữ, GT đứng bao nhiêu lần do ngẫu nhiên? Có 1430 chỗ mà một cặp chữ liền nhau có thể bắt đầu. Với bốn chữ thường gặp như nhau, một trong $4 \times 4 = 16$ chỗ ấy là GT:
$$ \frac{1430}{16} = 89 . $$
Chúng tôi đã đếm trong gen insulin. GT đứng ở đó 70 lần, và AG 107 lần. Cỗ máy dùng hai lần mỗi thứ.

Hãy lấy mỗi GT với mỗi AG ở phía sau nó, và chỉ giữ những đoạn từ 30 chữ trở lên. Trong gen nhỏ này có 3272 đoạn như thế. Hai trong số đó là intron.
:::

::: figure fig:rnp-everywhere {fig=b3-07-gt-and-ag-everywhere width=1}
Cả 70 chỗ có GT và cả 107 chỗ có AG dọc theo gen insulin. Bốn chỗ được dùng thì nổi bật lên. Một chương trình đã đếm từ văn bản của gen.
:::

GT và AG là cần, và chúng không đủ. Cỗ máy đọc thêm vài chữ quanh mỗi ranh giới, nó đọc đoạn C và T, và nó cần một chữ A nhất định ở giữa. Chữ A này có một vai lớn trong mục sau. Tất cả đều là những dấu hiệu yếu, và không dấu hiệu nào một mình quyết định được. Cỗ máy ghép chúng lại, và thỉnh thoảng nó sai. Đó là một cuộc đi tìm người bạn khớp hơn những kẻ khác một chút. Bạn đã biết kiểu tìm này từ chính các chữ.

Có một điều mà bạn không đọc được từ các văn bản, dù bạn có cả hai, gen và lời nhắn của nó. Trong gen của chúng ta, exon 1 kết thúc bằng CAG, và intron 1 cũng kết thúc bằng CAG. Vậy nhát cắt nằm ở đâu? Bạn có thể dời cả hai ranh giới sang trái một, hai hoặc ba chữ, và lời nhắn vẫn ra như thế. Bốn cặp ranh giới giải thích cùng một mối nối. Chỉ có quy tắc GT và AG chọn ra một trong số đó.

::: check chk:rnp-find-the-intron
::: figure fig:rnp-check-find {fig=b3-07-check-find-the-intron width=1}
Một mẩu của một gen, và dưới nó là lời nhắn đến từ mẩu ấy. Đặt ra cho trang này, và quá ngắn so với một intron thật.
:::

1. Trong @fig:rnp-check-find, những chữ nào là intron?
2. GT đứng bao nhiêu lần trong mẩu của gen, và AG bao nhiêu lần?
3. Có người nói rằng intron bắt đầu sớm hơn một chữ và cũng kết thúc sớm hơn một chữ. Lời nhắn có cho người ấy biết là mình sai không?
:::
