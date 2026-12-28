---
title: Hình ảnh, dữ liệu và từ đây đi tiếp
source: content/B3-molecular-biology-for-chemists/99-back/06-b3-credits.md
source_hash: ec96c3f7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hình ảnh

Tập này không có ảnh chụp nào. Các chương trình của cuốn sách vẽ mọi hình, và mỗi chương trình nằm trong thư mục `figs/B3` của kho mã nguồn. Nhiều hình vẽ một ý: cái khoá kéo, con đường hay hàng gạch không phải là phân tử. Hình của một chuỗi xoắn, một hạt, một ribosome hay một cây kéo thì khác. Ở đó các nguyên tử đứng đúng chỗ mà một phép đo đã đặt chúng, và chú thích ghi tên của tệp. Các chương trình có giấy phép MIT, và bạn được sửa chúng.

Phần chữ của sách có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này.

## Các cấu trúc {#sec:b3-table-structures}

Các tệp của Protein Data Bank có giấy phép CC0 1.0, nên ai cũng được dùng chúng cho mọi việc. Dù vậy, những người đã đo chúng vẫn có quyền được nêu tên. Cuốn sách lấy các nguyên tử ra khỏi tệp, và có những bộ được xoay và dời nguyên cả khối. Việc ấy không đổi khoảng cách nào, và không biến phân tử thành ảnh trong gương của nó.

| Tệp | Nó cho thấy gì | Chương | Nguồn |
| ------- | -------------------------------------------- | ------- | ---------------------------- |
| 1BNA | một chuỗi xoắn kép mười hai cặp | 1 | [@drew1981] |
| 1KX5 | DNA quanh cái hạt protein của nó | 3 | [@davey2002] |
| 2FMS | một cỗ máy chép với một chữ đã vào chỗ | 4 | [@batra2006] |
| 1KLN | một cỗ máy chép với đầu mạch ở trong cái túi kia | 4 | [@pdb1kln] |
| 3BEP | cái vòng trượt dọc theo DNA | 4 | [@georgescu2008] |
| 1TTD | hai chữ T bị ánh sáng nối lại | 5 | [@pdb1ttd] |
| 1EMH | một chữ lật ra ngoài, vào trong một cái túi | 5 | [@pdb1emh] |
| 6ALH | cỗ máy đọc cùng lời nhắn của nó | 6 | [@pdb6alh] |
| 4R0D | một RNA tự cắt mình ra | 7 | [@robart2014; @pdb4r0d] |
| 5LJ3 | cỗ máy làm việc cắt nối | 7 | [@galej2016; @pdb5lj3] |
| 1EHZ | một RNA vận chuyển | 8 | [@shimoore2000; @pdb1ehz] |
| 4Y4P | một ribosome với ba chỗ của nó | 9 | [@polikanov2015; @pdb4y4p] |
| 1EFA | một protein ức chế trên chỗ của nó | 10 | [@bell2000; @pdb1efa] |
| 1ERI | cây kéo trên từ của nó | 11 | [@pdb1eri] |
| 4INS | insulin | 11 | [@baker1988] |
| 3KTQ | cỗ máy chép chịu được nóng | 12 | [@pdb3ktq] |
| 4UV3 | một cái lỗ gồm chín chuỗi | 13 | [@pdb4uv3] |
| 4OO8 | protein tìm ra một chỗ nhờ RNA của nó | 14 | [@nishimasu2014] |

## Dữ liệu

Mỗi bộ nằm trong `data/B3`, kèm một chương trình nhỏ để lấy hoặc kiểm tra nó, giấy phép mà chúng tôi đã đọc, và một ghi chú về các lỗi của nó. Không bộ nào là của một người mà người đọc có thể tìm ra.

| Thư mục | Có gì bên trong | Nguồn |
| ------------------------ | ------------------------------------ | -------------------- |
| `bands-of-1958` | bảy tỉ lệ của DNA nặng và nửa nặng, chúng tôi đo trên một hình | [@meselson1958] |
| `block-of-two-t` | các nguyên tử quanh hai chữ T bị nối | [@pdb1ttd] |
| `cold-and-warm` | trong nước, C trở thành U nhanh đến đâu | [@lewis2016] |
| `copying-machines` | một chỗ làm việc, một cái vòng và một độ dài | [@batra2006; @georgescu2008; @pdb1kln] |
| `errors-of-messages` | số chữ sai trong một triệu chữ RNA | [@traverse2016] |
| `genetic-code` | bảng 64 từ và 20 con số cho các mạch bên | [@wikipediageneticcode2026] |
| `insulin-gene` | 1431 chữ của gen và năm mảnh của nó | [@ensemblinsulin2026] |
| `insulin-protein` | chuỗi 110 amino acid và các nhát cắt của nó | [@uniprotinsulinhuman2026] |
| `messages-of-insulin` | sáu lời nhắn của một gen | [@ensemblinsulin2026] |
| `path-round-the-bead` | đường đi của DNA quanh một hạt | [@davey2002] |
| `places-in-lambda` | các từ ngắn đứng ở đâu trong DNA của phage lambda | [@enalambda2026; @enaecoli2026] |
| `pore-reads` | 4000 đoạn đọc phage lambda từ các cái lỗ, đặt cạnh văn bản của nó | [@ena2020lambda; @enalambda2026] |
| `reading-machine` | các nguyên tử quanh chỗ RNA dài ra | [@pdb6alh] |
| `real-curves` | ánh sáng của mười hai ống qua bốn mươi chu kì | [@boggy2010] |
| `repressor-on-dna` | một protein ức chế và đoạn DNA bị uốn cong của nó | [@pdb1efa; @bell2000] |
| `repressors-and-genes` | một protein ức chế làm một gen được đọc ít đi đến đâu | [@razomejia2018] |
| `scissors-and-insulin` | cây kéo trên DNA, và insulin | [@pdb1eri; @baker1988] |
| `short-helices` | nhiệt, entropy và sự nóng chảy của 21 chuỗi xoắn ngắn | [@yushin2023] |
| `sixty-one-statements` | 61 bản tuyên bố về việc thay đổi gen nói gì | [@brokowski2018] |
| `splicing-structures` | hai cỗ máy cắt nối, nguyên tử bên cạnh nguyên tử | [@robart2014; @pdb4r0d; @galej2016; @pdb5lj3] |
| `three-places` | ba RNA vận chuyển trong một ribosome | [@pdb4y4p; @polikanov2015] |
| `transfer-rna` | đường đi của mạch trong một RNA vận chuyển | [@shimoore2000; @pdb1ehz] |
| `two-labels` | hai loại nhãn, hai chu kì bán rã và hai tỉ lệ | [@hershey1952] |

Có một bảng không phải là đo được, và trang của nó nói rõ như thế. Trong `two-labels`, sáu số đếm là tự đặt ra: một chương trình làm ra chúng từ các tỉ lệ của bài báo, cộng thêm độ phân tán do ngẫu nhiên.

Với `bands-of-1958` và `cold-and-warm`, chúng tôi không tìm được giấy phép tự do nào. Vì vậy hai thư mục này chỉ có từng con số riêng, không có bảng, hình hay câu văn nào của bài báo.

Chúng tôi mang ơn những con người này. Gregory Boggy và Peter Woolf cho in ánh sáng của từng ống sau từng chu kì, chứ không chỉ in kết quả. Nhờ vậy ở Chương 12 chính bạn tìm được chỗ một đường cong vượt vạch. Manuel Razo-Mejia và các đồng nghiệp đưa những tỉ lệ mình đo được cho mọi người, nên Chương 10 đặt được một tổng theo các trạng thái bên cạnh chúng. Còn một phòng thí nghiệm đã đưa một lần chạy thử đơn giản với phage lambda vào một kho lưu trữ công khai, nên ở Chương 13 chúng ta đếm được những lỗi có thật.

## Từ ngữ

Mỗi chương kết thúc bằng phần ghi chú riêng, nơi một khẳng định hay một câu chuyện có nguồn của nó, và bằng danh sách những tài liệu mà chương ấy trích dẫn. Có vài con số đến từ các bộ sưu tập như BioNumbers, và chúng tôi không mở từng bài báo đứng sau chúng. Chỗ nào chúng tôi chỉ đọc phần tóm tắt của một bài báo, phần ghi chú hoặc bản ghi của tài liệu ấy nói rõ. Khung nào nêu một ý nghĩ sai thì ghi tên nghiên cứu với sinh viên đứng sau nó, hoặc nói rằng chúng tôi không biết nghiên cứu nào như vậy.

Ba chương in lại các con số của những thí nghiệm cũ với vi khuẩn và virus của chúng. Tập này không chỉ dẫn cách làm việc ấy, và đó là điều chúng tôi đã quyết định, không phải sơ suất.

## Từ đây đi tiếp

Không phải tập nào ở sau các cánh cửa này cũng đã được viết. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã xong.

- *Một nhà hoá học có đổi được một nguyên tử trong protein không?* Tập B4 là Sinh học hoá học. Nó dùng những gì Chương 11 và Chương 12 đã dạy bạn.
- *Vì sao một chuỗi cuộn lại, và một protein mở ra khép vào thế nào?* Tập B7 hỏi mỗi nguyên tử trong một cấu trúc dựa vào điều gì.
- *Ai làm ra các đoạn mồi?* Tập B8 dựng DNA và RNA từng chữ một, không cần tế bào. Ở đó cũng có những dấu trên DNA của Chương 3.
- *Một hormone đến được công tắc bằng cách nào?* Tập B13 đi theo một tín hiệu từ bên ngoài tế bào đến một gen.
- *Người ta thấy được gì ở một phân tử duy nhất?* Tập A13 có những cái lỗ của Chương 13, và nó kéo một sợi.
- *Chuyện gì xảy ra khi chỉ có mười phân tử?* Tập P17 có những con xúc xắc đứng sau các công tắc của Chương 10.
- *Chương cuối đã đem lại gì cho những người đang bệnh?* Tập B20 bắt đầu từ đó.

Hoặc cứ ở lại với giấy và bút chì. Hãy lấy bảng các từ, viết một dòng ba mươi chữ, rồi đọc nó trong ba khung. Chỉ một trong ba khung là khung mà bạn đã định viết.
