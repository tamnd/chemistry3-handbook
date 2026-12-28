---
title: Các trợ thủ của những tế bào lớn
source: content/B3-molecular-biology-for-chemists/06-transcription/05-the-helpers-of-large-cells.md
source_hash: 1bd07b68
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy đưa cỗ máy mù ra khỏi thư viện nhỏ và đặt nó vào thư viện của bạn. Một tế bào người có 6,11 tỉ chữ trên hai mạch của một bộ. TATAAT đứng ở đó 1,5 triệu lần do ngẫu nhiên. Hai hộp sáu chữ, cả hai không có lỗi, vẫn sẽ xuất hiện 360 lần do ngẫu nhiên, và với kiểu viết sai chính tả thường thấy thì còn nhiều hơn hẳn.

Và còn tệ hơn nữa. Chỉ khoảng một phần tư số gen người có một hộp TATA [@wikipediatatabox2026]. Nó là họ hàng của hộp −10, và nó đứng trước chỗ bắt đầu khoảng 30 chữ. Các gen khác không có nó.

Vậy một tế bào lớn làm sao tìm ra chỗ bắt đầu? *Bằng cách không giao việc cho chỉ một người đọc.*

## Một trợ thủ {#sec:trx-helper}

::: definition def:trx-transcription-factor (Yếu tố phiên mã) {lean="none: một định nghĩa của một từ, không có gì để chứng minh"}
Một **yếu tố phiên mã** là một protein gắn vào DNA ở những chữ nhất định và làm cho một RNA polymerase khởi đầu ở một gen dễ hơn hoặc khó hơn.
:::

Người ta cho rằng khoảng 1600 protein của người là những yếu tố như thế [@wikipediatranscriptionfactor2026]. Chúng ta gọi là *trợ thủ* những protein làm cho việc khởi đầu dễ hơn.

Các từ mà các trợ thủ đọc cũng ngắn. Trong bộ gen, một trợ thủ cũng lạc lối như cỗ máy đã lạc. Nhưng nếu một chỗ bắt đầu cần các từ của *nhiều* trợ thủ nằm cạnh nhau thì số chữ cộng lại, và với tổng cộng 17 chữ thì bạn đã ở phía chắc chắn.

::: figure fig:trx-helpers {fig=b3-06-helpers-on-the-line width=1}
Một chỗ bắt đầu trong một tế bào lớn, vẽ phác. Vài trợ thủ ngồi ngay trước gen. Một trợ thủ ngồi ở xa trên dòng, và DNA uốn vòng lại cho đến khi trợ thủ ấy chạm vào những cái khác. Cỗ máy được giữ từ nhiều phía.
:::

Điều đó cũng giải thích vì sao cùng một bộ sách có thể làm ra một tế bào thần kinh và một tế bào gan. Các quyển sách như nhau. Các trợ thủ thì không. Với 1600 trợ thủ, viết được bao nhiêu địa chỉ, nếu mỗi gen đòi bốn trợ thủ? Chọn 4 trong 1600 thì có 270 tỉ cách. Chỉ có chừng 20 000 gen cần địa chỉ.

## Nhiều bàn tay yếu {#sec:trx-many-weak}

Một trợ thủ *làm* gì? Có cái thay đổi hình dạng của DNA. Có cái gọi các protein khác đến. Nhưng điều đơn giản nhất mà một trợ thủ làm được là giữ: một bên giữ vào từ của nó trên DNA và bên kia giữ vào cỗ máy. Đó là một bàn tay níu tay áo.

Một bàn tay đáng giá bao nhiêu? Hãy tính thử, với những con số tự đặt ra.

::: example ex:trx-many-weak-hands (Bốn bàn tay yếu)
Ở một chỗ bắt đầu nọ, cỗ máy gắn kém. Chỗ ấy có khách trong một phần nghìn thời gian. Một trợ thủ ngồi bên cạnh chạm vào cỗ máy, và cái chạm ấy đáng giá 5,94 kJ/mol. Như thế không nhiều. Sự xô đẩy ấm áp của nước lúc nào cũng đáng giá 2,6 kJ/mol.

Nhưng ở nhiệt độ cơ thể, 5,94 kJ/mol chính là một hệ số mười, vì $e^{5{,}94/(0{,}00831 \times 310)} = 10$. Trọng số của chỗ có khách là 0,001 so với 1 của chỗ trống. Mỗi trợ thủ làm nó lớn lên mười lần:

| Số trợ thủ | Trọng số | Phần thời gian |
| ---: | ---: | ---: |
| 0 | 0,001 | 0,1 % |
| 1 | 0,01 | 1,0 % |
| 2 | 0,1 | 9,1 % |
| 3 | 1 | 50 % |
| 4 | 10 | 91 % |

*Kiểm tra.* Tỉ lệ là $w/(1 + w)$, vậy với trọng số 1 nó phải là một nửa.

*Nhìn lại.* Mỗi trợ thủ thêm cùng một năng lượng nhỏ. *Các năng lượng cộng lại, và vì vậy các hệ số nhân với nhau.* Bốn cái chạm, mỗi cái quá yếu để đáng kể, biến một gen gần như im lặng thành một gen gần như lúc nào cũng có khách.
:::

::: figure fig:trx-many-weak {fig=b3-06-many-weak-make-one-strong width=1}
Phần thời gian mà một chỗ bắt đầu có khách, với không đến bốn trợ thủ (năng lượng tự đặt ra). Trợ thủ thứ nhất dường như không làm gì. Trợ thủ thứ ba tạo ra sự khác biệt.
:::

Hãy nhìn hình dạng. Nếu bạn thêm *một* trợ thủ vào một gen im lặng, bạn gần như không thấy gì, một phần trăm. Một sinh viên có thể báo rằng trợ thủ này không có tác dụng. Nếu hai trợ thủ khác đã có ở đó, cũng trợ thủ ấy nâng tỉ lệ từ 9 lên 50 phần trăm. *Một trợ thủ làm được gì là tuỳ còn ai khác ở đó.* Trong tế bào điều này có ích: một gen chỉ được mở khi nhiều tin tức đến cùng một lúc.

Một trợ thủ cũng có thể làm theo chiều ngược lại. Một protein ngồi *ngay trên* chỗ bắt đầu thì giữ cỗ máy ở ngoài. Chương 10 đếm các trạng thái của một công tắc như thế.

## Những hạt chắn lối {#sec:trx-beads}

Trong một tế bào lớn còn một điều nữa mà bạn không thấy ở *E. coli*. DNA không để trần. Nó quấn quanh những hạt protein, khoảng 147 cặp trên mỗi hạt, trong 1,67 vòng [@wikipedianucleosome2026]. Chương 3 kể nhờ đó hai mét sợi nằm gọn trong một nhân như thế nào.

::: figure fig:trx-bead {fig=b3-06-bead-in-the-way width=1}
Hai chỗ bắt đầu. Chỗ thứ nhất nằm trên một hạt, và cỗ máy chỉ gặp mặt lưng của nó. Chỗ thứ hai nằm trong một đoạn tự do giữa hai hạt.
:::

Một từ nằm trên một hạt thì khó đọc. Một nửa số chữ của nó quay vào phía protein. Vậy một gen có thể bị đóng mà văn bản của nó không thay đổi gì, chỉ vì một hạt nằm sai chỗ. Trước những gen đang được dùng, các hạt bị đẩy sang bên, và một đoạn khoảng 200 chữ nằm tự do. Một số trợ thủ làm đúng việc này: chúng gọi đến những enzyme dời các hạt đi hoặc nới lỏng sự ôm giữ của chúng.

Trong *E. coli*, dòng chữ mở, trừ khi có thứ gì đóng nó lại. Trong một tế bào lớn, nó đóng, trừ khi có thứ gì mở nó ra. Đó là cùng một cỗ máy với điểm xuất phát ngược lại.

## Một bàn tay từ xa {#sec:trx-far}

Những trợ thủ lạ nhất không ngồi ở đâu gần gen. Các từ của chúng nằm trong những đoạn dài 50 đến 1500 chữ có tên là *enhancer*, tức là đoạn tăng cường. Một đoạn như thế có thể nằm trước gen, sau gen hoặc trong một intron, và xa đến một triệu chữ [@wikipediaenhancer2026]. Làm sao một thứ tác động được qua một khoảng cách như vậy?

Có xa không? Dọc theo dòng thì có. Một triệu cặp kéo thẳng ra dài một phần ba milimét, còn một nhân chỉ rộng khoảng một phần trăm milimét. Nhưng dòng ấy không kéo thẳng. Nó nằm thành những vòng, và hai chỗ cách xa nhau trên dòng có thể là láng giềng trong không gian. Hãy nghĩ đến một cuộn len. Đầu sợi và cuối sợi có thể chạm nhau.

Vậy DNA tạo thành một vòng, trợ thủ ở chỗ xa chạm vào cỗ máy ở chỗ bắt đầu, và các protein ở chân vòng giữ cho nó khép. Với một số gen, một đoạn như thế làm số lời nhắn tăng lên một trăm lần.

::: check chk:trx-far-place
::: figure fig:trx-check-far {fig=b3-06-check-far-place width=1}
Cùng một gen trong bốn tế bào. Đoạn màu cam là chỗ xa, hình tròn là trợ thủ của nó, và quả cầu xám là một hạt.
:::

1. Ở tế bào nào trong bốn tế bào bạn chờ đợi nhiều lời nhắn?
2. Mỗi tế bào còn lại thiếu gì?
3. Có người cắt bỏ chỗ xa trong tế bào b. Những chữ nào của *lời nhắn* thay đổi?
:::

Nhìn lại một lần cuối. Trong chương này, từ "đọc" xuất hiện suốt. Cỗ máy đọc, sigma đọc, các trợ thủ đọc. Không cái nào có mắt. Một mạch bên của protein nằm trong rãnh của chuỗi xoắn và chạm vào mép các cặp, và nơi nào các mép khớp thì nó ở lại lâu hơn một chút. Tất cả những gì còn lại, từ vi khuẩn bật một gen khi trời nóng đến tế bào trong lá gan của bạn, đều được dựng nên từ việc ở lại lâu hơn một chút.
