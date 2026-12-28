---
title: Các bảng
source: content/B3-molecular-biology-for-chemists/99-back/03-b3-tables.md
source_hash: 0f385c24
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những con số mà tập này dùng để tính. Nhiều con số trong đó cho biết một *trung bình* tốt đến đâu, chứ không cho biết từng trường hợp tốt đến đâu. Con số nào có chữ "khoảng" thì có thể lệch gấp đôi, còn một tỉ lệ lỗi thì nhiều khi lệch gấp mười.

## Gen của cuốn sách {#sec:b3-gene-print}

Văn bản là của bộ gen chuẩn GRCh38, nhiễm sắc thể 11, từ 2 161 209 xuống đến 2 159 779 [@ensemblinsulin2026]. Nó được đọc ngược chiều đánh số của nhiễm sắc thể.

| Mảnh | Các chữ của gen | Bao nhiêu | Nó ra sao |
| ------------ | -------------- | -------: | ------------------------------ |
| exon 1 | 1 đến 42 | 42 | ở lại |
| intron 1 | 43 đến 221 | 179 | đi |
| exon 2 | 222 đến 425 | 204 | ở lại; từ đầu tiên bắt đầu ở 239 |
| intron 2 | 426 đến 1212 | 787 | đi |
| exon 3 | 1213 đến 1431 | 219 | ở lại; chữ cuối của từ kết thúc là 1358 |

::: figure fig:b3-gene-print-1 {fig=b3-00-gene-print-1 width=1}
Nửa đầu của gen. Nền nhạt đánh dấu các chữ ở lại trong lời nhắn, còn nền đậm hơn là văn bản cho protein. Dưới chữ giữa của mỗi từ là amino acid của nó.
:::

::: figure fig:b3-gene-print-2 {fig=b3-00-gene-print-2 width=1}
Nửa thứ hai. Chữ V ở chữ thứ 1213 thuộc về một từ đã bắt đầu từ trước intron dài, với chữ G ở chữ thứ 425.
:::

Cả chuỗi trong một dòng, với bốn mảnh của nó: 1 đến 24 là một tín hiệu, 25 đến 54 là chuỗi B, 55 đến 89 là mảnh đi mất, 90 đến 110 là chuỗi A [@uniprotinsulinhuman2026].

## Chuỗi xoắn và các kích thước của nó {#sec:b3-table-sizes}

| Cái gì | Giá trị | Gặp ở đâu |
| ------------------------------ | -------------------- | -------------- |
| chiều cao của một cặp | 0,332 nm | @sec:dhm-six-charges |
| một vòng xoắn | 10,5 cặp | @sec:pkg-turn-tape |
| bề rộng của chuỗi xoắn | 2 nm | @sec:dhm-stiffness |
| một cặp chữ | trung bình 617 g/mol | @sec:tfp-count-the-rest |
| độ dài giữ hướng | 50 nm, khoảng 150 cặp | @sec:dhm-stiffness |
| DNA trên một hạt | 147 cặp, 1,67 vòng | @sec:pkg-eight |
| gen insulin | 1431 cặp, 475 nm | @sec:dhm-six-charges |
| phage ΦX174 | 5386 chữ | @sec:gtl-how-often |
| phage lambda | 48 502 cặp | @sec:gtl-moment |
| *E. coli* | 4,64 triệu cặp, 1,54 mm | @sec:dhm-coil |
| người, một bộ | 3,055 tỉ cặp | @sec:sqc-once-over |
| người, cả hai bộ | 6,2 tỉ cặp, 2,06 m | @sec:pkg-how-full |

## Mười bước {#sec:b3-table-steps}

Đây là phần mà một bước đem lại khi chuỗi xoắn khép, trong 1 mol/L muối ở 37 °C, tính bằng kJ/mol. Các con số là của @sec:dna-sum, và ở đó có cả enthalpy lẫn entropy. Hãy đọc mỗi bước từ 5′ đến 3′ trên mạch nào cũng được.

| Bước | $\Delta G^\circ$ | Bước | $\Delta G^\circ$ |
| -------- | -------: | -------- | -------: |
| TA | −2,50 | GT, cũng là AC | −6,09 |
| AT | −3,67 | CA, cũng là TG | −6,12 |
| AA, cũng là TT | −4,26 | GG, cũng là CC | −7,66 |
| CT, cũng là AG | −5,40 | CG | −9,07 |
| GA, cũng là TC | −5,51 | GC | −9,36 |

Mỗi đầu đều tốn một ít: 4,05 cho một đầu có G hoặc C, và 4,31 cho một đầu có A hoặc T.

## Bao lâu thì sai một lần {#sec:b3-table-errors}

| Ai | Bao lâu một lần | Gặp ở đâu |
| ------------------------------ | -------------------- | -------------- |
| cái túi của một DNA polymerase | khoảng một chữ trong 100 000 | @sec:rpl-shape |
| lần nhìn thứ hai | để lọt khoảng một lỗi trong 100 | @sec:rpl-product |
| sự sửa cặp base sai | để lọt khoảng một lỗi trong 1000 | @sec:rpl-product |
| cả ba, đo ở *E. coli* | $2{,}1 \times 10^{-10}$, một chữ trong năm tỉ | @sec:rpl-take-away |
| RNA polymerase của *E. coli* | $4{,}6 \times 10^{-5}$, một chữ trong 22 000 | @sec:trx-mistakes |
| sự cắt nối RNA | tốt nhất là một mối nối trong 100 000 | @sec:rnp-how-often-wrong |
| việc nạp cho một RNA vận chuyển | khoảng một trong 10 000 | @sec:cdn-two-looks |
| ribosome | từ một từ trong 1000 đến một từ trong 10 000 | @sec:rbs-how-often-wrong |
| polymerase của một phản ứng PCR | một chữ trong 9000, theo lần đo đầu tiên | @sec:pcr-copies-with-mistakes |
| một đoạn đọc của một cái lỗ | vài chữ trong một trăm | @sec:sqc-three-ways |

## Nhanh bao nhiêu {#sec:b3-table-speeds}

| Ai | Nhanh bao nhiêu | Gặp ở đâu |
| ------------------------------ | -------------------- | -------------- |
| chạc sao chép của *E. coli* | đến 1000 chữ mỗi giây | @sec:rpl-road |
| RNA polymerase của *E. coli* | 40 đến 80 chữ mỗi giây | @sec:trx-machine |
| ribosome của *E. coli* | 12 đến 20 amino acid mỗi giây | @sec:rbs-one-step |
| một mạch trong một cái lỗ | khoảng 450 chữ mỗi giây | @sec:sqc-hole |
| một purine rụng ra, trong một tế bào người | khoảng 5000 mỗi ngày | @sec:dmg-rare-and-common |

## Bảng các từ {#sec:b3-table-words}

Chính cái bảng là @fig:cdn-two-forms. Đây là các số đếm của nó.

| Cái gì | Bao nhiêu | Gặp ở đâu |
| ------------------------------ | -------------------- | -------------- |
| các từ | 64, trong đó 61 từ gọi tên một amino acid và 3 từ có nghĩa là hết | @sec:cdn-the-list |
| các thay đổi một chữ | $61 \times 9 = 549$ | @sec:cdn-change-one-letter |
| amino acid không đổi | 134, tức là 24 phần trăm | @sec:cdn-change-one-letter |
| một amino acid khác | 392, tức là 71 phần trăm | @sec:cdn-change-one-letter |
| một từ kết thúc | 23, tức là 4 phần trăm | @sec:cdn-change-one-letter |

## Những con số trở lại nhiều lần {#sec:b3-table-again}

| Cái gì | Giá trị | Gặp ở đâu |
| ------------------------------ | -------------------- | -------------- |
| $RT$ ở 37 °C | 2,579 kJ/mol | @sec:dhm-share-of-errors |
| một thừa số mười ở 37 °C | 5,94 kJ/mol | @sec:trx-many-weak |
| một liên kết phosphate trong tế bào | khoảng 50 kJ/mol | @sec:rbs-price |
| một amino acid trong một protein | 4 liên kết phosphate | @sec:rbs-price |
| ribosome so với nước | nhanh hơn $2 \times 10^7$ lần, 42 kJ/mol | @sec:rbs-ten-million |
| một phân tử trong một vi khuẩn 1 fL | 1,7 nmol/L | @sec:swi-how-crowded |
| một từ 6 chữ do ngẫu nhiên | cứ 4096 chữ thì một lần | @sec:gtl-how-often |
| một từ 20 chữ do ngẫu nhiên | cứ $1{,}1 \times 10^{12}$ chữ thì một lần | @sec:cpr-exact-by-chance |
| các chữ không được đọc ở độ phủ 1 | 37 phần trăm | @sec:sqc-once-over |

## Dòng thời gian {#sec:b3-table-time}

| Năm | Chuyện gì đã xảy ra | Gặp ở đâu |
| -----: | -------------------------------------------------- | -------------- |
| 1869 | Friedrich Miescher lấy một chất mới ra từ nhân của tế bào | @sec:tfp-word |
| 1944 | chất làm một vi khuẩn thay đổi là DNA | @sec:tfp-four-glasses |
| 1952 | sợi của một phage đi vào, phần lớn cái vỏ ở lại bên ngoài | @sec:tfp-blender |
| 1953 | chuỗi xoắn kép | @sec:tfp-equal-pairs |
| 1958 | mỗi chuỗi xoắn mới có một mạch cũ | @sec:rpl-two-pictures |
| 1961 | những từ ba chữ, và ý tưởng về protein ức chế | @sec:cdn-one-two-three, @sec:swi-idea |
| 1966 | gần như cả bảng các từ đã được đọc ra | @sec:cdn-triplets |
| 1970 | một enzyme cắt đúng ở từ của nó | @sec:gtl-same-twice |
| 1972 | DNA từ hai nơi trong một cái vòng | @sec:gtl-one-ring |
| 1974 | hạt gồm tám histone, đoán trước được nhờ phép cân | @sec:pkg-eight |
| 1977 | những vòng lặp trong kính hiển vi điện tử: gen nằm thành từng mảnh | @sec:rnp-picture-1977 |
| 1977 | một cách để đọc các chữ | @sec:sqc-ladder |
| 1978 | vi khuẩn làm ra hai chuỗi của insulin người | @sec:gtl-two-short-genes |
| 1982 | một RNA tự cắt mình mà không cần protein | @sec:rnp-tube-1982 |
| 1985 | bài báo đầu tiên về PCR | @sec:pcr-thirty |
| 1997 | cái hạt với các nguyên tử của nó | @sec:pkg-eight |
| 2000 | nửa lớn của ribosome với các nguyên tử của nó | @sec:rbs-old-enzyme |
| 2001 | bản nháp của văn bản người | @sec:sqc-last-eight |
| 2012 | trong ống nghiệm, Cas9 cắt ở nơi RNA dẫn đường của nó chỉ | @sec:cpr-guide |
| 2022 | văn bản người không còn khoảng trống, trừ Y | @sec:sqc-last-eight |

Danh sách này ngắn, và chỉ có những gì cuốn sách kể. Đứng sau mỗi dòng là nhiều con người hơn số tên mà một trang chứa được.
