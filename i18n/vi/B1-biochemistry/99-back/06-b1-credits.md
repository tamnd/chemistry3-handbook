---
title: Hình ảnh, dữ liệu và từ đây đi tiếp
source: content/B1-biochemistry/99-back/06-b1-credits.md
source_hash: 6c468230
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hình ảnh

Tập này không có ảnh chụp nào. Các chương trình của cuốn sách vẽ mọi hình, và mỗi chương trình nằm trong thư mục `figs/B1` của kho mã nguồn. Một quả trứng, một chiếc lá hay một bàn tay là hình vẽ. Hình của một protein, một chuỗi xoắn kép hay một tấm lipid thì khác: các nguyên tử đứng đúng chỗ mà một phép đo hoặc một mô hình tính toán đã đặt chúng, và chú thích ghi tên của tệp. Các chương trình có giấy phép MIT, và bạn được sửa chúng.

Phần chữ của sách có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này.

## Các cấu trúc

Các tệp của Protein Data Bank có giấy phép CC0 1.0, nên ai cũng được dùng chúng cho mọi việc. Dù vậy, những người đã đo chúng vẫn có quyền được nêu tên, và bảng ở @sec:b1-table-structures ghi bài báo của từng tệp. Cuốn sách lấy một số dòng ra khỏi các tệp và không dời nguyên tử nào.

## Dữ liệu

Mỗi bộ dữ liệu nằm trong `data/B1`, kèm một chương trình nhỏ để lấy hoặc tạo ra nó, giấy phép mà chúng tôi đã đọc, và một ghi chú về các lỗi của nó.

| Thư mục | Có gì bên trong | Nguồn |
| ------------------------ | ------------------------------------ | -------------------- |
| `blood-colour` | haemoglobin hấp thụ mỗi màu mạnh đến đâu | [@prahlhb] |
| `blood-curve-2022` | máu của ba mươi người: nó nửa đầy oxygen ở đâu, và đường cong ở đó dốc bao nhiêu | [@woyke2022] |
| `dna-neighbours` | năng lượng của mười bậc trong chuỗi xoắn kép | [@wikipedianucthermo2026; @santalucia1998] |
| `dodecamer` | một chuỗi xoắn kép mười hai cặp | [@drew1981] |
| `glucose-pairs` | mười một cách nối hai vòng glucose | [@wikipediatrehalose2026] và bảy trang nữa |
| `haemoglobin-two-shapes` | haemoglobin và myoglobin | [@park2006; @phillips1980] |
| `lipid-ladder` | mười chất đi qua một tấm lipid nhanh đến đâu | [@walter1986] |
| `lipid-sheet` | mười hai phân tử lấy từ một tấm lipid do máy tính tính ra | [@santuz2015] |
| `lysozyme-letters` | 129 chữ cái của một protein trong lòng trắng trứng | [@uniprotlysozyme2026] |
| `lysozyme-pocket` | các nguyên tử quanh một phân tử đường trong enzyme của nó | [@cheetham1992] |
| `ribonuclease-bridges` | tám nguyên tử lưu huỳnh, và mỗi cây cầu đáng giá bao nhiêu | [@wlodawer1988; @klink2000] |
| `two-medicines` | chỗ ngồi của aspirin và của một statin | [@lucido2016; @istvan2001] |
| `ubiquitin-backbone` | chuỗi của một protein nhỏ | [@vijaykumar1987] |

Bốn bộ không phải là số đo, và trang của chúng ghi rõ như thế. `invented-blood-pairs` và `invented-gel` là những con số do chúng tôi tự đặt ra. `lysozyme-peaks` và `ubiquitin-pieces` thì tính ra từ những trình tự có thật của UniProt [@uniprotlysozyme2026; @uniprotubiquitin2026], và chương trình cộng thêm vào một sai số nhỏ ngẫu nhiên.

Với `lipid-ladder`, chúng tôi không tìm thấy giấy phép tự do nào. Vì vậy trong thư mục chỉ có mười con số, không có bảng của bài báo. Các con số của năm 1913 trong Chương 8 nằm ở `data/P2/michaelis-menten-1913`.

Chúng tôi mang ơn những con người này. Leonor Michaelis và Maud Menten đã cho in từng mẫu của mình chứ không chỉ các đường cong, nên hơn một trăm năm sau, người ta vẫn tìm lại được từ đó hai con số của họ. Anne Walter và John Gutknecht cho mười chất đi qua cùng một loại tấm lipid, và nhờ thế, từ một bản danh sách mới có được một cái thang.

## Từ ngữ

Mỗi chương kết thúc bằng phần ghi chú riêng, nơi các khẳng định và câu chuyện có nguồn của chúng, và bằng danh sách những tài liệu mà chương ấy trích dẫn. Nhiều con số về tế bào đến từ những bộ sưu tập như BioNumbers, và chúng tôi không mở từng bài báo đứng sau chúng. Chỗ nào chúng tôi chỉ đọc phần tóm tắt của một bài báo, phần ghi chú nói rõ. Khung nào nêu một ý nghĩ sai thì ghi tên nghiên cứu với sinh viên đứng sau nó, hoặc nói rằng chúng tôi không biết nghiên cứu nào như vậy.

## Từ đây đi tiếp

Không phải tập nào ở sau các cánh cửa này cũng đã được viết. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã xong.

- *Tế bào lấy ATP từ đâu?* Tập B2 đi dọc các con đường của Chương 14 từng bước một, và mở ra cỗ máy gắn phosphate thứ ba vào.
- *Người ta chép và đọc văn bản của các gen thế nào?* Tập B3 bắt đầu ở chỗ Chương 12 dừng lại.
- *Một enzyme làm việc thế nào, từng giây một?* Tập B6 đưa các Chương 7 đến 9 đi xa hơn, và Tập P4 xây các tốc độ từ dưới lên.
- *Các phản ứng ấy diễn ra thế nào trong một cái bình?* Tập O2 có cũng những bước ấy với mũi tên cong, và Tập P3 có năng lượng Gibbs với mọi điều kiện của nó.
- *Các máy đo làm việc thế nào?* Tập A3 có những cái cột và những máy đo phổ khối lượng đứng sau Chương 13.
- *Trong nồi, những phân tử như thế ra sao?* Tập E3 nói về thực phẩm.

Hoặc cứ ở lại trong bếp. Đập thêm một quả trứng nữa, và đếm.
