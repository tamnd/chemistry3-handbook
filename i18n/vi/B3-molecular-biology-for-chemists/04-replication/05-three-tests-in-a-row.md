---
title: Ba lần kiểm tra liên tiếp
source: content/B3-molecular-biology-for-chemists/04-replication/05-three-tests-in-a-row.md
source_hash: 7f744dfb
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta có hai người kiểm tra. Cái túi để lọt một chữ sai trong 100 000 chữ, và lần nhìn thứ hai để lọt một trong 100 chữ sai ấy. Chưa ai trong hai người đến gần được một phần mười tỉ. Và chỉ còn một người nữa sẽ đến.

## Nhân lên {#sec:rpl-product}

::: law law:rpl-product-of-errors (Các lần kiểm tra liên tiếp thì nhân với nhau) {lean="none: một quy tắc xác suất cho các lần kiểm tra không phụ thuộc vào nhau"}
Cho lần kiểm tra thứ nhất để lọt phần $e_1$ của các lỗi, lần thứ hai để lọt phần $e_2$, và cứ thế. Nếu không lần nào phụ thuộc vào việc các lần khác đã làm thì phần lọt qua tất cả là tích
$$ e = e_1 \cdot e_2 \cdot e_3 \cdots $$ {#eq:rpl-product}
:::

Hãy trở lại dự đoán của bạn. Ba người kiểm tra, mỗi người một phần trăm, để lọt $0{,}01^3$, tức là một phần triệu. Trong một triệu chi tiết hỏng, *một* cái lọt ra. Còn ba người bạn lúc nào cũng bỏ sót đúng những thứ như nhau? Họ là một người kiểm tra được trả lương ba lần. Mười nghìn chi tiết lọt ra. Tất cả nằm ở chữ "nếu" nhỏ bé trong định luật. Hãy nhớ lấy nó.

::: figure fig:rpl-three-tests {fig=b3-04-three-tests interactive=three-tests width=1}
Một trăm triệu chữ đi qua ba cổng. Sau cổng thứ nhất còn khoảng 1000 chữ sai, sau cổng thứ hai còn 10, và sau cổng thứ ba còn một phần trăm chữ: cứ một trăm mẻ như thế mới có một chữ sai. Trên màn hình, bạn đi từ cổng này đến cổng khác.
:::

::: example ex:rpl-three-tests (Bao nhiêu lỗi trong một bản chép?)
Một bài tổng quan cho các phần sau đây với *E. coli* [@fijalkowska2012]: cái túi $10^{-5}$, lần nhìn thứ hai $10^{-2}$, và lần kiểm tra thứ ba, lát nữa sẽ đến, $10^{-3}$. Tích là $10^{-10}$.

Một bản chép có $2 \times 4{,}64 = 9{,}28$ triệu chữ mới. Vậy có
$$ \qty{9.28}{} \times 10^6 \times 10^{-5} = 93 $$
chữ sai đi vào. Sau lần nhìn thứ hai còn 0,93. Sau lần kiểm tra thứ ba còn 0,00093: cứ khoảng 1100 bản chép thì có một lỗi.

*Nói cho dễ hiểu.* Mười một trăm vi khuẩn phân chia, và ở một trong số đó có một chữ sai.
:::

## Lần kiểm tra thứ ba đến sau {#sec:rpl-mismatch-repair}

Cái chạc đã đi tiếp, và một cặp sai nằm trong chuỗi xoắn đã hoàn thành. Ở đó nó tạo thành một chỗ gồ nhỏ, vì đường viền của nó không phải là đường viền của một cặp đúng. Một protein trượt dọc theo sợi, tìm thấy chỗ gồ và gọi các protein khác. Chúng cắt mạch *mới*, lấy ra một đoạn dài của nó cùng với chữ sai, và một polymerase điền vào chỗ trống.

Nhưng khoan đã. Hãy nhìn một cặp sai, chẳng hạn G đối diện T. Chữ nào trong hai chữ là lỗi? *Bản thân cặp ấy không cho bạn biết.* Nếu bạn sửa nhầm chữ thì bạn đã làm cho lỗi thành vĩnh viễn. Trong một nửa số trường hợp, bạn sẽ gây hại.

::: figure fig:rpl-which-strand {fig=b3-04-which-strand-is-new width=1}
Một cặp sai và hai mạch. Mạch cũ mang những cái dấu nhỏ, mạch mới chưa có dấu nào. Vì vậy khâu sửa chữa cắt mạch không có dấu.
:::

*E. coli* có một câu trả lời đơn giản. Ở đâu DNA của nó có chữ GATC thì một enzyme gắn một nhóm methyl lên A. Việc này mất một lúc. Vì vậy trong vài phút, mạch cũ có các dấu của nó, còn mạch mới thì chưa có dấu nào [@fijalkowska2012]. Khâu sửa chữa cắt mạch *không có* dấu. Khi cả hai mạch đều có dấu thì cơ hội đã qua. Phần lớn các sinh vật khác không có những dấu như thế. Ở đó, khâu sửa chữa dường như tìm ra mạch mới nhờ các đầu còn hở của nó, chẳng hạn đầu của các đoạn trên mạch theo sau [@wikipediamismatchrepair2026].

::: definition def:rpl-mismatch-repair (Sự sửa cặp base sai) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự sửa cặp base sai** tìm ra một cặp sai trong chuỗi xoắn đã hoàn thành ngay sau khi chép, cắt bỏ một đoạn của mạch *mới* quanh nó, rồi cho viết lại đoạn ấy.
:::

Một chữ sai lọt qua cả lần kiểm tra này thì được chép ở lượt sau, bây giờ là một cặp đúng. Từ đó trở đi, không cỗ máy nào tìm ra nó được nữa. Nó đã thành một [[mutation>|đột biến]], và Chương 5 bắt đầu ở đó.

## Bỏ đi một lần kiểm tra {#sec:rpl-take-away}

Ba con số ấy từ đâu ra? Người ta không nhìn thấy một lần kiểm tra đang làm việc. Nhưng người ta nhìn được những tế bào thiếu nó. Năm 2018, một nhóm đã làm thế với *E. coli*, và đọc toàn bộ DNA của nhiều dòng tế bào sau hàng nghìn thế hệ [@niccum2018]. Gọi $\mu$ là số đột biến mới cho một cặp và một lần chép.

| Tế bào | $\mu$ | Nhiều gấp | Trong một bản chép |
| --- | ---: | ---: | ---: |
| đủ ba lần kiểm tra | $2{,}1 \times 10^{-10}$ | 1 | 0,001 |
| không sửa cặp base sai | $2{,}4 \times 10^{-8}$ | 120 | 0,11 |
| không có lần nhìn thứ hai | $8{,}4 \times 10^{-7}$ | 4000 | 3,9 |
| không có cả hai | $1{,}25 \times 10^{-6}$ | 6000 | 5,8 |

::: figure fig:rpl-one-test-away {fig=b3-04-one-test-taken-away width=1}
Bốn tỉ lệ của bảng, trên một trục mà mỗi nấc là nhân mười. Cột nhạt màu là điều mà định luật về tích sẽ cho khi thiếu cả hai lần kiểm tra.
:::

::: example ex:rpl-one-test-less (Định luật có đúng không?)
Hãy đọc bảng với định luật trong tay. Khi không sửa cặp base sai, tỉ lệ tăng 120 lần, vậy lần kiểm tra này để lọt một trong 120. Khi không có lần nhìn thứ hai, nó tăng 4000 lần, vậy lần kia để lọt một trong 4000. Nếu hai lần ấy không phụ thuộc vào nhau thì các tế bào thiếu cả hai phải có số lỗi gấp
$$ 120 \times 4000 = \qty{480000}{} $$
lần. Chúng có số lỗi gấp 6000 lần. *Định luật không đúng ở đây, nó lệch đến 80 lần.*

Vì sao? Hãy nhìn hàng thứ ba. Không có lần nhìn thứ hai thì nhiều cặp sai ra khỏi cái chạc đến mức khâu sửa chữa không theo kịp. Nó bị ngập, và phần lớn các lỗi đi lọt qua. Vậy hàng này không phải mất một lần kiểm tra mà mất gần như hai.
:::

Đây là một bài học hay về chữ "nếu". Tích trong @ex:rpl-three-tests đúng cho một tế bào mà mỗi người kiểm tra có ít việc phải làm. Bỏ đi một người, và những người kia không còn như trước. Trong chính bài báo ấy có một dấu hiệu thứ hai của điều này: với thức ăn nghèo, khi tế bào lớn chậm, các tế bào không có lần nhìn thứ hai có ít lỗi hơn hẳn [@niccum2018].

Và bạn nên biết rằng các nguồn không thống nhất về con số thứ nhất. Bài tổng quan nói $10^{-5}$ cho cái túi. Các tế bào đã mất cả hai lần kiểm tra kia mắc 1,25 lỗi trong một triệu, ít hơn tám lần. Có lẽ cái túi trong tế bào tốt hơn trong ống nghiệm. Có lẽ ở các tế bào này vẫn còn một thứ gì đó giúp đỡ. Một câu nói cẩn thận là câu này: *cả ba cùng nhau cho khoảng $10^{-10}$, và mỗi phần chỉ được biết trong vòng mười lần.*

::: check chk:rpl-two-tests
::: figure fig:rpl-check-two-tests {fig=b3-04-check-two-tests width=1}
Bốn loại tế bào tưởng tượng, có và không có hai lần kiểm tra P và Q. Các cột cho thấy số lỗi trong một tỉ chữ.
:::

1. Trong @fig:rpl-check-two-tests, lần kiểm tra P làm bản chép tốt hơn bao nhiêu lần khi có Q? Còn khi thiếu Q?
2. P và Q có phụ thuộc vào nhau không?
3. Giả sử Q bị ngập ngay khi thiếu P. Cột nào thay đổi, và nó cao lên hay thấp xuống?
:::
