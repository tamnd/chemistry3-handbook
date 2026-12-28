---
title: Một hoa văn không ai đặt hàng
source: content/B3-molecular-biology-for-chemists/14-crispr/01-a-pattern-nobody-ordered.md
source_hash: 96838ec1
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần lớn các khám phá trong cuốn sách này bắt đầu bằng một câu hỏi. Khám phá này bắt đầu bằng câu trả lời cho một câu hỏi mà chưa ai đặt ra.

## Năm lần như nhau {#sec:cpr-five-times}

Yoshizumi Ishino và các đồng nghiệp muốn biết một gen của *E. coli*. Họ đọc 1664 chữ, với gen ấy nằm ở giữa [@ishino1987]. Vào những năm đó, đây là một công việc dài. Sau chỗ kết thúc của gen có một đoạn văn bản. Rồi đến 32 chữ khác, rồi lại *đúng* đoạn ấy. Tất cả nó xuất hiện năm lần [@ishino2018].

::: figure fig:cpr-repeats {fig=b3-14-repeats-and-texts width=1}
Các đoạn lặp và những văn bản nằm giữa chúng. Phía trên là sơ đồ: khối xám luôn là cùng một văn bản, còn mỗi đoạn màu là một văn bản khác. Phía dưới là một đoạn lặp tự đặt ra cùng với mạch kia của nó. Các chữ đậm ở hai đầu đọc như nhau trên cả hai mạch, nên một mạch có thể gập lại và ghép đôi với chính nó.
:::

Hoa văn này có ba điều lạ, và nên nói chúng ra thật chậm.

- **Các bản giống nhau.** Một văn bản ngẫu nhiên không lặp lại một đoạn dài thế này. Lát nữa bạn sẽ tính điều đó.
- **Các khoảng cách bằng nhau.** Giữa hai bản liền nhau luôn có 32 chữ. Những bản sinh ra do tình cờ thì sẽ không giữ khoảng cách.
- **Các văn bản ở giữa đều khác nhau.** Vậy dù cái gì giữ khoảng cách, nó cũng không quan tâm đến những chữ này. Hoặc là nó quan tâm đến từng chữ một.

Còn một điều thứ tư. Hai đầu của một đoạn lặp khớp với nhau, như trong @fig:cpr-repeats. Hãy đọc mạch trên từ đầu 5′ của nó, rồi đọc mạch dưới từ đầu 5′ của chính mạch ấy: cả hai bắt đầu bằng cùng những chữ. Chúng ta gọi một văn bản như thế là một palindrome, tuy đây là một loại đặc biệt. Một từ như "nên" thì đọc xuôi hay ngược trên một dòng đều như nhau. Ở đây bạn phải đổi dòng.

Một mạch có văn bản như thế gập lại trên chính nó, và năm 1987 điều này gây rắc rối. Các chữ được đọc bằng cách để một polymerase chép chúng ở 37 °C. Ở những chỗ bị gập, enzyme dừng lại, và việc đọc bị hỏng. Vì vậy đoạn ngắn này mất vài tháng. Năm 2018, Ishino viết rằng ngày nay có thể đọc đúng đoạn ấy trong một ngày, với một enzyme làm việc ở 72 °C [@ishino2018]. Ở nhiệt độ này, nếp gấp mở ra. Bạn đã biết một enzyme như thế từ Chương 12.

Các tác giả đưa hoa văn này vào phần cuối của bài báo, dù không ai hiểu nó. Rồi họ làm tiếp với gen của mình. Đó có phải là một chỗ yếu không? Không, đó là làm việc tốt. Họ đã giữ lại một sự kiện mà lúc ấy chưa có chỗ nào để xếp.

Năm 1993, người ta tìm thấy cùng loại hoa văn ấy ở một cổ khuẩn sống trong nước mặn. Về sau ngày càng nhiều bộ gen được đọc, và nó hiện ra hết lần này đến lần khác, ở nhiều vi khuẩn và ở phần lớn cổ khuẩn [@ishino2018; @wikipediacrispr2026]. Một thứ xuất hiện một lần thì có thể là tình cờ. Một thứ xuất hiện ở những sinh vật khác nhau đến thế thì phải có ích lợi gì đó, hoặc có một cách lan truyền tốt. Nó được đặt tên.

::: definition def:cpr-crispr (CRISPR) {lean="none: một định nghĩa, không có gì để chứng minh"}
**CRISPR** là chữ viết tắt của *clustered regularly interspaced short palindromic repeats*, nghĩa là "các đoạn lặp ngắn, đối xứng, tụ thành cụm và cách đều nhau". Đó là một chỗ trong DNA của nhiều vi khuẩn và cổ khuẩn, nơi một văn bản ngắn lặp lại ở những khoảng cách bằng nhau, với một văn bản ngắn khác nhau giữa mỗi hai đoạn lặp.
:::

Ở phần lớn các loài, đoạn lặp có từ 28 đến 37 cặp [@wikipediacrispr2026]. Hãy để ý cái tên làm gì. Nó mô tả các *đoạn lặp* bằng bốn từ, và nó không nói gì về các văn bản nằm giữa. Cái tên cho thấy hồi đó người ta nhìn vào đâu.

## Ba cách giải thích {#sec:cpr-three-explanations}

Hãy đặt mình vào năm 2000. Bạn biết hoa văn này và không biết gì khác. Bạn sẽ có những ý nào? Đây là ba ý. Chúng tôi sắp xếp chúng cho trang này, còn người thời đó có nhiều ý hơn.

::: figure fig:cpr-explanations {fig=b3-14-three-explanations width=1}
Ba ý cho một hoa văn, và mỗi ý dự đoán điều gì. Ý nào dự đoán nhiều nhất thì cũng dễ bị bác bỏ nhất.
:::

*Đó là một trục trặc khi sao chép.* Một đoạn DNA đã bị chép nhiều lần, như vẫn xảy ra ở nơi khác trong các bộ gen. Khi đó các đoạn lặp là dấu vết còn lại của một trục trặc. Ý này khó đứng vững trước những khoảng cách bằng nhau và trước số loài nhiều như thế.

*Đó là một cái tay cầm.* Trên mỗi đoạn lặp có một protein bám vào, như protein ức chế ở Chương 10 bám vào chỗ của nó. Có lẽ hàng protein ấy giữ lấy DNA khi tế bào phân chia. Khi đó chỉ các đoạn lặp là quan trọng. Những văn bản nằm giữa chỉ để giữ khoảng cách, như đoạn dây giữa các hạt của một chuỗi hạt, và chữ nào cũng được.

*Đó là một trí nhớ.* Các đoạn lặp là cái khung, và những văn bản nằm giữa là nội dung. Khi đó các văn bản ấy phải đến *từ đâu đó*. Nếu bạn tìm chúng trong tất cả DNA từng được đọc, bạn phải gặp lại chúng.

Hãy xem ba ý ấy khác nhau thế nào. Với ý thứ hai, các chữ giữa những đoạn lặp không có nghĩa gì. Với ý thứ ba, chúng là tất cả. Vậy bạn biết ngay mình phải nhìn vào những chữ nào. *Một ý hay cho bạn biết phải nhìn vào đâu.*

::: check chk:cpr-what-would-show-it
::: figure fig:cpr-check-show {fig=b3-14-check-what-would-show-it width=1}
Bốn quan sát trên bốn tấm thẻ. Mỗi quan sát giúp ý nào trong ba ý, và làm khó ý nào?
:::

1. Hãy lấy thẻ A của @fig:cpr-check-show. Ý nào giải thích được nó ngay, và ý nào chấp nhận được nó?
2. Thẻ B trông như một bằng chứng cho cái tay cầm. Nó có phải là bằng chứng không?
3. Thẻ nào làm khó ý "trí nhớ" nhiều nhất?
4. Bạn muốn có thẻ nào trước tiên, nếu chỉ trả tiền được cho một thẻ?
:::

## Danh sách những kẻ thù cũ {#sec:cpr-list}

Năm 2005, người ta tra cứu các chữ ấy. Ba nhóm cùng làm việc này, nhóm này không biết nhóm kia [@ishino2018]. Họ lấy các văn bản nằm giữa những đoạn lặp và so chúng với DNA trong các bộ sưu tập công khai. Một đoạn không tìm được văn bản nào giống mình thì không nói lên điều gì, vì hồi đó mới chỉ có ít virus được đọc. Nhưng khi tìm được, thì thường đó là *DNA của một virus tấn công vi khuẩn*, tức một phage. Những đoạn khác đến từ các vòng DNA đi từ tế bào này sang tế bào kia, hoặc từ một nhiễm sắc thể [@mojica2005].

::: figure fig:cpr-enemies {fig=b3-14-list-of-old-enemies width=1}
Những đoạn nằm giữa các đoạn lặp, và các phage có cùng văn bản ấy trong DNA. Với một đoạn thì chưa biết phage nào. Đoạn mới nhất đứng ở đầu bên trái. Vẽ theo sơ đồ của những danh sách như thế, và tự đặt ra cho trang này.
:::

Francisco Mojica và các đồng nghiệp còn thấy một điều nữa. Một phage có văn bản nằm trong danh sách của một tế bào thì *không* tấn công được tế bào ấy. Tất cả những điều này có thể là ngẫu nhiên không? Hãy xét chuyện khớp nhau trước.

::: example ex:cpr-could-it-be-chance (Khớp do tình cờ?)
**Một đoạn có 32 chữ. Phage lambda có 48 502 cặp [@sternberg2014]. Xác suất để đoạn ấy đứng trong lambda do ngẫu nhiên là bao nhiêu?** *Hãy đếm số chỗ, rồi nhân với xác suất cho một chỗ.*

*Số chỗ.* Đoạn ấy có thể nằm trên mạch nào cũng được, và có thể bắt đầu ở chữ nào cũng được. Điều này cho khoảng $2 \times 48\,502 = 97\,000$ chỗ.

*Xác suất cho một chỗ.* Mỗi chữ khớp với xác suất 1/4. Với 32 chữ thì là $(1/4)^{32} = 5{,}4\times10^{-20}$.

*Cộng lại:* $97\,000 \times 5{,}4\times10^{-20} = 5\times10^{-15}$.

*Điều này nghĩa là gì?* Bạn phải so những đoạn như thế với 200 triệu triệu phage dài như vậy thì trung bình mới có một lần tình cờ. Vậy một đoạn trọn 32 chữ mà khớp thì không phải do tình cờ. Nó đến từ phage, hoặc cả hai đến từ cùng một nguồn.
:::

Đây là quan sát làm cho ý "trí nhớ" trở nên khó chối bỏ. Một cái tay cầm không cần các chữ của một virus. Nhưng khó chối bỏ thì chưa phải là đã chứng tỏ. Có hai điều đi cùng nhau: đoạn ấy trong danh sách, và sự an toàn của tế bào. Biết đâu các tế bào an toàn còn có điểm chung nào khác?

Có một cách để biết, và bạn đã gặp nó ở Chương 1: *chỉ thay đổi đúng một thứ.*

::: experiment xp:cpr-take-a-piece-out (Thêm một đoạn, bớt một đoạn, 2007)
Rodolphe Barrangou, Philippe Horvath và các đồng nghiệp làm việc với một vi khuẩn có danh sách như thế, và với những phage tấn công nó. Họ thấy ba điều [@barrangou2007].

1. Những tế bào đã sống sót qua một lần gặp phage có những đoạn *mới* trong danh sách, và văn bản của các đoạn này là văn bản của phage.
2. Khi một đoạn bị lấy ra khỏi danh sách hoặc được đưa vào đó, tế bào mất hoặc có được sự an toàn trước phage này.
3. Đoạn ấy phải khớp tốt. Chính văn bản của đoạn quyết định tế bào an toàn trước kẻ nào.
:::

Bây giờ danh sách không còn là dấu hiệu của sự an toàn nữa. Nó là nguyên nhân. Hãy nhìn điểm thứ hai: vẫn vi khuẩn ấy, vẫn phage ấy, chỉ có cái đoạn là khác. (Bài báo có nói việc này được làm ra sao. Chúng ta không cần đến, và đó là việc của một phòng thí nghiệm có giấy phép.)

Vậy đây là sơ đồ của cả hệ thống, qua ba giai đoạn [@guzman2021].

1. **Lấy một đoạn.** Các protein của tế bào cắt một đoạn ngắn từ DNA đến từ bên ngoài. Chúng đưa đoạn ấy vào danh sách, ở một đầu, cùng với một đoạn lặp mới.
2. **Chép danh sách.** Danh sách được chép thành một RNA dài. RNA này bị cắt ở các đoạn lặp, nên mỗi mảnh RNA mang văn bản của *một* kẻ thù cũ.
3. **So sánh và cắt.** Một protein nhận một RNA như thế và so nó với mọi DNA mà nó gặp. Ở đâu văn bản khớp, nó cắt.

Các đoạn mới đi vào ở một đầu, nên danh sách cũng là một cuốn nhật kí. Mục mới nhất đứng ở phía trước và mục cũ nhất ở tận cuối. Và vì danh sách là DNA nên nó được chép khi tế bào phân chia. *Tế bào con nhớ một phage mà nó chưa bao giờ gặp.* Ở @sec:dmg-found-in-1943, các thay đổi đến trước và phage đến sau. Ở đây, một lần hiếm hoi, thứ tự lại ngược lại: văn bản của tế bào thay đổi vì một thứ mà tế bào đã gặp.

::: figure fig:cpr-chain {fig=b3-14-chain-of-observations width=1}
Sáu bước trong 33 năm. Bước nào cũng dựa trên bước trước, và không ai ở lúc bắt đầu thấy được lúc kết thúc.
:::

::: remark rem:cpr-who-made-it (Tự nhiên, hay phòng thí nghiệm?)
Hãy đọc lại các năm trong @fig:cpr-chain một lần nữa. Hoa văn được tìm thấy năm 1987, còn giải thưởng cho một công cụ được trao năm 2020. Vậy ai làm ra CRISPR? Chính vi khuẩn và cổ khuẩn, và không ai biết từ bao giờ. Cái được làm trong phòng thí nghiệm là một bước, tuy là một bước lớn: một RNA dẫn đường do một nhà hoá học viết ra thay cho con vi khuẩn.
:::

Giai đoạn thứ ba là phần dành cho một nhà hoá học. Một protein tìm ra hai mươi chữ giữa hàng triệu chữ, và không ai chỉ lối cho nó. Nó làm thế nào?
