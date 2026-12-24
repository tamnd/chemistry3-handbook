---
title: Số mol trong một cái ống
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/03-moles-in-a-pipe.md
source_hash: 2bcc23eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Tại sao lại có người đi đếm phân tử trong một cái ống? Nhà máy sữa thì không. Nó mua và bán theo kilôgam. Nhưng hễ có thứ gì *phản ứng* thì các phân tử gặp nhau từng phân tử một, và số kilôgam không còn cho bạn biết mỗi phân tử tìm được mấy bạn cặp. Lúc ấy bạn tính lưu lượng bằng mol.

::: definition def:ucf-molar-flow (Lưu lượng mol) {lean="none: một định nghĩa, không có gì để chứng minh"}
Khi lượng chất $n$ của một chất đi qua một chỗ trong thời gian $t$, **lưu lượng mol** ở chỗ đó là
$$ \dot n = \frac{n}{t} . $$ {#eq:ucf-molar-flow}
Lưu lượng khối lượng chia cho khối lượng mol là lưu lượng mol: $\dot n = \dot m/M$.
:::

::: figure fig:ucf-three-views-flow {fig=t1-02-three-views-flow width=1}
Một vòi nước, ba cách nói. Bên trái: những gì bạn thấy. Ở giữa: các phân tử đang chảy đến, được vẽ quá to và quá ít. Bên phải: lưu lượng với ba đơn vị.
:::

Vòi nước của @ex:ucf-tap cho 0,125 L nước mỗi giây. Đó là 124,8 g, và với 18,015 g cho mỗi mol thì
$$ \dot n = \frac{\qty{124.8}{g/s}}{\qty{18.015}{g/mol}} = \qty{6.93}{mol/s} . $$
Tính bằng phân tử, đó là khoảng $4\times10^{24}$ mỗi giây, một con số có 25 chữ số (@fig:ucf-three-views-flow). Không ai đọc nổi nó, và vì thế mới có mol.

::: example ex:ucf-tonne-a-day (Một tấn mỗi ngày)
*Câu hỏi.* Một nhà máy nhỏ làm ra một tấn ammonia mỗi ngày. Mỗi giây là bao nhiêu mol?

*Một ngày.* Một ngày có $24 \times 3600 = 86{\,}400$ giây.

*Số mol.* Một mol \ce{NH3} nặng 17,031 g, và một tấn là 1 000 000 g:
$$ \dot n = \frac{\qty{1000000}{g}}{\qty{17.031}{g/mol} \times \qty{86400}{s}} = \qty{0.680}{mol/s} . $$

*Nhìn lại.* Một tấn mỗi ngày nghe thật nhiều. Tính ra là khoảng 12 g mỗi giây, nặng bằng hai ba đồng xu. Nhà máy lớn trông hiền hơn khi bạn đếm theo giây.
:::

## Hai cách chia phần một hỗn hợp {#sec:ucf-two-shares}

Không khí có 78 phần trăm nitơ. Hay là 76 nhỉ? Sách nào cũng có thể ghi số này hoặc số kia, và cả hai đều đúng. Số thứ nhất đếm phân tử, số thứ hai cân chúng lên.

Mỗi chất trong một hỗn hợp có hai loại phần. *Phần khối lượng* $w$ là khối lượng của chất ấy chia cho khối lượng của tất cả. *Phần mol* là lượng chất của nó chia cho lượng chất của tất cả. Với chất lỏng, ta viết phần mol là $x$, với chất khí là $y$. Ở khí loãng, phần mol cũng là phần thể tích, vì mỗi mol chiếm một chỗ như nhau. Vậy "phần trăm theo thể tích" của một chất khí nghĩa là phần trăm theo số mol.

::: figure fig:ucf-heavy-few {fig=t1-02-heavy-few width=1 interactive=ucf-mix-composition}
Mười nguyên tử helium và hai nguyên tử neon. Hai nguyên tử neon là một phần sáu số nguyên tử và là một nửa khối lượng, vì mỗi nguyên tử neon nặng gấp năm lần. Trong bản chuyển động, bạn thêm nguyên tử vào, và hai thanh thay đổi theo.
:::

Nhìn @fig:ucf-heavy-few, bạn thấy vì sao hai phần khác nhau. Vài hạt nặng có thể nặng bằng nhiều hạt nhẹ. Nếu mọi phân tử có cùng khối lượng thì hai phần bằng nhau. Trong không khí, hai phần không bao giờ cách nhau xa, vì nitơ và oxygen nặng gần như nhau.

## Từ mol sang khối lượng, rồi quay về {#sec:ucf-change-a-table}

Lần nào cũng đổi theo cùng một lối. Hãy lấy 100 mol, hoặc 100 g. Kẻ một bảng. Ở cột giữa, mỗi hàng được nhân với khối lượng mol của chính nó, hoặc chia cho khối lượng mol ấy. Rồi cộng lại và tính các phần.

::: example ex:ucf-air (Không khí, theo số mol và theo khối lượng)
*Câu hỏi.* Tính theo số mol, không khí khô có 78,08 phần trăm nitơ, 20,95 phần trăm oxygen, 0,93 phần trăm argon và 0,04 phần trăm carbon dioxide [@nasaearthfacts2026]. Các phần theo khối lượng là bao nhiêu? Một mol không khí nặng bao nhiêu?

*Lượt đi.* Lấy 100 mol không khí. Nhân mỗi hàng với khối lượng mol của nó:

| Khí | Trong 100 mol, mol | Khối lượng mol, g/mol | Khối lượng, g | Phần trăm khối lượng |
| --- | ---: | ---: | ---: | ---: |
| \ce{N2} | 78,08 | 28,014 | 2187,3 | 75,5 |
| \ce{O2} | 20,95 | 31,998 | 670,4 | 23,1 |
| \ce{Ar} | 0,93 | 39,95 | 37,2 | 1,3 |
| \ce{CO2} | 0,04 | 44,009 | 1,8 | 0,1 |
| *tổng* | 100,00 | | 2896,6 | 100,0 |

100 mol nặng 2896,6 g. Vậy một mol không khí khô nặng 28,97 g.

*Lượt về.* Có người chỉ cho bạn cột cuối cùng. Hãy lấy 100 g và chia mỗi hàng cho khối lượng mol của nó. Nitơ là
$$ \frac{\qty{75.5}{g}}{\qty{28.014}{g/mol}} = \qty{2.695}{mol} . $$
Làm tương tự, oxygen cho 0,722 mol, argon 0,033 mol và carbon dioxide 0,002 mol. Tổng là 3,452 mol, và nitơ chiếm $2{,}695/3{,}452 = 78{,}1$ phần trăm của tổng. Bạn đã về đến chỗ cũ.

*Nhìn lại.* Khí nào được thêm phần khi bạn đi từ mol sang khối lượng? Những khí nặng hơn 28,97 g: oxygen, argon, carbon dioxide. Nitơ nhẹ hơn mức trung bình, và nó bị bớt phần.
:::

::: figure fig:ucf-air-by-moles-and-mass {fig=t1-02-air-by-moles-and-mass width=1}
Cùng một không khí khô, vẽ thành hai thanh. Thanh trên đếm phân tử, thanh dưới cân chúng lên. Phần của oxygen rộng ra, phần của nitơ hẹp lại, mà không khí thì chẳng bị làm sao cả.
:::

Bạn có thể dùng @fig:ucf-table-of-change làm mẫu cho mọi hỗn hợp. Đi từ trái sang phải là từ mol sang khối lượng. Đi từ phải sang trái là quay về. Điều duy nhất bạn không bao giờ được làm là đổi một hàng rồi để yên các hàng khác: *tổng* cũng thay đổi, và mỗi phần là phần của tổng mới.

::: figure fig:ucf-table-of-change {fig=t1-02-table-of-change width=1}
Mẫu để đổi thành phần, từng hàng một. Đi sang phải thì nhân mỗi hàng với khối lượng mol của chính nó, đi sang trái thì chia.
:::

::: example ex:ucf-sea (Muối trong biển)
*Câu hỏi.* Nước biển có khoảng 3,5 phần trăm muối theo khối lượng [@wikipediaseawater2026]. Cứ 1000 phân tử nước thì có bao nhiêu đơn vị \ce{NaCl}? Ta coi tất cả muối là \ce{NaCl}, dù trong biển còn có các muối khác.

*Khối lượng.* 1000 g nước biển có 35 g muối và 965 g nước.

*Số mol.* Một mol \ce{NaCl} nặng 58,44 g:
$$ \frac{\qty{35}{g}}{\qty{58.44}{g/mol}} = \qty{0.599}{mol} \qquad\text{và}\qquad \frac{\qty{965}{g}}{\qty{18.015}{g/mol}} = \qty{53.57}{mol} . $$

*Tỉ số.* Cứ 1000 mol nước thì có $1000 \times 0{,}599/53{,}57 = 11{,}2$ mol \ce{NaCl}.

*Nhìn lại.* Theo khối lượng là 3,5 phần trăm, theo số mol là khoảng 1,1 phần trăm. Một thứ nặng gấp ba phân tử nước thì chỉ cần một phần ba số hạt.
:::

## Một khối lượng mol cho cả hỗn hợp {#sec:ucf-mean-molar-mass}

Bạn vừa dùng một con số lạ: "một mol không khí nặng 28,97 g". Không có phân tử nào tên là không khí. Con số ấy là một giá trị trung bình, và mỗi khí được tính vào đó nhiều hay ít tuỳ theo nó có mặt nhiều hay ít:
$$ \bar M = y_1 M_1 + y_2 M_2 + \dots $$ {#eq:ucf-mean-molar-mass}

::: figure fig:ucf-mean-molar-mass {fig=t1-02-mean-molar-mass width=1}
Giá trị trung bình như một điểm thăng bằng. Mỗi khí ngồi trên đòn ở vị trí ứng với khối lượng mol của nó, và sức nặng của nó trên đòn là phần mol. Đòn đứng yên ở 28,97.
:::

Hãy nghĩ đến một cái đòn có đặt các quả nặng, như trong @fig:ucf-mean-molar-mass. Khối nặng của nitơ ngồi ở 28, khối nhỏ hơn của oxygen ngồi ở 32. Đòn đứng yên khi bạn đỡ nó ở 28,97, gần phía nitơ. Khi đã biết giá trị trung bình, bạn đổi cả một dòng khí giữa kilôgam và mol chỉ trong một bước, không phải đi qua từng hàng.

::: figure fig:ucf-check-which-is-larger {fig=t1-02-check-which-is-larger width=1}
Dành cho câu hỏi 1 dưới đây. Ba hỗn hợp khí. Con số cạnh mỗi loại nguyên tử hay phân tử là khối lượng của một mol, tính bằng g.
:::

::: check chk:ucf-moles-in-a-pipe
1. Trong mỗi ô của @fig:ucf-check-which-is-larger, hãy nhìn các hạt sẫm màu. Phần khối lượng của chúng lớn hơn, nhỏ hơn hay bằng phần mol? Đừng tính.
2. Một dòng có 36 kg nước mỗi giờ. Mỗi giờ là bao nhiêu mol?
3. Vì sao ở khí loãng, phần trăm theo thể tích và phần trăm theo số mol không khác nhau?
4. Một mol helium nặng 4,0 g và một mol không khí nặng 29,0 g. Một quả bóng bay có 90 phần trăm helium theo số mol, còn lại là không khí. Một mol hỗn hợp ấy nặng bao nhiêu?
:::
