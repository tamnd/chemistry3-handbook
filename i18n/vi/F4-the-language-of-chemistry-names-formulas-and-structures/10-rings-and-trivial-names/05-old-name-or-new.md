---
title: Tên cũ hay tên mới?
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/10-rings-and-trivial-names/05-old-name-or-new.md
source_hash: d92435fe
translator: agent:vi-2026-12
reviewed_by: ""
---

Tên cũ thì ngắn, và không nói gì về hình vẽ. Tên mới thì dài, và nói hết. Cả đời bạn sẽ cần cả hai, nên mục này dạy hai kĩ năng. Một là chọn giữa hai loại tên. Hai là đi từ một tên cũ đến một hình vẽ mà không phải tin vào trí nhớ của ai, kể cả của chính mình.

## Viết tên nào? {#sec:rin-which}

Hãy nghĩ xem ai sẽ đọc. Trong cửa hàng, qua điện thoại và trong bếp thì tên cũ thắng. Không ai tìm được "2-hydroxypropane-1,2,3-tricarboxylic acid" trên kệ để bột nở, còn citric acid (axit xitric) thì ai cũng tìm được. Trong một bài viết về cấu tạo thì tên mới thắng, vì người đọc vẽ được nó ra.

Trong mọi trường hợp khác, hãy viết cả hai, một lần thôi. "Anisole (methoxybenzene)" chỉ dài thêm một chữ. Từ đó về sau bạn dùng tên ngắn. Cuốn sách này cũng làm như thế, và phần lớn bài báo hoá học cũng vậy. Nếu một nhầm lẫn có thể gây hại cho ai đó, chẳng hạn với một loại thuốc hay một đơn đặt hàng cho phòng thí nghiệm, hãy ghi thêm một số đăng kí hoặc một [[inchikey>]]. Chương 1 đã cho thấy điều gì xảy ra với những cái tên khi chúng đi từ người này sang người khác.

Có những tên mới chưa bao giờ thay được tên cũ. Tartaric acid (axit tactric) trong rượu vang là 2,3-dihydroxybutanedioic acid, và người ta thấy tên ấy quá dài để dùng hằng ngày [@wikipediatrivialname2026]. Tên cũ như cái quai để cầm, còn tên hệ thống là bản vẽ để dựng.

::: misconception mis:rin-old-is-wrong (Tên cũ không phải là tên sai)
*"Toluene là tên sai. Tên đúng là methylbenzene."*

Ai vừa học xong ba chương quy tắc thì rất dễ nghĩ như vậy. Nhưng chính bộ quy tắc cũng xây trên các tên cũ. Ở @sec:rin-twelve bạn đã thấy phenol và aniline làm phần chính của tên, và *4-methylphenol* là một tên hệ thống đúng có một chữ cũ bên trong. PubChem đặt chữ *toluene* ở đầu bản ghi của methylbenzene [@pubchem2026].

Phép thử ở @sec:rin-both-fine tốt hơn là hỏi tuổi của cái tên: tên này có dẫn đến đúng một phân tử không? *Toluene* thì có. *Cresol* không kèm số thì không, vì ba chất dùng chung tên ấy. Giáo viên có gặp ý nghĩ này ở học sinh, nhưng chúng tôi không tìm thấy nghiên cứu nào đếm xem có bao nhiêu người nghĩ như vậy.
:::

## Cách tra một tên cũ {#sec:rin-look-up}

Bạn đọc chữ *anisole* trên một cái chai và hoàn toàn không biết đó là gì. @fig:rin-look-up vẽ một lối đi mất hai phút.

::: figure fig:rin-look-up {fig=f4-10-how-to-look-up width=1}
Từ một tên cũ đến một hình vẽ tin được. Phép đếm thử hình vẽ, và khoá thứ hai thử bản ghi thứ nhất.
:::

Có bốn bước.

1. Tìm tên cũ trong một bản ghi mở như PubChem. Chép ra công thức, tên hệ thống và InChIKey. Khoan hãy nhìn hình.
2. Vẽ phân tử từ tên hệ thống, theo các quy tắc của tập này.
3. Đếm trên hình của bạn. Hình có đúng công thức trong bản ghi không? Bây giờ mới nhìn hình của bản ghi.
4. Mở một nguồn thứ hai và so InChIKey ở đó với cái thứ nhất, từng chữ một.

[InChIKey]{.idx} là một dãy 27 kí tự do chương trình máy tính tính ra từ cấu tạo. Phần đầu có 14 chữ cái và phụ thuộc vào việc nguyên tử nào nối với nguyên tử nào. Phần thứ hai có 10 chữ cái. Nó gói những gì còn lại, chẳng hạn "tay" của phân tử, và cho biết loại và phiên bản của khoá. Chữ cái cuối cùng nói về $\ce{H+}$ thêm vào hay bớt đi [@wikipediainchi2026]. Không ai đọc được cấu tạo từ một cái khoá, và bạn không cần thử. Bạn so sánh được hai cái khoá với nhau, và người ta làm ra chúng chỉ để làm việc ấy. Chương 12 kể người ta làm ra chúng thế nào.

::: example ex:rin-anisole (Anisole, từng bước một)
*Bước 1.* Bản ghi của "anisole" cho $\ce{C7H8O}$ và RDOXTESZEPMUJZ-UHFFFAOYSA-N [@pubchem2026]. Ở dòng tên hệ thống, bản ghi lại viết "anisole" lần nữa, như thế thì không giúp được gì. Trong danh sách các tên khác, bạn tìm thấy *methoxybenzene*.

*Bước 2.* Methoxybenzene là một vòng benzene có $\ce{OCH3}$.

*Bước 3.* Vòng có một chỗ đã bị chiếm là $\ce{C6H5}$, thêm $\ce{OCH3}$ là $\ce{C7H8O}$. Khớp.

*Có công thức là đủ chưa?* Chưa. Trong chương này bạn đã gặp bốn chất khác có vòng và có công thức $\ce{C7H8O}$: ba cresol, tức là 2-, 3- và 4-methylphenol, và benzyl alcohol, $\ce{C6H5CH2OH}$. Một hình vẽ sai vẫn có thể qua được bước 3.

*Bước 4.* Bách khoa toàn thư có khoá RDOXTESZEPMUJZ-UHFFFAOYSA-N [@wikipediaanisole2026]. Hai khoá giống nhau, vậy hai nguồn nói về cùng một phân tử. Khoá của 4-methylphenol bắt đầu bằng IWDCLRJOBJJRNH, và không chữ cái nào ở đúng chỗ cũ.
:::

Vì sao cần nguồn thứ hai? Một trang đơn lẻ có thể sai. Danh sách các tên khác là phần dễ có lỗi nhất của một bản ghi, vì nó gom từ nhiều nơi về. Nếu hai trang chép của nhau thì chúng có chung lỗi. Vậy hãy chọn hai nguồn do những người khác nhau viết, và ở giữa thì tự mình vẽ phân tử.

Nếu hai khoá chỉ khớp một phần thì điều đó cho biết gì? Nếu phần đầu giống nhau và phần thứ hai thì không, các nguyên tử nối với nhau như nhau, và có một điều khác không giống. Menthol cho một cặp ví dụ hay. Bản ghi không nói gì về tay có khoá NOOLISFMXDJSKH-UHFFFAOYSA-N, còn bản ghi của menthol trong bạc hà có NOOLISFMXDJSKH-KXUCPTDWSA-N. Phần đầu giống nhau. Bản ghi thứ hai còn cho biết tay của ba carbon. Chương 11 giải thích tay là gì.

Hai phân tử khác nhau có thể có cùng một khoá không? Có thể, vì một dãy chữ ngắn phải thay cho một bản mô tả dài. Điều đó đã từng xảy ra, nhưng vô cùng hiếm [@wikipediainchi2026].

## Những cái tên nói sai {#sec:rin-traps}

Phần lớn tên cũ không nói gì về cấu tạo, và như thế thì vô hại. Một số ít nghe như có nói, mà lại nói sai. @fig:rin-traps có ba tên như vậy.

::: figure fig:rin-traps {fig=f4-10-trap-of-old-names width=1}
Ba cái tên và điều chúng có vẻ đang nói. Dưới mỗi tên, bạn thấy phân tử thật sự có gì.
:::

*Carbolic acid* (axit cacbolic) nghe như một carboxylic acid. Nó là phenol, và trong đó không có $\ce{COOH}$ nào. Tên ấy là của Friedlieb Runge, người lấy được chất này từ nhựa than đá năm 1834 và gọi nó là *Karbolsäure*, acid của dầu than. Ông đúng ở một điểm: phenol là một acid yếu [@wikipediaphenol2026]. Nhóm ở đây là OH trên vòng.

*Theobromine* không có bromine. Nó mang tên cây ca cao, *Theobroma*, tiếng Hy Lạp nghĩa là "thức ăn của các vị thần" [@wikipediatheobromine2026]. Các nguyên tử trong nó là carbon, hydrogen, nitơ và oxygen.

*Nicotinic acid* không phải là nicotine. Nó là một dạng của vitamin B3, và bạn đã gặp nó ở @sec:rin-where-is-one. Năm 1867, người ta điều chế nó lần đầu tiên, từ nicotine, và nó giữ luôn tên của nguyên liệu [@wikipedianicotinicacid2026].

Tệ nhất là khi một tên dùng cho hai thứ. *Benzoin* là thứ nhựa đã cho benzoic acid cái tên của nó, và cũng là một hợp chất tinh khiết, $\ce{C14H12O2}$, mà trong nhựa ấy lại không có [@wikipediabenzoin2026]. Ai đặt mua benzoin thì phải nói rõ là thứ nào.

::: misconception mis:rin-name-tells-content (Một mẩu của tên cũ không phải là một mẩu của phân tử)
*"Tên kết thúc bằng* -ol *nên nó có nhóm OH. Trong tên có* brom *nên nó có bromine."*

Cái bẫy này dành cho những bạn đã học kĩ các quy tắc. Trong một tên hệ thống, mỗi mẩu của tên ứng với một mẩu của phân tử, nên bạn tách tên ra rồi vẽ. Nhiều tên cũ không được ghép theo cách ấy. *Thymol* có một nhóm OH, còn *eucalyptol* thì không: oxygen của nó nằm trong vòng (@sec:rin-oxa). *Vanillin* và *benzoin* có cùng một đuôi, và đuôi ấy không cho bạn biết gì về chất nào cả.

Vậy trước hết hãy hỏi mình đang gặp loại tên nào. Nếu tên có số, hoặc có một phần chính quen thuộc với các nhóm đứng trước, thì hãy tách nó ra. Nếu không thì hãy tra. Giáo viên có gặp lỗi này, và chúng tôi không tìm thấy nghiên cứu nào về nó.
:::

## Ba mươi tên cũ {#sec:rin-thirty-names}

@fig:rin-old-new so độ dài của ba mươi tên cũ với độ dài của các tên hệ thống. Gạch nối, dấu phẩy và dấu ngoặc không được tính. Cộng lại, các tên hệ thống dài hơn gấp đôi.

::: figure fig:rin-old-new {fig=f4-10-old-name-new-name width=0.85}
Ba mươi tên cũ. Mỗi chấm là một chất: sang phải là độ dài của tên cũ, lên trên là độ dài của tên hệ thống, cả hai đều tính bằng số chữ cái và chữ số.
:::

Các tên cũ dài trung bình 8,9 và các tên hệ thống dài trung bình 19,3. Tên của camphor dài ra từ 7 lên 32. Hãy nhìn cái chấm duy nhất nằm dưới vạch đứt. Đó là formaldehyde (fomanđehit), và ở đây tên cũ lại là tên dài hơn: *methanal* có 8 chữ cái.

Danh sách đủ ba mươi tên nằm ở @lab:rin-thirty. Một chương trình đã đọc từng tên hệ thống, và cấu tạo nó đọc ra khớp với bản ghi [@pubchem2026]. Phần lớn các tên này bạn đã biết, hoặc bây giờ đã đọc được. Nhưng chúng tôi cố ý viết sai hai dòng trong danh sách ấy, và bài thực hành nhờ bạn tìm ra.

::: check chk:rin-five
1. Bạn viết một trang cho những người làm bánh. Bạn dùng tên nào cho 2-hydroxypropane-1,2,3-tricarboxylic acid, và làm gì ở chỗ đầu tiên có tên ấy?
2. Hai bản ghi có khoá giống nhau ở phần đầu và khác nhau ở phần thứ hai. Bạn biết được gì?
3. Trong carbolic acid, trong nicotinic acid và trong salicylic acid có nhóm $\ce{COOH}$ không?
4. Vì sao hình vẽ của bạn đúng công thức thì vẫn chưa đủ?
5. Bạn gặp chữ *decalin* trong một cuốn sách cũ. Những bước nào dẫn bạn đến một hình vẽ, và ở bước nào bạn đếm được mười carbon?
:::
