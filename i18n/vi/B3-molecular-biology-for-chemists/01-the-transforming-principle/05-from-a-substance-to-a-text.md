---
title: Từ một chất đến một văn bản
source: content/B3-molecular-biology-for-chemists/01-the-transforming-principle/05-from-a-substance-to-a-text.md
source_hash: b8d91e9f
translator: agent:vi-2026-12
reviewed_by: ""
---

Cứ cho rằng gen là DNA. Khi ấy DNA phải làm được ba việc ở mục đầu tiên: bền, chép lại được, và có nhiều loại. Năm 1944, chưa ai nói được bằng cách nào. Chín năm sau, ai cũng thấy được chỉ bằng một cái nhìn. Trước đó phải có hai thứ: một lần đếm và một hình dạng.

## Những cặp bằng nhau {#sec:tfp-equal-pairs}

Erwin Chargaff là một trong những người chuyển sang DNA vì bài báo năm 1944 [@cobb2016]. Nhóm của ông tách DNA của nhiều sinh vật thành các base rồi đếm chúng. Nếu kiểu cấu tạo của Levene là đúng thì trong mẫu nào mỗi base cũng phải chiếm một phần tư.

::: law law:tfp-equal-pairs (Những cặp bằng nhau) {lean="none: một quy tắc rút ra từ các tỉ lệ đo được"}
Trong DNA có hai mạch, tỉ lệ của A bằng của T, và tỉ lệ của G bằng của C, trong phạm vi sai số của phép đo. Tỉ lệ chung của G và C thì không cố định. Nó khác nhau giữa loài này và loài khác.
:::

::: figure fig:tfp-equal-pairs {fig=b3-01-equal-pairs width=1}
Tỉ lệ của A theo T, và của G theo C, trong DNA của bốn sinh vật. Trên đường thẳng, hai tỉ lệ bằng nhau. Dấu cộng nét đứt là nơi mọi điểm sẽ nằm, nếu DNA là cùng bốn chữ lặp đi lặp lại. Số liệu của một bài báo năm 1952, theo một trang bách khoa toàn thư.
:::

Trong DNA người, họ tìm thấy 29,3 phần trăm A và 30,0 phần trăm T, 20,7 phần trăm G và 20,0 phần trăm C [@wikipediachargaff2026]. Hãy nhìn @fig:tfp-equal-pairs theo hai bước. Thứ nhất, các điểm nằm *trên đường thẳng*. Có gì đó khiến A và T đi thành cặp. Thứ hai, chúng không nằm *ở dấu cộng*. Vậy kiểu cấu tạo mỗi chữ một lần đã bị loại. Và mỗi loài có những tỉ lệ khác nhau. Rốt cuộc thì phân tử buồn tẻ ấy có điều để nói.

Bước thứ nhất phải chờ đến năm 1953 mới có lời giải thích. James Watson và Francis Crick dựng một mô hình có hai mạch, trong đó A đứng đối diện với T và G đứng đối diện với C [@watson1953]. Khi ấy các tỉ lệ bằng nhau không còn là câu đố, mà chỉ là chuyện đếm cặp (@thm:dna-equal-shares).

## Ba việc, một hình dạng {#sec:tfp-three-jobs-done}

::: figure fig:tfp-short-helix {fig=b3-01-turn-short-helix interactive=turn-short-helix width=1}
Mười hai cặp của tinh thể 1BNA. Các quả cầu lớn là những nguyên tử phosphorus. Trên màn hình, bạn xoay được nó. Hãy tìm phosphorus khi nhìn từ bên cạnh và từ trên xuống.
:::

Bây giờ hãy trở lại @fig:tfp-three-jobs và đánh dấu từng việc.

*Nó bền.* Các nguyên tử phosphorus nằm ở bên ngoài và mang điện tích, còn các chữ nằm ở bên trong (@fig:tfp-short-helix). Chỗ nối không có nhóm nào ở ngay bên cạnh tấn công nó, như ở RNA. DNA cũng đứt, nhưng theo những đường chậm hơn (@sec:dna-rna-breaks). *Nhưng bền không có nghĩa là không bao giờ đổi.* Tế bào giữ cho văn bản sạch lỗi bằng cách nào là chuyện của riêng một chương, Chương 5.

*Nó chép lại được.* Có một mạch thì bạn viết được mạch kia. Vậy hãy tách hai mạch ra, và mỗi mạch là một cái khuôn cho một mạch bạn mới. Tế bào làm việc này thế nào mà hầu như không sai là Chương 4.

*Nó có nhiều loại.* Khung chuỗi ở đâu cũng như nhau, và cặp nào trong bốn cặp cũng nằm vừa vào cùng một bề rộng. Vậy thứ tự là tuỳ ý. Vẻ buồn tẻ lạ lùng của DNA hoá ra là thế: một phân tử có hình dạng không phụ thuộc vào điều được viết trong đó. Một trang giấy vẫn lớn ngần ấy, dù trên đó viết gì.

Hãy dừng lại một chút để thấy điều gì vừa xảy ra. Năm 1940, người ta đi tìm một phân tử có hình dạng tài tình. Họ tìm thấy một phân tử có hình dạng đơn giản và thứ tự tuỳ ý. Cái tài tình không nằm ở phân tử mà nằm ở *văn bản*.

## Ta gọi cái gì là gen {#sec:tfp-what-is-a-gene}

::: definition def:tfp-gene (Gen) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Gen** là một đoạn DNA mà tế bào chép thành RNA, và RNA ấy có công dụng: làm lời nhắn cho một protein, hoặc tự nó là một công cụ.
:::

::: definition def:tfp-genome (Bộ gen) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bộ gen** của một sinh vật là toàn bộ DNA trong một bộ nhiễm sắc thể của nó, gồm các gen và mọi thứ nằm giữa chúng. Ở virus, bộ gen có thể là RNA.
:::

Một câu có giới hạn, như chúng tôi đã hứa. Giới hạn nằm ở đâu? *Từ này có trước chất này.* Johannsen muốn nói đến một đơn vị được di truyền. Trong những năm 1940, đó là "một gen, một enzyme". Từ những năm 1960, sách còn tính cả những đoạn mà RNA của chúng làm việc không cần protein. *Các mép không rõ.* Gần một gen có những chỗ bật và tắt nó, và phần lớn sách không tính các chỗ ấy vào gen. Một đoạn có thể cho nhiều hơn một lời nhắn. Vì vậy một cuốn giáo trình nói rằng không định nghĩa nào hoàn toàn thoả đáng, và một trang bách khoa toàn thư dẫn lại câu ấy [@wikipediagene2026]. Chúng tôi dùng câu ở trên, và khi nó không khớp thì chúng tôi sẽ nói ra.

Trong hoá học, những từ tốt cũng gặp chuyện này. "Acid" và "sự oxi hoá" đều đã đổi nghĩa theo cách ấy.

## Gen của cuốn sách này {#sec:tfp-gene-of-the-book}

Có một gen đi cùng bạn suốt cả tập. Đó là gen insulin của người, và insulin là protein nhỏ có ba cầu lưu huỳnh trong Tập B1 (@sec:pep-insulin). Gen này có 1431 chữ. Ngắn thế thì một trang của cuốn sách này chứa đủ.

::: figure fig:tfp-gene-of-insulin {fig=b3-01-gene-of-insulin width=1}
Gen insulin vẽ đúng tỉ lệ, 1431 chữ từ trái sang phải. Các ô là những mảnh ở lại trong lời nhắn, và phần đậm của chúng là văn bản cho protein. Các đường mảnh bị cắt bỏ.
:::

Bạn thấy gì trong @fig:tfp-gene-of-insulin? Các phần đậm cộng lại có 333 chữ, chưa đến một phần tư của gen. Chúng nói cách dựng một chuỗi gồm 110 amino acid, ba chữ cho mỗi amino acid và ba chữ cho lệnh "dừng". Phần còn lại của các ô đi cùng lời nhắn nhưng không được đọc thành protein. Còn các đường mảnh, tức các *intron*, thì được chép ra rồi bị cắt bỏ. Intron dài nhất có 787 chữ, hơn một nửa gen. Vì sao tế bào lại làm một việc như thế? Chương 7 kể việc ấy diễn ra thế nào, và nói thật rằng người ta biết được gì về lí do.

::: figure fig:tfp-where-the-gene-lies {fig=b3-01-where-the-gene-lies width=1}
Ba lần nhìn nhiễm sắc thể 11, lần sau gần hơn lần trước. Đường cuối cùng là gen trong @fig:tfp-gene-of-insulin.
:::

Nó ở đâu? Gần một đầu của nhiễm sắc thể 11, cách chóp khoảng 2,16 triệu chữ [@ensemblinsulin2026]. Cả nhiễm sắc thể có khoảng 135 triệu cặp [@wikipediachromosome112026]. Vậy gen này là một phần 94 000 của một nhiễm sắc thể trong người bạn. Nếu nhiễm sắc thể là một con đường dài 135 km thì gen là một đoạn dài 1,4 m bên đường. *Trong tế bào, làm sao có thứ gì tìm ra nó ở đó?* Hãy giữ câu hỏi này. Đó là Chương 3.

Gần như mỗi tế bào trong cơ thể bạn đều mang gen này, hai bản, mỗi bản từ cha hoặc mẹ. Tế bào ở mắt bạn có nó, và tế bào da cũng có. Phần lớn chúng không bao giờ đọc nó. Chỉ một số tế bào trong tuỵ mới đọc. Một gen có ở đó và một gen được đọc là hai chuyện khác nhau.

::: check chk:tfp-find-the-end
::: figure fig:tfp-check-end {fig=b3-01-check-find-the-end width=1}
Những chữ đầu tiên của văn bản cho insulin, viết thành hai mạch. Hai trong bốn đầu đã mất dấu.
:::

1. Ở chỗ a và chỗ b phải ghi dấu nào?
2. Hãy đọc mạch dưới từ đầu 5′ của nó. Nó ghi gì?
3. Một người bạn nói: "Gen là mạch trên, còn mạch dưới chỉ là bao bì." Bạn sẽ trả lời thế nào?
:::
