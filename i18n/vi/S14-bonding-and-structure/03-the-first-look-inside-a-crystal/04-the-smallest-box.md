---
title: Cái hộp nhỏ nhất
source: content/S14-bonding-and-structure/03-the-first-look-inside-a-crystal/04-the-smallest-box.md
source_hash: af19d2d8
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn có một khoảng cách, 282 pm. Nhưng một khoảng cách chưa phải là một cấu trúc. Ion nào đứng ở đâu? Hai cha con Bragg tìm ra điều đó nhờ một cái hộp, một cái cân và một tinh thể thứ hai.

## Một cái hộp lặp lại {#sec:brg-a-box-that-repeats}

Hãy nghĩ đến một tờ giấy dán tường in hoa. Bạn không cần tả từng bông hoa trên tường. Bạn tả một mảnh, rồi nói: cứ thế lặp lại. Tinh thể là một thứ giấy dán tường theo ba hướng. Mảnh ấy là một cái hộp nhỏ, và tên của nó là *[ô mạng cơ sở]{.idx}*.

::: definition def:brg-unit-cell (Ô mạng cơ sở) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Ô mạng cơ sở* là một cái hộp nhỏ mà từ đó bạn dựng được cả tinh thể, bằng cách đặt các bản sao của nó cạnh nhau theo mọi hướng.
:::

@fig:brg-count-the-box cho thấy cái hộp của muối. Những quả bóng to là $\ce{Cl-}$ và những quả bóng nhỏ là $\ce{Na+}$. Ở mỗi đỉnh hộp và ở giữa mỗi mặt có một ion chloride. Ở giữa mỗi cạnh có một ion sodium, và một ion nữa đứng ở tâm.

::: figure fig:brg-count-the-box {fig=s14-03-count-the-box width=1 interactive=count-the-box}
Ô mạng cơ sở của muối mỏ, vẽ bốn lần: lần lượt tô rõ các đỉnh, các mặt, các cạnh và tâm. Hình này sai về các khoảng trống: trong muối, các ion chạm nhau. Chúng được vẽ nhỏ để bạn nhìn xuyên qua được.
:::

Trong hộp có bao nhiêu ion? Nếu đếm các quả bóng, bạn được 14 ion chloride và 13 ion sodium. Không thể như thế, vì trong muối hai loại ion nhiều bằng nhau. Sai ở đâu?

## Đếm theo phần {#sec:brg-count-the-shares}

Hộp này hết thì hộp kế tiếp bắt đầu. Vậy quả bóng ở đỉnh hộp không phải của riêng hộp bạn. Hãy nhìn @fig:brg-one-of-eight.

::: figure fig:brg-one-of-eight {fig=s14-03-one-of-eight width=1}
Quả bóng ở đỉnh thuộc về tám hộp, quả bóng ở cạnh thuộc về bốn hộp, và quả bóng ở mặt thuộc về hai hộp.
:::

Hãy nghĩ đến góc vườn, nơi bốn khu vườn gặp nhau. Cái cọc ở đó thuộc về mỗi vườn một phần tư. Trong tinh thể, ở mỗi đỉnh có bốn hộp gặp nhau ở dưới và bốn hộp nữa ở trên.

::: example ex:brg-count-the-cell (Đếm cái hộp của muối)
Mỗi loại ion có bao nhiêu ion thuộc về một ô mạng cơ sở của muối?

| Chỗ đứng | Bao nhiêu | Phần của mỗi ion | Cộng lại |
| ------------ | ------------ | ------------ | ------------ |
| $\ce{Cl-}$ ở đỉnh | 8 | 1/8 | 1 |
| $\ce{Cl-}$ ở mặt | 6 | 1/2 | 3 |
| $\ce{Na+}$ ở cạnh | 12 | 1/4 | 3 |
| $\ce{Na+}$ ở tâm | 1 | 1 | 1 |

Vậy có 4 ion chloride và 4 ion sodium. Trong hộp có bốn cặp, cứ một ion dương thì có một ion âm, và công thức $\ce{NaCl}$ hiện ra.
:::

Bạn có thể cầm cái hộp này trên tay. Hãy chép hình khai triển trong @fig:brg-box-of-corners lên giấy cứng, dùng kéo cắt ra rồi gấp lại. Ở mỗi đỉnh của hộp giấy, bạn thấy một phần tám quả bóng. Ghép tám cái hộp như thế lại với nhau, và ở giữa có trọn một quả bóng.

::: figure fig:brg-box-of-corners {fig=s14-03-box-of-corners width=1}
Hình khai triển của cái hộp muối. Cả sáu mặt đều giống nhau. Gấp theo các đường mảnh, rồi dán các mép.
:::

::: misconception mis:brg-box-is-a-thing (Cái hộp là một vật có thật trong tinh thể)
Trong muối không có bức tường nào, và không ai lấy ra được cái hộp nào. Các đường kẻ là do ta vẽ, như những đường kẻ trên bản đồ. Bạn cũng có thể đặt đỉnh hộp vào một ion sodium. Khi đó cái hộp trông khác đi, và phép đếm ở @sec:brg-count-the-shares vẫn cho 4 và 4. Chúng tôi không tìm thấy nghiên cứu nào về chỗ nhầm này.
:::

::: check chk:brg-corner-atoms
Một kim loại có cái hộp với một nguyên tử ở mỗi đỉnh và không còn gì khác. Bao nhiêu nguyên tử thuộc về một hộp?
:::

## Cái cân nói lời cuối cùng {#sec:brg-the-balance-has-the-last-word}

Cái hộp ấy có đúng không? Một hình vẽ khớp với các góc là tốt. Một phép thử thứ hai không dính gì đến tia X thì tốt hơn. Bragg lấy một cái cân.

Cạnh hộp dài bằng hai lớp, vậy là 564 pm. Trong hộp có bốn cặp. Khối lượng của một cặp thì đã biết từ bảng các nguyên tố. Vậy bạn tính được một xentimét khối phải nặng bao nhiêu.

::: example ex:brg-density (Từ cái hộp đến cái cân)
Cạnh ô mạng cơ sở của $\ce{NaCl}$ là 564 pm, tức là $5{,}64 \times 10^{-8}$ cm. Trong đó có bốn cặp, mỗi cặp $22{,}99 + 35{,}45 = 58{,}44$ u. Một u là $1{,}6605 \times 10^{-24}$ g. Khối lượng riêng của muối là bao nhiêu?

Khối lượng trong hộp là $4 \times 58{,}44 \times 1{,}6605 \times 10^{-24} = 3{,}882 \times 10^{-22}$ g.

Thể tích của hộp là $(5{,}64 \times 10^{-8})^3 = 1{,}794 \times 10^{-22}$ cm³.

Khối lượng riêng là
$$ \frac{\qty{3.882e-22}{}}{\qty{1.794e-22}{}} = \qty{2.16}{}\ \mathrm{g/cm^3}. $$
Cân và ống đong cho 2,17 g/cm³ [@pubchemsalt2026].
:::

Nếu trong hộp có hai cặp thì khối lượng riêng là 1,08 g/cm³, và nếu có tám cặp thì là 4,33 g/cm³. Không số nguyên nào khác khớp được. @fig:brg-density-closes-the-case cho thấy đường đi từ cái hộp đến hạt muối.

::: figure fig:brg-density-closes-the-case {fig=s14-03-density-closes-the-case width=1}
Từ một hộp đến một khối lập phương 1 mm. Hình này sai về tỉ lệ: khối 1 mm có gần hai triệu hộp dọc theo mỗi cạnh.
:::

Có một điều phải nói thẳng. Năm 1912 không ai biết bước sóng của tia X. Vì vậy Bragg phải đi đường này *ngược lại*. Ông lấy khối lượng riêng từ cái cân và số cặp từ hình vẽ của mình, rồi tính ra cạnh hộp. Từ cạnh hộp và góc, ông tính ra bước sóng. Như thế thì muối không còn dùng làm phép thử được nữa, vì nó đã được dùng mất rồi. Phép thử là tinh thể kế tiếp: một bước sóng phải khớp với mọi tinh thể.

Và nó khớp. Góc của $\ce{NaCl}$ và $\ce{KCl}$ nói rằng các lớp của $\ce{KCl}$ cách nhau xa gấp 1,116 lần. Cái cân và các khối lượng nói 1,117. Bạn sẽ tính điều này trong @exr:brg-density-of-kcl.

## Vì sao một chất đơn giản hơn? {#sec:brg-why-is-one-simpler}

Bây giờ trở lại chữ cái bạn chọn lúc đầu. $\ce{NaCl}$ và $\ce{KCl}$ có cùng cấu trúc. Nhưng ảnh của $\ce{KCl}$ có ít đốm hơn và dễ đọc hơn. Câu trả lời là C. Chính câu đố này đã dẫn Bragg đến cấu trúc đúng [@bragg1922].

Hãy cắt một góc của khối lập phương, và nhìn các lớp ở dưới vết cắt. Theo hướng này chúng xen kẽ: một lớp chỉ có ion chloride, rồi một lớp chỉ có ion sodium, rồi lại chloride. @fig:brg-kcl-looks-simpler có đường cong của cả hai tinh thể.

::: figure fig:brg-kcl-looks-simpler {fig=s14-03-kcl-looks-simpler width=1}
Hai tinh thể, xoay cho góc cắt ra phía trước, với tia 110 pm. Các góc là số tính được. Độ cao đến từ một quy tắc đơn giản của chúng tôi, và chỉ cho biết mạnh, yếu hay không có gì.
:::

Ở góc đầu tiên, một lớp chloride và lớp chloride kế tiếp cùng nhịp. Lớp kim loại đứng chính giữa hai lớp ấy, nên nó trễ nửa sóng. Nó chống lại các lớp kia. Nó chống được bao nhiêu là tuỳ một ion hắt tia X trở lại mạnh đến đâu.

Chính các *electron* của ion làm việc này. @fig:brg-eighteen-and-eighteen đếm chúng. Ion $\ce{Cl-}$ có 18 electron và ion $\ce{Na+}$ có 10. Lớp kim loại lấy đi một phần của chùm tia, và còn lại một đỉnh yếu. Nhưng $\ce{K+}$ có 18 electron, nhiều bằng $\ce{Cl-}$. Bây giờ lớp kim loại lấy đi *tất cả*. Đỉnh ấy vắng mặt.

::: figure fig:brg-eighteen-and-eighteen {fig=s14-03-eighteen-and-eighteen width=1}
Ba ion với các electron xếp thành lớp vỏ. Đối với tia X, ion ở giữa và ion bên phải trông gần như nhau.
:::

Tinh thể thật có đồng ý không? Trong các danh sách năm 1953, đỉnh đầu tiên của $\ce{NaCl}$ là đỉnh của góc cắt. Nó yếu, chỉ bằng 13 khi đỉnh mạnh nhất được đặt là 100 [@swanson1953]. Danh sách của $\ce{KCl}$ hoàn toàn không có vạch này [@swanson1953a].

Đối với tia X, potassium chloride là một tinh thể gồm những quả bóng như nhau, nên ảnh của nó đơn giản hơn. Trong muối ăn các quả bóng khác nhau, và nhiều đốm hơn hiện ra. Vậy các đốm nói hai điều. *Góc* cho biết các lớp cách nhau bao xa. *Độ mạnh* cho biết ion nào đứng trong các lớp ấy.

Hồi ấy người con nghĩ đến khối lượng của các nguyên tử chứ chưa nghĩ đến electron. Kali và chlorine cũng gần nhau về khối lượng, 39 và 35, nên lập luận của ông vẫn đúng [@bragg1922].

::: check chk:brg-which-other-salt
Bạn được chọn giữa $\ce{NaF}$ và $\ce{KF}$, cả hai đều có cấu trúc của muối mỏ. Ở chất nào các đỉnh của góc cắt gần như biến mất? Hãy đếm electron.
:::

## Không có phân tử trong muối {#sec:brg-no-molecules-in-salt}

Có lẽ bạn vẫn nghĩ muối gồm các phân tử, mỗi phân tử có một nguyên tử natri và một nguyên tử chlorine. Vậy hãy nhìn lại @fig:brg-count-the-box, nhìn ion ở tâm. Nó có sáu hàng xóm, tất cả đều cách 282 pm. Đâu là bạn cặp của nó? Không ion nào cả, hoặc cả sáu.

Bragg đã nói điều này trong bài giảng của ông: các nguyên tử trong muối không kết thành phân tử [@bragg1922]. Vì thế Chương 2 gọi $\ce{NaCl}$ là một công thức chứ không phải một phân tử. Công thức cho biết tỉ lệ, một đối một. Tinh thể cứ tiếp tục cho đến khi hết hạt muối.
