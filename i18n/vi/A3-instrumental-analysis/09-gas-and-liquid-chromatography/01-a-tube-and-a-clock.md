---
title: Một cái ống và một chiếc đồng hồ
source: content/A3-instrumental-analysis/09-gas-and-liquid-chromatography/01-a-tube-and-a-clock.md
source_hash: 33154777
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đám đông rời sân vận động khi tiếng còi vang lên. Đi được một kilômét, họ đã thành một hàng người dài. Ai cũng đi nhanh gần như nhau, vậy sao lại thành một hàng dài?

::: figure fig:clm-stadium {fig=a3-09-leave-the-stadium width=1}
Một đám đông ở cổng và sau một kilômét. Có người đã dừng lại để nói chuyện, để mua gì đó hoặc để buộc dây giày.
:::

Bạn đã biết câu trả lời từ những chiếc ghế của Chương 8. Hàng người trong @fig:clm-stadium do những *lần dừng* tạo ra. Hãy đứng ở cuối đường với một chiếc đồng hồ, và bạn không cần đi theo ai cả. Bạn chỉ việc ghi lại mỗi người đi qua lúc nào.

## Từ dải giấy đến cái ống {#sec:clm-strip-to-tube}

::: figure fig:clm-rolled {fig=a3-09-strip-becomes-a-tube width=1}
Dải giấy của Chương 8 trở thành một cái ống. Lớp bột đứng nguyên, chất lỏng chảy qua, và một đầu dò chờ ở cuối.
:::

Dải giấy có hai điểm yếu. Nước trên đó chảy mỗi lúc một chậm, và nó kết thúc ở mép giấy. Vì thế người ta cho bột vào một cái ống, bịt lại rồi đẩy chất lỏng qua. Một cái ống nhồi đầy như thế gọi là *cột* (@fig:clm-rolled). Chất lỏng vẫn là pha động, và chất nhồi là pha tĩnh.

::: figure fig:clm-three-views {fig=a3-09-three-views-column width=1}
Một cái cột theo ba cách nhìn. Trên màn hình, mỗi loại khách trở thành một ngọn đồi.
:::

Với một phân tử thì điều gì thay đổi? Không gì cả. Nó trôi, ngồi xuống, buông ra rồi lại trôi, như ở phần giữa của @fig:clm-three-views. Cái thay đổi là câu hỏi ta đặt ra. Trên dải giấy, mọi phân tử có cùng một *thời gian*, và ta hỏi chúng đi được bao xa. Trong cột, mọi phân tử có cùng một *quãng đường*, và ta hỏi khi nào chúng đến.

::: definition def:clm-retention-time (Thời gian lưu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thời gian lưu** $t_\mathrm{R}$ của một chất là thời gian từ lúc mẫu đi vào cột đến đỉnh của pic của nó ở đầu dò. Thời gian của một chất không bao giờ dừng lại là $t_0$.
:::

::: figure fig:clm-read-peak {fig=a3-09-read-a-peak width=1}
Những gì bạn đọc được từ một pic: thời gian, chiều cao, hai bề rộng, diện tích và cái đuôi. Cái gợn nhỏ bên trái là của chất chưa hề dừng lại.
:::

Hãy dành một phút cho @fig:clm-read-peak, vì cả chương dùng những từ trong đó. Đồ thị này là một *sắc kí đồ*: tín hiệu của đầu dò theo thời gian. Cái gợn nhỏ đầu tiên đến từ một thứ mà chất nhồi không giữ, chẳng hạn một chút chất lỏng đã dùng để hoà tan mẫu. Nó đánh dấu $t_0$. Không gì có thể đến sớm hơn, vì không gì đi nhanh hơn chất lỏng.

Một pic có hai bề rộng, và đó là cái bẫy thường gặp. Một là bề rộng ở nửa chiều cao, $w_{1/2}$. Chương trình đo được nó rất tốt. Hai là bề rộng ở chân, $w$. Bạn kéo hai sườn thành hai đường thẳng xuống tới đáy, rồi đo giữa hai điểm mà chúng chạm đáy.

## Chất nào nghỉ, và nghỉ bao lâu? {#sec:clm-rested}

Mọi phân tử đều trôi trong cùng một thời gian $t_0$, vì chúng có cùng một quãng đường và lúc trôi thì nhanh như nhau. Phần còn lại của $t_\mathrm{R}$ là ngồi. Vậy phần thời gian mà một chất bị giữ là
$$ \frac{t_\mathrm{R} - t_0}{t_\mathrm{R}} . $$ {#eq:clm-rest-share}

::: figure fig:clm-late {fig=a3-09-late-because-it-rests width=1}
Ba chất trong một mô hình. Mỗi thanh cho thấy số phút một phân tử trôi và số phút nó nghỉ. Phần chuyển động dài như nhau ở cả ba chất.
:::

::: example ex:clm-rest (Ba thời gian và ba phần)
*Trong @fig:clm-late, cái gợn ra ở 1,5 phút và hai pic ở 3,0 và 6,0 phút. Mỗi chất đã nghỉ mất bao nhiêu phần thời gian của nó?*

*Lời giải.* Chất ở cái gợn không nghỉ chút nào. Chất ở pic thứ nhất nghỉ $3{,}0 - 1{,}5 = 1{,}5$ phút, tức là 0,50 thời gian của nó. Chất ở pic thứ hai nghỉ 4,5 phút, tức là 0,75.

*Kiểm tra.* Phần chuyển động là 0,50 và 0,25, và $0{,}50 \times 3{,}0 = 0{,}25 \times 6{,}0 = 1{,}5$ phút. Cả hai đã trôi lâu như nhau.
:::

Chương 8 đã hứa đặt tên cho một tỉ số: thời gian bị giữ ứng với mỗi phút trôi. Ở đây nó là
$$ \frac{t_\mathrm{R} - t_0}{t_0} , $$ {#eq:clm-held}
vậy bằng 1 với pic thứ nhất và bằng 3 với pic thứ hai. Những người làm việc với cột gọi nó là *hệ số lưu giữ* [@harveyac21]. Thật không may, vì trên dải giấy, chính mấy từ ấy lại chỉ $R_\mathrm{f}$, và hai con số này chạy ngược chiều nhau. Một vết đứng ở thấp có $R_\mathrm{f}$ nhỏ và có tỉ số @eq:clm-held lớn. Khi gặp mấy từ ấy ở đâu đó, hãy xem người ta đang nói về cột hay về bản mỏng. Trong sách này, lần nào chúng tôi cũng viết rõ tỉ số ra.

Con số này có đáng giá hơn thời gian không? Có, vì một lí do chính đáng. Cho bơm chạy nhanh hơn một chút, và mọi thời gian đều thay đổi. Tỉ số thì giữ nguyên, vì phần trôi và phần ngồi cùng ngắn lại. Vậy ta nhận ra một chất nhờ *tỉ số* của nó chứ không nhờ số phút, và tốt hơn nữa là so nó với một chất đã biết ngay trong ngày hôm ấy.

::: figure fig:clm-check-read {fig=a3-09-check-read-a-peak width=1}
Một pic với bốn mũi tên. Dùng cho @chk:clm-read.
:::

::: check chk:clm-read
1. Trong @fig:clm-check-read, mũi tên nào là thời gian lưu, mũi tên nào là $w_{1/2}$, và mũi tên nào là $w$? Mũi tên thứ tư là gì?
2. Dùng @fig:clm-check-read: chất ấy đã nghỉ mất bao nhiêu phần thời gian của nó?
3. Một người bạn tìm thấy một pic *trước* $t_0$. Bạn nghĩ sao?
4. Bơm chạy chậm đi một nửa. Điều gì xảy ra với $t_0$, với $t_\mathrm{R}$ và với tỉ số @eq:clm-held?
:::
