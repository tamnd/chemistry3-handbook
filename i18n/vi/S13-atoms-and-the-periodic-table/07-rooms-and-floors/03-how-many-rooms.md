---
title: Có bao nhiêu phòng?
source: content/S13-atoms-and-the-periodic-table/07-rooms-and-floors/03-how-many-rooms.md
source_hash: 80300146
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã gặp các phòng dạng s, p và d. Bây giờ chúng ta xếp chúng theo thứ tự, và nguyên tử trở thành một ngôi nhà (@fig:roo-house-with-floors).

::: figure fig:roo-house-with-floors {fig=s13-07-house-with-floors width=1}
Ba tầng đầu tiên của ngôi nhà. Mỗi ô nhỏ là một phòng có hai chỗ.
:::

Các tầng là các lớp electron. Chúng ta đánh số chúng 1, 2, 3 từ dưới lên, cũng như Chương 6 đã đánh số từ trong ra. Trên mỗi tầng có các căn hộ, và mỗi căn hộ có những phòng cùng một dạng.

::: informal (Trong sách này chúng tôi nói)
[Phân lớp electron]{.idx} là tất cả các orbital cùng dạng của một lớp. Tên của nó là số của lớp cùng với chữ cái chỉ dạng: 1s, 2s, 2p, 3s, 3p, 3d. Trong ngôi nhà, một phân lớp là một căn hộ.
:::

Mỗi tầng có thêm một căn hộ so với tầng bên dưới. Tầng thứ nhất chỉ có s. Tầng thứ hai có s và p. Tầng thứ ba có s, p và d. Không có căn hộ 1p và không có căn hộ 2d: các đám mây của hai bậc đầu không có những dạng này.

Căn hộ s có một phòng, căn hộ p có ba và căn hộ d có năm. Các số 1, 3, 5 là các số lẻ. Đến tầng thứ tư lại có thêm một căn hộ mới, và bạn đoán được nó có bao nhiêu phòng.

## Đếm số chỗ {#sec:roo-count-the-places}

@fig:roo-rooms-per-floor cộng các phòng của mỗi tầng. Có 1, 4 và 9 phòng. Mỗi phòng có hai chỗ. Vậy lớp thứ nhất có chỗ cho 2 electron, lớp thứ hai cho 8 và lớp thứ ba cho 18.

::: figure fig:roo-rooms-per-floor {fig=s13-07-rooms-per-floor width=1}
Các phòng của ba lớp đầu. Các mũi tên cho biết bao nhiêu electron ở vừa, chứ không phải một nguyên tử nào đó có bao nhiêu electron.
:::

Hãy nhìn lại các số 1, 4, 9. Chúng là 1 × 1, 2 × 2 và 3 × 3. Bạn có thể xếp các phòng của một tầng thành một hình vuông lát gạch (@fig:roo-twice-the-square).

::: figure fig:roo-twice-the-square {fig=s13-07-twice-the-square width=1}
Mỗi viên gạch là một phòng có hai electron. Các phòng của một tầng lấp đầy một hình vuông.
:::

Trên tầng nào cũng thế, hay chỉ trên ba tầng đầu? Bạn có thể thấy lí do ngay trên các viên gạch.

::: derivation der:roo-square (Vì sao các phòng lấp đầy một hình vuông)
1. Lớp thứ nhất có một căn hộ với một phòng. Đó là một hình vuông 1 × 1 viên.
2. Bây giờ hãy làm một hình vuông to thêm một hàng và một cột. Hình vuông cạnh 2 cần 2 viên cho hàng mới, 2 viên cho cột mới và 1 viên cho góc. Vậy là 5, tức là các viên có chữ d trong @fig:roo-twice-the-square. Hình vuông cạnh $n$ cần $n + n + 1$, tức là $2n + 1$.
3. Lớp tiếp theo có những căn hộ giống lớp bên dưới và thêm một căn hộ mới. Các căn hộ mới có 3, 5 và 7 phòng, mỗi lần thêm hai. Số viên gạch mới cũng là 3, 5 và 7, và $2n + 1$ tăng thêm 2 mỗi khi $n$ tăng thêm 1. Vậy căn hộ mới luôn lấp đầy hàng mới và cột mới, và hình vuông cạnh $n$ trở thành hình vuông cạnh $n + 1$.
4. Ta bắt đầu với 1 × 1, và mỗi bước đều giữ hình vuông. Vậy lớp $n$ có $n \times n$ phòng. Với hai electron trong mỗi phòng, lớp ấy có $2n^2$ chỗ.
:::

::: lean der:roo-square
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra cả hai số cho mọi lớp $n$. Việc các căn hộ có 1, 3, 5 phòng và cứ thế tiếp tục, cùng với việc mỗi phòng có hai chỗ, được đưa vào như dữ kiện có sẵn. Chứng minh này không nói được vì sao. Chính các nguyên tử cho biết là như vậy.
:::

::: example ex:roo-places (Số chỗ của lớp thứ ba)
Lớp 3 có các phân lớp 3s, 3p và 3d. Số phòng là
$$ 1 + 3 + 5 = 9 = 3 \times 3. $$
Mỗi phòng có hai chỗ, nên lớp này có chỗ cho
$$ 2 \times 9 = 18 $$
electron. Nói thành lời: *hai lần bình phương số của lớp*. Hãy thử với hai lớp đầu: 2 × 1 = 2 và 2 × 4 = 8.
:::

## Bảng tuần hoàn có đồng ý không? {#sec:roo-does-the-table-agree}

Một ngôi nhà trên giấy chẳng đáng gì nếu các nguyên tố không sống trong đó. Vậy chúng ta kiểm tra nó.

Nếu căn hộ p có sáu chỗ, phải có sáu nguyên tố lấp dần căn hộ ấy. Trong hàng của lithium, đó là boron, carbon, nitơ (nitrogen), oxygen, fluorine và neon. Vậy là sáu. Trong hàng bên dưới, chúng đi từ nhôm (aluminium) đến argon, và lại là sáu.

Nếu căn hộ d có mười chỗ, phải có mười nguyên tố lấp dần nó. Từ scandium (scanđi) đến kẽm (zinc) có mười nguyên tố.

Johannes Rydberg đã thấy rằng độ dài các hàng là hai lần một số bình phương, từ trước khi có ai biết lí do. Năm 1925, quy tắc của Pauli cho biết lí do [@pauli1946]. Vậy bảng tuần hoàn là bức tranh lâu đời nhất về ngôi nhà này.

## Bức tranh này sai ở đâu {#sec:roo-where-the-house-fails}

Bức tranh này sai ở các bức tường. Trong một ngôi nhà, bạn ở trong một phòng, và tường giữ bạn ở đó. Trong một nguyên tử, mọi đám mây chồng lên nhau, quanh cùng một hạt nhân. Đám mây 2s còn vào đến tận giữa đám mây 1s.

Nó cũng sai ở các phòng trống. Phòng trong nhà vẫn có đó khi không ai ở. Một orbital trống thì không phải là một thứ bạn tìm thấy được trong nguyên tử. Nó cho biết một electron *sẽ* có đám mây nào.

Và nó có thể làm bạn hiểu lầm về các tầng. Trong ngôi nhà, tầng ba ở trên tầng hai tại mọi góc. Trong nguyên tử, năng lượng của các căn hộ cao sát nhau đến mức thứ tự của chúng là một câu hỏi riêng. Mục sau hỏi câu ấy.

::: misconception mis:roo-full-with-eight (Lớp nào cũng đầy khi có tám)
Kali có các lớp 2, 8, 8, 1. Vậy lớp thứ ba có vẻ đầy khi có tám, và "tám là đầy" trở thành một định luật ở trong đầu. Ý nghĩ này có một trợ thủ mạnh. Trong một nghiên cứu với hơn 300 học sinh, nhiều em đồng ý rằng lớp đầy làm cho hạt nào cũng bền [@taber2003].

Hãy đếm các phòng, như ở @sec:roo-count-the-places. Chỉ có lớp thứ hai là đầy khi có tám. Lớp thứ nhất đầy khi có 2, và lớp thứ ba có 18 chỗ. Ở argon, lớp thứ ba có 8 electron, và mười chỗ của nó ở 3d thì trống. Các số của kẽm là 2, 8, 18, 2.
:::

Bây giờ hãy quay lại dự đoán của bạn ở đầu chương. Lớp thứ ba chứa được nhiều hơn tám, và danh sách 2, 8, 8, 1 vẫn đúng. Vậy electron cuối cùng của kali có mười chỗ trống ở lớp thứ ba, mà nó lại vào lớp thứ tư. Ngôi nhà không cho biết vì sao.

::: check chk:how-many-rooms
1. Bao nhiêu electron ở vừa trong 2p? Bao nhiêu trong 3d?
2. Tên nào trong các tên này không thể có: 1s, 1p, 2p, 2d, 3d?
3. Lớp thứ hai đã đầy. Trong đó có bao nhiêu mũi tên chỉ lên, và bao nhiêu chỉ xuống?
4. Argon có các lớp 2, 8, 8. Phân lớp nào của lớp thứ ba đã đầy, và phân lớp nào trống?
:::
