---
title: Sự trôi
source: content/M1-polymer-chemistry/09-two-monomers-at-once/03-the-drift.md
source_hash: f9758418
translator: agent:vi-2026-12
reviewed_by: ""
---

Những mạch đầu tiên lấy bốn A cho mỗi B. Tốt cho các mạch. Nhưng việc ấy làm gì với bình?

## Cái được ưa thích đi trước {#sec:cop-goes-first}

Lấy 1000 phân tử, 500 A và 500 B. Cho 100 phân tử trong đó đi vào mạch. Theo quy tắc của ta, chừng 79 là A và 21 là B. Bây giờ còn 421 A và 479 B. Hỗn hợp không còn là nửa nọ nửa kia nữa. Các mạch tiếp theo lớn lên từ hỗn hợp *này*, nên chúng có ít A hơn các mạch đầu tiên. Và chúng cũng lại lấy A nhiều hơn phần đang có.

Giống như một bát hạt điều và nho khô trong một bữa tiệc, khi mọi người khách đều thích hạt điều hơn. Nắm đầu tiên phần lớn là hạt điều. Người khách cuối cùng được nho khô. Không người khách nào đổi ý. Cái bát đã thay đổi.

Sự thay đổi này của hỗn hợp, và của các mạch cùng với nó, gọi là **sự trôi.**

::: figure fig:cop-drift-of-the-mix {fig=m1-09-drift-of-the-mix width=1 interactive=drift-of-the-mix}
Cặp mô hình của chúng ta, bắt đầu với lượng bằng nhau. Hỗn hợp còn lại, các mạch đang được tạo ra lúc này, và mọi mạch gộp lại, theo độ chuyển hoá. Trong hình chuyển động, bạn chọn độ chuyển hoá và thấy một mạch của khoảnh khắc ấy.
:::

::: example ex:cop-drift (Từ mạch đầu tiên đến mạch cuối cùng)
Ta đi từng bước nhỏ, như với 1000 phân tử, chỉ khác là một chương trình làm việc ấy với 4000 bước. Các con số là phần của A.

| độ chuyển hoá | hỗn hợp | các mạch đang tạo ra | mọi mạch cho đến lúc ấy |
| ---: | ---: | ---: | ---: |
| 0 % | 0,50 | 0,80 | 0,80 |
| 10 % | 0,47 | 0,78 | 0,79 |
| 30 % | 0,39 | 0,72 | 0,76 |
| 50 % | 0,28 | 0,60 | 0,72 |
| 70 % | 0,13 | 0,37 | 0,66 |
| 90 % | 0,01 | 0,03 | 0,55 |

Hãy theo cột thứ ba. Khi một nửa đã chuyển hoá, các mạch mới vẫn có A nhiều hơn B. Ở 70 % thì đã ngược lại. Ở 90 % có 3 A trong 100 đơn vị. Đó là các cột của @fig:cop-opening, từ trái sang phải.
:::

Cột cuối cùng phải kết thúc ở 0,50. Khi mọi thứ đã phản ứng, tất cả những gì từng ở trong bình đều ở trong các mạch. Vậy trung bình ở cuối là đúng, và nó chẳng nói gì về từng mạch một.

## Làm bằng tay, cho cặp của chúng ta {#sec:cop-by-hand}

Với phần lớn các cặp, một chương trình phải làm các bước nhỏ. Với cặp 4 và 1/4, bạn làm được trên một tờ khăn giấy, và việc này đáng làm.

Cả hai loại đầu nhận A và B theo tỉ lệ $4 f_1 : f_2$. Vậy trong mỗi bước nhỏ, A đi nhanh gấp bốn lần B, *mỗi loại so với phần còn lại của chính nó*. Trong khoảng thời gian mà B giảm còn một nửa, A giảm một nửa đến bốn lần liền. Như thế là còn một phần mười sáu.

$$ \frac{\text{A còn lại}}{\text{A lúc đầu}} = \left( \frac{\text{B còn lại}}{\text{B lúc đầu}} \right)^{4} . $$ {#eq:cop-fourth-power}

Hãy thử xem. Từ 500 B còn 250. Từ 500 A còn $500/16 = 31$. Cả thảy còn 281 trong 1000, vậy độ chuyển hoá là 72 %. Phần của A trong hỗn hợp là $31/281 = 0{,}11$. Hãy nhìn vào bảng, giữa 70 % và 90 %. Khớp.

Hơn một chút ở mỗi bước thì đến cuối rơi rất dốc. Bạn biết điều này từ các chu kì bán huỷ của Tập P4: hai chất có chu kì bán huỷ khác nhau không ở bên nhau được lâu.

## Trung bình che nó đi {#sec:cop-mean-hides}

::: figure fig:cop-mean-hides {fig=m1-09-mean-hides-the-spread width=1}
Mọi mạch của cặp mô hình ở độ chuyển hoá 90 %, xếp theo phần A của chúng. Trung bình của tất cả là 0,55, nhưng chỉ có 11 trong 100 đơn vị nằm trong các mạch từ 0,5 đến 0,6.
:::

Một phòng thí nghiệm lấy sản phẩm đã xong và đo xem trong đó có bao nhiêu A: 55 trong 100 đơn vị. Đúng. Vậy mà các mạch trong đó đi từ 80 trong 100 xuống đến gần như không có gì (@fig:cop-mean-hides). Giống như một gia đình có một người bà 80 tuổi và một đứa cháu 2 tuổi. Tuổi trung bình là 41, và ở bàn ăn chẳng ai 41 tuổi.

Điều ấy có quan trọng không? Thường là có. Các mạch nhiều A và các mạch nhiều B có thể không trộn lẫn tốt với nhau. Một chất dẻo trong suốt có thể bị đục, một chất dẻo dai có thể bị giòn. Ở đây chúng tôi chỉ nói điều này như một lời cảnh báo. Vì sao hai loại mạch tách khỏi nhau là câu hỏi của Tập M4.

Và nó là một cái bẫy cho phép đo. Nếu bạn muốn biết những mạch *đầu tiên* trông ra sao, bạn phải nhìn chúng trước khi hỗn hợp thay đổi. Các lần chạy trong bài báo năm 2020 mà ta dùng ở dưới đã được dừng khi chưa đến một phần mười phản ứng [@peltekoff2020]. Bây giờ bạn biết vì sao.

## Làm sao giữ cho nó không đổi {#sec:cop-keep-constant}

Một nhà máy muốn mọi mạch giống nhau thì có thể làm gì? Với @fig:cop-drift-of-the-mix trước mặt, bạn tự tìm ra ba cách.

1. *Dừng sớm.* Một phần mười đầu tiên của các mạch gần như đều giống nhau. Nhưng khi ấy phải lấy chín phần mười monomer ra và dùng lại.
2. *Bắt đầu ở chỗ cắt.* Ở hỗn hợp đẳng phí của @eq:cop-azeotrope, không có gì trôi. Nhưng khi ấy chất dẻo có thành phần mà tự nhiên cho bạn, chứ không phải thành phần bạn mong muốn. Và nhiều cặp không có chỗ cắt nào.
3. *Trả lại cái đã bị lấy đi.* Các mạch lấy bốn A cho mỗi B. Vậy hãy để bốn A và một B chảy vào, nhanh đúng bằng lúc chúng đi. Hỗn hợp vẫn nửa nọ nửa kia, và mỗi mạch mới giống mạch đầu tiên.

::: figure fig:cop-feed {fig=m1-09-feed-to-stay-constant width=1}
Cách thứ ba, như một ý tưởng chứ không phải một công thức pha chế. Hỗn hợp có A nhiều bằng B. Cái chảy vào có thành phần của *mạch*, và nhờ thế hỗn hợp giữ nguyên.
:::

Cách thứ ba làm nhiều người ngạc nhiên. Để giữ một hỗn hợp một và một, bạn không thêm vào một và một. Bạn thêm vào cái đang đi *ra*. Hãy nghĩ đến bồn tắm có vòi và lỗ thoát trong Chương 7.

Sự trôi không phải lúc nào cũng là một lỗi. Nếu nó chậm và ta muốn có nó, ta được một *copolymer chuyển dần*: những mạch bắt đầu với nhiều A và kết thúc với nhiều B, trong cùng một mạch [@wikipediacopolymer2026]. Nhưng muốn thế thì mỗi mạch phải sống lâu bằng cả phản ứng. Các mạch của chương này không làm được. Các mạch của Chương 10 thì được.

::: check chk:cop-first-and-last
::: figure fig:cop-check-first-and-last {fig=m1-09-check-first-and-last width=1}
Hai mạch của cặp mô hình từ cùng một bình, mỗi mạch mười sáu đơn vị.
:::

1. Mạch nào trong @fig:cop-check-first-and-last ra đời trước?
2. Với cặp của chúng ta, thương A chia B trong mạch gấp bốn lần thương trong hỗn hợp. Khi mỗi mạch ra đời thì hỗn hợp ra sao? (Mười sáu đơn vị là ít, nên câu trả lời của bạn chỉ là áng chừng.)
3. Có người nói: "Chắc bình được khuấy không đều, nếu không thì các mạch phải giống nhau." Bạn trả lời thế nào?
:::
