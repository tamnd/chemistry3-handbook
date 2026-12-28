---
title: Ghi chú
source: content/B3-molecular-biology-for-chemists/13-sequencing/notes.md
source_hash: 0ce38f91
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Frederick Sanger trước đó đã đọc một protein từng chữ một, và đó là insulin. Vì việc này ông nhận Giải Nobel Hoá học năm 1958 [@wikipediasanger2026]. Trong những năm 1970, ông chuyển sang DNA. Phương pháp dùng những chuỗi bị dừng ra đời năm 1977 [@sanger1977], và cùng năm ấy là văn bản của phage ΦX174 với xấp xỉ 5375 chữ [@sanger1977phix]. Văn bản đó được đọc bằng một phương pháp trước đó của cùng phòng thí nghiệm, mà các tác giả gọi là "cộng và trừ". Vì việc đọc DNA, ông chia giải hoá học năm 1980 với Walter Gilbert và Paul Berg [@wikipediasanger2026].

Mười năm sau cái thang là bốn màu [@prober1987]. Năm 1997, văn bản của *E. coli* với 4,6 triệu cặp đã đầy đủ [@blattner1997], và năm 2001 có một bản nháp của văn bản người [@ihgsc2001]. Các chấm được trình bày trên một văn bản người vào năm 2008 [@bentley2008].

Hãy nhìn những cái tên trên các bài báo này. Bài về cái thang có ba tên. Bản nháp của văn bản người có một liên hiệp quốc tế. Đọc cả một bộ gen đã thành một công việc mà không người nào làm một mình được.
:::

## Cho người dạy

::: note {for=teachers}
Đừng bắt đầu bằng các máy. Hãy bắt đầu bằng đống mẩu giấy. Một lớp đã từng đứng trước hai văn bản đều khớp cả thì sẽ tự đòi những đoạn đọc dài.

Phần dự đoán hay nhất khi có người bảo vệ câu "không có" trước lớp. Rồi hãy để mỗi người gieo xúc xắc sáu lần, và đếm xem bao nhiêu người không thấy mặt "bốn" lần nào.

Nếu thiếu thời gian, hãy bỏ @sec:sqc-quality. Đừng bỏ @sec:sqc-same-mistake. Ý rằng thêm phiếu không chống được một lỗi chung đáng giá hơn mọi cái máy.
:::

## Những điều còn dang dở

- *Chúng tôi đã đọc gì.* Với bài báo năm 1982 về phage lambda và bài về chương trình minimap2, chúng tôi chỉ có nhan đề. Với các bài năm 1977, 1987, 1997 và 2001, bài của Lander và Waterman, bài về cấu trúc của cái lỗ và bài nghiên cứu với sinh viên, chúng tôi đọc phần tóm tắt. Các bài khác chúng tôi đọc từng phần.
- *Cái lỗ của các số liệu.* Kho lưu trữ không nêu loại lỗ cũng không nêu chương trình của lần chạy trong @lab:sqc-a-pore-that-stammers. Vì vậy chúng tôi không nói được rằng cái lỗ của @fig:sqc-turn-the-pore đã làm ra những đoạn đọc này.
- *Mỗi lần năm chữ* là một hình dung để làm việc. Các chương trình ngày nay dùng những từ dài hơn, hoặc không dùng từ nào cả.
- *Công thức cho tỉ lệ chưa đọc* coi các đoạn đọc là ngắn so với văn bản. Với phage lambda thì không phải thế, và các điểm trong @fig:sqc-unread cho thấy điều đó.
- *Các khoảng trống* trong @eq:sqc-gaps được đếm như thể chỗ chồng nhau nào cũng nhận ra được, kể cả chỗ chỉ có một chữ. Những chỗ chồng nhau thật phải dài hơn, nên có nhiều khoảng trống hơn.
- *Hai mạch.* Một đoạn đọc thật đến từ mạch này hoặc mạch kia. Trong các phép tính của chúng ta, điều đó không thay đổi gì. Trong một chương trình thật, nó làm công việc tăng gấp đôi.
- *Những thứ tự đặt ra.* Mọi cái thang, đường ghi và chấm đều được tính cho các trang này, và các dòng điện của những từ là tự đặt ra. Các đoạn đọc trong @fig:sqc-twelve-reads và các điểm trong @fig:sqc-unread là thật.

## Các bài thực hành

Chưa có người nào làm @lab:sqc-heap-of-snips hay @lab:sqc-a-pore-that-stammers. Với bài thứ nhất, một chương trình đã cắt các băng và ghép các mẩu 20 000 lần. Các con số của bài thứ hai được một chương trình đếm từ những đoạn đọc công khai, và mã của nó nằm cạnh các số liệu.

## Chương này dẫn đến đâu

Các đèn, máy ảnh và bộ khuếch đại dòng điện thuộc về tập A13. Những bộ lời nhắn trọn vẹn, được đọc dưới dạng DNA rồi đếm, cũng là chuyện của tập ấy. Người ta tìm một từ trong một cơ sở dữ liệu nhiều văn bản như thế nào thì được kể trong các sách về tin sinh học. Chương 14 bắt đầu với một hoa văn gồm những đoạn lặp mà có người đã thấy trong một văn bản và không giải thích được.

## Các cuốn khác

Phần tóm tắt của bài báo về văn bản người đầu tiên không có khoảng trống nói trong vài dòng điều gì đã thiếu suốt hai mươi năm [@nurk2022]. Bài tổng quan của Jain và những người khác cho thấy một cái lỗ đọc RNA như thế nào mà không cần bản chép bằng DNA, và nhân đó nó giải thích cái lỗ, protein động cơ và dòng điện [@jain2026].

## Hãy trò chuyện

1. Văn bản của một người cũng nói điều gì đó về gia đình. Nên hỏi ai trước khi đọc nó?
2. Một văn bản được gọi là "đầy đủ" năm 2003 và một lần nữa năm 2022. Khi nào thì được dùng từ này?
3. Một chương trình gọi một chữ với "99,9 phần trăm". Bạn muốn biết gì trước khi tin nó?
