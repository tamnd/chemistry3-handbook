---
title: Từ điện tích đến công thức
source: content/S14-bonding-and-structure/02-give-and-take/02-the-formula-from-the-charges.md
source_hash: 8601e0fb
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn nhón một hạt muối lên, và chẳng thấy tê tê gì cả. Nó không nhảy vào tay bạn, cũng không làm tóc bạn dựng lên. Vậy mà hạt muối đầy điện tích. Làm sao cả hai điều ấy cùng đúng được?

Chỉ có một cách. Trong hạt muối có bao nhiêu điện dương thì có bấy nhiêu điện âm.

::: model mod:giv-zero-sum (Các điện tích cộng lại bằng không) {lean="none: một quy tắc tóm lại kinh nghiệm với các muối, không có gì để chứng minh"}
Muối được tạo nên từ các ion dương và các ion âm. Trong mỗi mẩu muối mà bạn nhìn thấy được, điện tích của tất cả các ion cộng lại bằng không.
:::

Quy tắc giản dị này là một công cụ mạnh. Biết hai ion là bạn có công thức của muối, không cần học thuộc danh sách nào.

## Mấu và khe

Hãy coi mỗi ion là một mảnh ghép. Ion dương có một cái mấu cho mỗi điện tích, còn ion âm có một cái khe cho mỗi điện tích. Các mảnh phải khớp với nhau, không thừa mấu nào và không thừa khe nào. $\ce{Al^3+}$ và $\ce{O^2-}$ khớp với nhau thế nào? Hãy thử trong đầu trước khi xem @fig:giv-tiles-that-fit.

::: figure fig:giv-tiles-that-fit {fig=s14-02-tiles-that-fit width=1}
Hai mảnh nhôm có sáu mấu, và ba mảnh oxide có sáu khe. Ít mảnh hơn thì không khớp. Hình này sai về hình dạng: ion thật có dạng tròn, và chúng khớp với nhau theo mọi hướng.
:::

Lấy mỗi loại một mảnh thì thừa một mấu. Hai mảnh nhôm và ba mảnh oxide thì khớp. Vậy cứ ba ion oxide thì có hai ion aluminium, và công thức là $\ce{Al2O3}$.

## Ba bước {#sec:giv-three-steps}

Không cần mảnh ghép bạn cũng làm được. @fig:giv-formula-in-three-steps chỉ cách làm với magnesium và fluorine.

::: figure fig:giv-formula-in-three-steps {fig=s14-02-formula-in-three-steps width=1}
Từ các ion đến công thức. Các chữ số nhỏ đếm số ion, và ở bước cuối các điện tích không còn được viết nữa.
:::

1. Viết hai ion cùng điện tích của chúng, kim loại viết trước.
2. Tìm những số ion nhỏ nhất có tổng điện tích bằng không.
3. Viết các số ấy nhỏ và thấp, ngay sau kí hiệu. Bỏ số 1, và bỏ các điện tích.

::: example ex:giv-aluminium-oxide (Aluminium oxide)
Các ion là $\ce{Al^3+}$ và $\ce{O^2-}$. Mỗi loại một ion thì được $+3 - 2 = +1$, chưa bằng không.

Số nào vừa ghép được từ các số ba, vừa ghép được từ các số hai? Số nhỏ nhất là 6. Muốn có 6 thì cần hai ion aluminium, $2 \times 3 = 6$, và ba ion oxide, $3 \times 2 = 6$.
$$ 2 \times (+3) + 3 \times (-2) = 0 $$
Công thức là $\ce{Al2O3}$. Đó là lớp vỏ mỏng và cứng giữ cho khung cửa sổ bằng nhôm không bị không khí ăn mòn.
:::

::: pitfall pit:giv-crossing (Đổi chéo hai con số)
Có người đổi chéo hai con số: 3 sang oxygen và 2 sang nhôm. Với $\ce{Al2O3}$ thì đúng. Với $\ce{Mg^2+}$ và $\ce{O^2-}$, cách này cho "$\ce{Mg2O2}$". Nhưng mỗi loại một ion là đủ, $+2 - 2 = 0$, và công thức là $\ce{MgO}$. Nếu đổi chéo, sau đó hãy xem hai số có ước chung không.
:::

## Những ion gồm nhiều nguyên tử

Không phải ion nào cũng là một nguyên tử. Trong thạch cao, đá phấn và phân bón có những nhóm nhỏ gồm vài nguyên tử luôn đi cùng nhau, và cả nhóm mang chung một điện tích. @fig:giv-ions-with-more-atoms có những nhóm bạn hay gặp nhất. Cái gì giữ các nguyên tử bên trong một nhóm như thế là chuyện của Chương 4.

::: figure fig:giv-ions-with-more-atoms {fig=s14-02-ions-with-more-atoms width=1}
Sáu ion gồm nhiều nguyên tử. Mỗi nhóm là một mảnh ghép, và điện tích là của cả nhóm.
:::

Khi công thức cần một nhóm như thế nhiều hơn một lần, hãy đặt nhóm ấy trong ngoặc. Chữ số nhỏ sau dấu ngoặc đếm cả nhóm.

::: example ex:giv-with-a-group (Calcium và phosphate)
Răng và xương của bạn có một chất họ hàng với muối này. Các ion là $\ce{Ca^2+}$ và $\ce{PO4^3-}$. Số nhỏ nhất ghép được cả từ các số hai lẫn từ các số ba là 6. Vậy cần ba ion calcium và hai nhóm phosphate:
$$ 3 \times (+2) + 2 \times (-3) = 0 $$
Công thức là $\ce{Ca3(PO4)2}$. Nó đếm bao nhiêu nguyên tử oxygen? Có $2 \times 4 = 8$. Không có ngoặc thì công thức sẽ thành "$\ce{Ca3PO42}$", với 42 nguyên tử oxygen.
:::

## Vẫn điều ấy, nói theo lớp 7 {#sec:giv-valence}

Có thể cuốn sách hoá học đầu tiên của bạn không nhắc đến ion ở chỗ này. Có thể nó nói rằng magnesium có hoá trị II và chlorine có hoá trị I. Với một muối, đó vẫn là con số ấy. *Hoá trị* của một nguyên tố trong muối là độ lớn điện tích của ion, bỏ dấu đi. @fig:giv-valence-card đặt hai cách nói cạnh nhau.

::: figure fig:giv-valence-card {fig=s14-02-valence-card width=0.9}
Magnesium chloride, một lần với điện tích và một lần với hoá trị. Cả hai quy tắc đều đòi hai tích bằng nhau.
:::

Nói bằng hoá trị thì quy tắc là: chữ số nhỏ nhân với hoá trị phải bằng nhau ở hai bên. Với $\ce{MgCl2}$, đó là $1 \times 2 = 2 \times 1$. Với những chất không có ion, như nước, từ này mang nghĩa khác. Chương 4 giải thích nghĩa ấy.

## Đi thêm một bước

Gọi điện tích của ion dương là $+p$ và của ion âm là $-q$. Nếu muối có $x$ ion dương và $y$ ion âm thì
$$ x\,p = y\,q. $$
Chọn $x = q$ và $y = p$ thì lúc nào cũng đúng, và vì thế người ta đổi chéo được hai con số. Muốn có cách chọn nhỏ nhất, bạn chia cả hai cho ước chung lớn nhất của chúng. Với $\ce{Al^3+}$ và $\ce{O^2-}$, ước ấy là 1. Với $\ce{Mg^2+}$ và $\ce{O^2-}$, nó là 2. Có thêm loại ion thứ ba thì quy tắc vẫn vậy. Trong $\ce{KAl(SO4)2}$, tổng là $1 + 3 - 2 \times 2 = 0$.

::: check chk:the-formula-from-the-charges
1. Hãy viết công thức của muối tạo từ $\ce{Ca^2+}$ và $\ce{Cl-}$, và của chất tạo từ $\ce{Na+}$ và $\ce{O^2-}$.
2. Một oxide của sắt có công thức $\ce{Fe2O3}$. Trong đó ion của sắt có điện tích bao nhiêu?
3. Công thức nào đúng cho ammonium sulfate, tạo từ $\ce{NH4+}$ và $\ce{SO4^2-}$: $\ce{NH4SO4}$, $\ce{(NH4)2SO4}$ hay $\ce{NH4(SO4)2}$?
:::
