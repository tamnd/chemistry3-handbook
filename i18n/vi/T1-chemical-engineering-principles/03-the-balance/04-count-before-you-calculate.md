---
title: Đếm trước khi tính
source: content/T1-chemical-engineering-principles/03-the-balance/04-count-before-you-calculate.md
source_hash: 38c1d124
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người đưa cho bạn một bản vẽ với bốn dòng, sáu con số, và bảo "tìm các số còn lại". Có làm được không? Bạn có thể bắt tay vào tính và xem mình đi được đến đâu. Nửa giờ sau bạn biết rằng thiếu một con số. Hoặc bạn đếm, và biết điều đó sau một phút.

## Ổ khoá và chìa khoá {#sec:mbl-locks-and-keys}

Mỗi con số bạn chưa biết là một ổ khoá. Mỗi phương trình là một chìa khoá. Một chìa mở được một ổ, không mở được hai.

::: figure fig:mbl-locks-and-keys {fig=t1-03-locks-and-keys width=1 interactive=mbl-add-a-number}
Ba cái hộp với ổ khoá và chìa khoá của chúng. Trái: ổ nào cũng có chìa. Giữa: còn một ổ không mở được. Phải: thừa một chìa. Trong bản chuyển động, bạn thêm hoặc bớt các con số và theo dõi phép đếm.
:::

::: definition def:mbl-free (Còn bao nhiêu số tự do) {lean="none: định nghĩa một phép đếm, không có gì để chứng minh"}
Lấy số những con số bạn chưa biết, trừ đi số những phương trình nói lên điều mới. Phần còn lại là **số bậc tự do của bài toán cân bằng**:
$$ f = \text{số ẩn} - \text{số phương trình mới} . $$ {#eq:mbl-free}
:::

Trong sách này ta cũng nói *còn bao nhiêu số tự do*. Điều này không dính gì đến tự do của con người. Đó là số những con số mà vẫn phải có ai đó cho bạn biết. @fig:mbl-locks-and-keys có đủ ba trường hợp có thể xảy ra.

| $f$ | Nghĩa là gì | Bạn làm gì |
| -------------: | ----------------------------------- | ------------------------------------ |
| 0 | có bao nhiêu ổ thì có bấy nhiêu chìa | giải bài toán |
| 1 trở lên | thiếu chừng ấy con số | hỏi cho đủ, hoặc chọn một cơ sở |
| dưới 0 | đã đo nhiều hơn mức cần | dùng con số thừa để thử lại |

## Đếm các con số như thế nào {#sec:mbl-count-the-locks}

Một dòng có hai chất thì có hai con số. Bạn có thể lấy lưu lượng và phần của đường. Phần của nước không phải là con số thứ ba: các phần cộng lại bằng một, nên suy ra được nó (@fig:mbl-sum-of-fractions-is-a-key). Một dòng có ba chất thì có ba con số, là lưu lượng và hai phần. Một dòng nước nguyên chất có một con số.

::: figure fig:mbl-sum-of-fractions-is-a-key {fig=t1-03-sum-of-fractions-is-a-key width=1}
Các phần của một dòng cộng lại bằng một. Biết mọi phần trừ một phần thì bạn cũng biết phần cuối cùng. Chiếc chìa này không ai đưa cho bạn, vì lúc nào bạn cũng có sẵn.
:::

Quy tắc rất ngắn: **một dòng có bao nhiêu chất thì có bấy nhiêu con số.** Bây giờ hãy đếm phương trình. Một cái hộp có một phép cân bằng cho mỗi chất. Với đường và nước thì có hai.

Nhưng còn phép cân bằng cho toàn bộ khối lượng nữa. Thế chẳng phải là ba sao? Hãy thử xem. Viết phép cân bằng của đường và phép cân bằng của nước, rồi cộng hai dòng ấy lại. Kết quả là phép cân bằng của toàn bộ khối lượng, đúng từng chữ. Nó chỉ là một bản sao.

::: figure fig:mbl-keys-that-fit-the-same-lock {fig=t1-03-keys-that-fit-the-same-lock width=1}
Ba phép cân bằng cho hai chất. Cộng hai phép đầu thì ra phép thứ ba. Bạn được chọn hai phép bất kì trong ba phép ấy.
:::

Vậy với hai chất, bạn có hai phương trình mới, và được chọn lấy hai phương trình nào cũng được. Ở @fig:mbl-keys-that-fit-the-same-lock, chìa thứ ba không mở được ổ nào còn đang khoá. Với si-rô, ta đã lấy "đường" và "toàn bộ khối lượng", vì cách ấy ngắn nhất. Nước còn để dành cho bước kiểm tra, và đó là một cách kiểm tra đàng hoàng: nó tìm ra mọi chỗ bạn tính nhầm trên đường đi.

::: figure fig:mbl-count-by-hand {fig=t1-03-count-by-hand width=1}
Phép đếm cho bài si-rô. Mỗi con số có một vòng tròn. Năm con số trong ba dòng, đã biết ba, có hai phép cân bằng: không còn số nào tự do.
:::

@fig:mbl-count-by-hand cho thấy cách đếm bằng tay. Đi từ mũi tên này sang mũi tên khác, vẽ một vòng tròn cho mỗi con số. Tô kín những vòng bạn đã biết. Rồi đếm những vòng còn trống, và trừ đi một cho mỗi chất.

::: example ex:mbl-count (Ba bản vẽ, chỉ đếm mà không giải)
*A. Nhà máy nước biển.* Ba dòng có muối và nước nên có $3 \times 2 = 6$ con số. Đã biết dòng vào cùng phần muối của nó, và hai phần muối của hai sản phẩm: 4 số. Vậy còn 2 ẩn. Có 2 phép cân bằng.
$$ f = 2 - 2 = 0 $$
Có một đáp số. Bạn đã có nó rồi, ở @ex:mbl-sea.

*B. Máy trộn.* Trộn 100 kg si-rô có 20 phần trăm đường với một thứ si-rô 60 phần trăm. Có một dòng chảy ra. Có 6 con số, đã biết 3. Vậy còn 3 ẩn.
$$ f = 3 - 2 = 1 $$
Thiếu một con số. Có bao nhiêu si-rô thứ hai? Hoặc hỗn hợp ngọt đến đâu? Biết một trong hai là đủ.

*C. Lò sấy.* 100 kg bánh mì có 38 phần trăm nước đi vào. Bánh mì sấy có 12 phần trăm nước đi ra, và cái cân ở cuối chỉ 75 kg. Nước đi ra riêng. Hai dòng bánh có 2 con số mỗi dòng, dòng nước có 1. Trong 5 con số ấy đã biết 4.
$$ f = 1 - 2 = -1 $$
Thừa một con số. Đừng buồn vì điều đó. Hãy tạm bỏ số 75 kg và tính ra nó: 62 kg phần khô chiếm 88 phần trăm thì được 70,5 kg. Cái cân thì nói 75. Trong bốn con số phải có ít nhất một số sai, và nếu không đếm thì bạn chẳng bao giờ hỏi đến.
:::

Nếu *không* cho lưu lượng nào cả, chỉ cho các phần, thì sao? Khi đó $f$ bằng 1, và con số còn thiếu là độ lớn của nhà máy. Bạn được tự cho lấy con số này. Đó là cơ sở tính toán ở Chương 2. "Chọn 100 kg" chẳng qua là tự rèn cho mình một chiếc chìa.

## Thừa một con số {#sec:mbl-one-too-many}

Ở trường, bài toán có đúng những con số nó cần. Trong nhà máy thì khác. Nhiều đường ống có đồng hồ đo, và người ta thích có nhiều số hơn mức cần. Bạn làm gì với những con số thừa?

Đây là một trường hợp nhỏ. Hai thứ si-rô có 20 và 60 phần trăm đường chảy chung vào nhau. Bạn không biết mỗi thứ có bao nhiêu. Ba dụng cụ cùng xem hỗn hợp: nó nặng 100 kg, có 30 kg đường, và có 72 kg nước. Bạn thấy ngay chỗ rắc rối, vì 30 với 72 không phải là 100.

::: figure fig:mbl-one-too-many {fig=t1-03-one-too-many width=1}
Mỗi số chỉ là một đường thẳng: mọi cặp lượng của hai thứ si-rô khớp với số chỉ ấy. Hai đường thẳng gặp nhau tại một điểm. Ba đường thẳng có sai số nhỏ thì tạo thành một hình tam giác nhỏ.
:::

Mỗi số chỉ cho một đường thẳng ở @fig:mbl-one-too-many. Đường thứ nhất và thứ hai gặp nhau ở 75 kg và 25 kg. Đường thứ nhất và thứ ba gặp nhau ở 80 và 20. Đường thứ hai và thứ ba gặp nhau ở 78 và 24. Đỉnh nào là sự thật? Có lẽ chẳng đỉnh nào. Dụng cụ nào cũng sai một chút, và sự thật nằm đâu đó gần hình tam giác.

Có hai cách giải quyết tồi. Một là lấy hai số chỉ mình thích và quên số thứ ba. Hai là bực mình. Cách tốt gồm hai phần. Nếu hình tam giác nhỏ cỡ sai số của các dụng cụ, hãy xê dịch mỗi số chỉ một chút cho đến khi ba đường gặp nhau, và xê dịch số kém chắc chắn nhất nhiều nhất. Nếu hình tam giác *lớn* hơn sai số nhiều, thì có một dụng cụ hỏng, hoặc bản vẽ của bạn thiếu một mũi tên. Khi đó hãy đi xem tận nơi.

Có thêm số chỉ không làm bài giải ngắn đi. Nhưng chúng cho bạn biết *sai số lớn đến đâu*, và không có cách nào khác để biết điều đó.

::: figure fig:mbl-check-can-it-be-solved {fig=t1-03-check-can-it-be-solved width=1}
Câu hỏi tự kiểm tra. Bốn bản vẽ. Đừng tính. Hãy nói cho từng bản vẽ: có một đáp số, thiếu một con số, hay thừa.
:::

::: check chk:mbl-count
1. Trả lời câu hỏi của @fig:mbl-check-can-it-be-solved.
2. Một dòng có dầu, nước và muối. Nó có bao nhiêu con số? Với ba chất này, một cái hộp cho bao nhiêu phương trình mới?
3. Về nồi cô đặc, có người bảo bạn: "nước mía có 15 phần trăm đường", rồi lại bảo: "nó có 85 phần trăm nước". Bạn vừa nhận được mấy con số?
4. Bạn đếm được $f = 1$, và đề bài không cho lưu lượng nào. Bạn làm gì? Bạn đếm được $f = 1$, mà đề bài *có* cho một lưu lượng. Bây giờ thì sao?
:::
