---
title: Một cái lỗ và một dòng điện
source: content/B3-molecular-biology-for-chemists/13-sequencing/03-a-hole-and-a-current.md
source_hash: 802ddb97
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái thang và các chấm nhìn xem một mạch được *dựng lên* như thế nào. Cách thứ ba không dựng gì cả. Nó lấy một mạch đã có sẵn và kéo mạch ấy qua một cái lỗ.

## Các ion kể về sợi {#sec:sqc-hole}

Hãy lấy một màng mỏng không cho ion nào đi qua, với nước muối ở cả hai bên. Trong màng có một cái lỗ, một protein có một đường ống xuyên qua. Hãy đặt lên hai bên màng một điện áp hơn một phần mười vôn một chút. Giờ các ion đi qua lỗ, và bạn đo được chúng dưới dạng một dòng điện.

Hãy cho một mạch đơn DNA đi vào lỗ. Các nhóm phosphate của nó mang điện tích âm, nên điện áp kéo nó về phía dương. Mạch ấy choán gần hết chỗ hẹp, và các ion phải lách qua bên cạnh nó. Dòng điện giảm xuống. *Giảm bao nhiêu thì tuỳ những chữ nằm trong chỗ hẹp.*

::: figure fig:sqc-strand-in-a-hole {fig=b3-13-strand-in-a-hole width=1}
Một cái màng, một cái lỗ protein, một mạch và các ion đi qua bên cạnh nó. Protein động cơ ở phía trên mở mạch kép ra và cho một mạch đi qua, từng bước một. Không vẽ theo tỉ lệ.
:::

Còn thiếu một điều. Nếu để mạch ấy tự do, điện áp kéo nó qua nhanh đến mức không phân biệt được chữ này với chữ sau. Vì vậy có một protein bám ở phía trên lỗ như bàn tay trên sợi dây thừng. Đó là một protein động cơ di chuyển dọc theo DNA. Nó mở mạch kép ra và thả một mạch xuống, từng chữ một [@jain2026].

::: example ex:sqc-current (Bao nhiêu ion cho một chữ?)
Hãy lấy một dòng điện 100 pA qua một cái lỗ, và một mạch đi 450 chữ mỗi giây. Có bao nhiêu ion đi qua trong lúc một chữ đi ngang?

Một dòng điện $1{,}00 \times 10^{-10}$ A là $1{,}00 \times 10^{-10}$ C mỗi giây. Một ion có một điện tích mang $1{,}602 \times 10^{-19}$ C. Vậy có $6{,}2 \times 10^8$ ion đi qua mỗi giây, và
$$ \frac{\qty{6.2}{} \times 10^8}{450} = \qty{1.4}{} \times 10^6 $$
trong số đó là cho một chữ.
:::

Đây là bí mật của phương pháp. Một phân tử chất màu trên một phân tử DNA thì khó thấy. Một chữ trong lỗ điều khiển hơn một triệu ion. *Cái lỗ là một bộ khuếch đại*, nên một phân tử duy nhất là đủ.

## Một cái cốc có chín vách {#sec:sqc-pore}

Người ta dùng cái lỗ nào? Một cái lỗ nổi tiếng được làm từ một protein có tên CsgG. Trong tự nhiên nó nằm ở lớp vỏ ngoài của *E. coli* và cho các sợi protein đi ra. Chín bản của nó đứng thành một vòng. Các máy dùng một dạng đã được thay đổi của nó [@jain2026].

::: figure fig:sqc-turn-the-pore {fig=b3-13-turn-the-pore width=1 interactive=turn-the-pore}
Cái lỗ CsgG từ bản ghi 4UV3 của Protein Data Bank [@pdb4uv3], nhìn từ bên cạnh và từ trên xuống. Mỗi chuỗi trong chín chuỗi là một sợi. Trong hình động, bạn có thể xoay nó và nhìn xuyên qua lỗ.
:::

Chúng tôi đã đo trong bản ghi này. Cái vòng cao khoảng 9 nm và rộng đến 12 nm. Bên trong có một khoang rộng, và ở đáy khoang có một cái lỗ. Quanh lỗ có 27 mạch bên, mỗi bản góp ba. Đo ngang qua nó từ nguyên tử đến nguyên tử thì được 1,27 nm. Trừ đi cỡ của hai nguyên tử, còn trống 0,93 nm. Các tác giả của cấu trúc này cho 0,9 nm [@goyal2014].

Một mạch kép rộng 2 nm. Vậy nó không lọt, còn một mạch đơn thì vừa lọt. Vì thế phải có ai đó mở mạch kép ra trước.

## Năm chữ nói cùng một lúc {#sec:sqc-five-at-once}

Giá mà có bốn mức dòng điện, một cho A, một cho C, một cho G và một cho T, thì tiện biết mấy. Thật ra có nhiều hơn hẳn. Chỗ hẹp dài bằng khoảng vài chữ, và mọi chữ nằm trong nó và gần nó đều góp phần vào dòng điện. Để có một hình dung dùng được, người ta lấy mỗi lần năm chữ [@teng2018; @jain2026]. Đó là một cách đơn giản hoá, vì các chữ láng giềng ở xa hơn cũng có một chút tiếng nói.

Có $4^5 = 1024$ từ năm chữ. Một số từ cho dòng điện gần như nhau. Vậy một bậc duy nhất trong dòng điện *không* cho biết từ của nó.

::: figure fig:sqc-steps {fig=b3-13-steps-in-a-current width=1}
Một đường ghi do tính toán. Ở mỗi bậc, mạch dời đi một chữ, và từ nằm trong chỗ hẹp thay đổi. Các dòng điện của những từ này là tự đặt ra cho trang này.
:::

Nhưng các từ đến thành hàng, và đó là chỗ giúp ta. Khi mạch dời đi một chữ, bốn trong năm chữ ở lại. Sau ACGTA chỉ có thể có bốn từ: CGTAA, CGTAC, CGTAG và CGTAT. Vậy mỗi chữ được thấy trong năm từ, từ này sau từ kia. Một chương trình tìm văn bản có *cả hàng* từ khớp với cả đường ghi tốt nhất. Đó là một trò chơi của xác suất và của nhiều luyện tập, và ngày nay những chương trình được huấn luyện trên các văn bản đã biết chơi trò ấy [@teng2018].

## Một khoảng lặng dài thì dài bao nhiêu? {#sec:sqc-silence}

Hãy nghĩ đến văn bản AAAAAAAAAA. Từ trong chỗ hẹp là AAAAA. Mạch dời đi, và từ là AAAAA. Rồi lại thế nữa. *Dòng điện không đổi.* Vậy cả mười chữ là một đoạn phẳng duy nhất, và chỉ có *thời gian* của nó mới nói được có bao nhiêu chữ.

Thiết bị ghi 4000 số đọc mỗi giây. Mạch đi qua 450 chữ mỗi giây, nên mỗi chữ có khoảng chín số đọc. Nếu bàn tay trên sợi dây thừng đều như đồng hồ, chỉ cần chia thời gian ra. Nhưng nó không đều. Trong một nghiên cứu về những đoạn đọc như thế, tốc độ thường gặp nhất là gần 450 chữ mỗi giây, và nó thay đổi từ đoạn đọc này sang đoạn đọc khác và cả trong một đoạn đọc. Ở những chỗ mất năm chữ liền hoặc hơn, mạch đã đi qua nhanh ít nhất gấp đôi [@delahaye2021].

::: figure fig:sqc-same-letter {fig=b3-13-same-letter-ten-times width=1}
Một đoạn phẳng trong một đường ghi do tính toán. Ở đây mười chữ đã đi qua, hay tám, hay mười hai?
:::

Kết quả thì đo được. Trong nghiên cứu ấy, khoảng một nửa số lỗi nằm trong những dãy chỉ gồm một chữ hoặc trong những đoạn ngắn lặp lại, và phần lớn là những chữ bị thiếu [@delahaye2021]. Chính bạn sẽ đếm điều này trong @lab:sqc-a-pore-that-stammers.

::: example ex:sqc-our-gene (Gen của chúng ta trong ba giây)
Gen insulin có 1431 chữ. Với 450 chữ mỗi giây, một mạch của nó đi qua trong $1431/450 = 3{,}2$ s.

Một tấm kính có các chấm cần 150 lượt cho 150 chữ, lượt nào cũng có rửa và chụp ảnh. Nhưng nó làm thế cho một tỉ chấm cùng một lúc.
:::

Trong phương pháp này không có đám đông nào để lạc nhịp. Một mạch duy nhất đi qua, và nó muốn dài bao nhiêu cũng được. Trong một dự án lớn, nhiều đoạn đọc dài hơn 100 000 chữ [@nurk2022]. Cái giá là cũng không có đám đông nào để bỏ phiếu. Một phân tử, một lần nhìn, và lỗi ở lại trong đoạn đọc.

## Ba cách cạnh nhau {#sec:sqc-three-ways}

::: figure fig:sqc-two-traces {fig=b3-13-two-traces-side-by-side width=1}
Một văn bản, hai đường ghi. Phía trên là bốn màu sau một cái thang: mỗi chữ một đỉnh. Phía dưới là một cái lỗ: mỗi từ năm chữ một bậc. Cả hai đều do tính toán.
:::

| | Cái thang | Các chấm | Cái lỗ |
| --- | --- | --- | --- |
| Người ta thấy gì | độ dài và màu | màu trong mỗi lượt | dòng điện |
| Ai nói | một đám đông chuỗi bị dừng | một đám đông đúng nhịp | một mạch |
| Độ dài của đoạn đọc | đến khoảng 900 chữ | 35 chữ năm 2008, 150 trong các phép tính của chương này | hàng nghìn, có đoạn hơn 100 000 |
| Cái gì kết thúc nó | các nấc quá sát nhau | đám đông lạc nhịp | hết mạch |
| Lỗi của một đoạn đọc | ít, trừ ở hai đầu | ít, nhiều hơn ở gần cuối | vài lỗi trong một trăm chữ |
| Lỗi điển hình | hai nấc nhập vào nhau | một chữ sai | thiếu một chữ trong một dãy |
| Số văn bản cùng một lúc | một trong mỗi làn | đến hàng tỉ | một trong mỗi lỗ |

Các con số thay đổi theo từng năm, và nhiều nhất là các con số của cái lỗ. Những cái lỗ mới và chương trình mới gây ít lỗi hơn. Điều ở lại là bài học của mỗi cột: *tín hiệu được tạo ra thế nào thì quyết định lỗi nào xảy ra.*

::: figure fig:sqc-check-pore {fig=b3-13-check-pore width=1}
Hai mảnh của một đường ghi từ một cái lỗ. Tính cho trang này.
:::

::: check chk:sqc-pore
Hãy nhìn @fig:sqc-check-pore.

1. Trong mảnh A bạn đếm được bảy lần đổi bậc, lần nào cũng sang một dòng điện khác. Mạch đã dời đi ít nhất bao nhiêu chữ?
2. Trong mảnh B có một đoạn phẳng, dài khoảng năm lần một bậc bình thường. Hãy viết ra hai văn bản cho kết quả này.
3. Một mạch kép đến cái lỗ mà không có protein động cơ. Điều gì xảy ra?
4. Người ta đổi chiều điện áp. Mạch bị kéo về phía nào?
:::
