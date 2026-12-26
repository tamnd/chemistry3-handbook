---
title: Ép một cái, có điện áp
source: content/F7-symmetry-and-group-theory-in-chemistry/03-what-symmetry-forbids-at-once/04-a-push-and-a-voltage.md
source_hash: d1c9dc48
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại với tiếng "tách". Ta rời phân tử đơn lẻ và lấy một tinh thể. Câu hỏi vẫn như trước: ở đó có thể có một mũi tên không?

## Một lực ép làm gì {#sec:fbd-push}

Đặt một tinh thể giữa hai tấm kim loại rồi ép. Nếu lực ép tách phần dương khỏi phần âm, thì một tấm trở nên dương và tấm kia trở nên âm. Giữa hai tấm có điện áp. Đó là **hiện tượng áp điện**. Tên tiếng Anh, *piezoelectricity*, bắt nguồn từ một chữ Hi Lạp nghĩa là ép. Hai anh em nhà Curie tìm ra nó năm 1880 [@wikipediaquartzclock2026].

Vậy lực ép sẽ phải tạo ra một mũi tên trong tinh thể. Lúc nghỉ thì có thể không có mũi tên nào. Ta cần cả các phép của tinh thể lẫn các phép của lực ép. Bây giờ hãy nhìn vào lực ép. Đó là *hai* lực, bằng nhau và ngược chiều nhau, mỗi lực từ một phía. Hãy làm phép nghịch đảo: lực từ trên thành lực từ dưới, lực từ dưới thành lực từ trên. Vẫn là lực ép ấy.

::: proposition prop:fbd-voltage (Có tâm thì không có điện áp) {lean="none: suy ra trong hai câu từ prop:fbd-neumann và từ hình ảnh hai lực"}
Ép một tinh thể mà danh sách có phép nghịch đảo thì không có điện áp.
:::

Lí do chỉ dài hai câu. Phép nghịch đảo giữ nguyên tinh thể và giữ nguyên lực ép, nên nó phải giữ nguyên mũi tên. Nhưng nó lật ngược mọi mũi tên, nên mũi tên bằng không.

Trong lập luận này, lực ép mạnh bao nhiêu? Ta không hề hỏi. Vì thế cái búa chẳng giúp được gì.

## Hai tinh thể phẳng {#sec:fbd-lattices}

Bạn có thể nhìn thấy lí do ấy trong một mô hình phẳng. Ta làm hai tấm điện tích, rồi ép mỗi tấm từ trên và từ dưới.

Tấm thứ nhất là một bàn cờ. Dấu cộng và dấu trừ nằm trên một lưới ô vuông. Mỗi dấu cộng có bốn dấu trừ bên cạnh: trên, dưới, trái, phải. Khi ta ép, hai dấu trừ ở trên và ở dưới lại gần hơn, và gần thêm một khoảng như nhau. Dấu trừ ở trên làm gì với mũi tên thì dấu trừ ở dưới lấy lại đúng bằng ấy. Ở mỗi điện tích có một tâm, và khi bị ép tâm ấy vẫn còn.

::: figure fig:fbd-squares {fig=f7-03-squares-of-charge-pushed width=1 interactive=squares-of-charge-pushed}
Một tấm ô vuông lúc nghỉ và lúc bị ép. Trong cả hai hình, bốn mũi tên nhỏ đi từ một dấu cộng đến các dấu trừ bên cạnh cộng lại bằng không.
:::

Tấm thứ hai là một lưới tổ ong. Mỗi dấu cộng chỉ có ba dấu trừ bên cạnh, cách nhau 120°. Lúc nghỉ, ba mũi tên nhỏ cộng lại bằng không. Bây giờ hãy ép từ trên và từ dưới. Lưới tổ ong bẹt xuống và rộng ra. Một trong ba mũi tên vẫn chỉ thẳng lên. Hai mũi tên kia nằm ngang hơn trước, và không còn cân được với nó nữa.

::: figure fig:fbd-triangles {fig=f7-03-triangles-of-charge-pushed width=1 interactive=triangles-of-charge-pushed}
Một lưới tổ ong gồm dấu cộng và dấu trừ, lúc nghỉ và lúc bị ép. Lúc nghỉ, ba mũi tên đi từ một dấu cộng cộng lại bằng không. Lúc bị ép thì còn lại một tổng, và ở dấu cộng nào tổng ấy cũng như nhau.
:::

Hãy tính. Lấy độ dài một mũi tên nhỏ làm 1. Hai mũi tên dưới làm thành góc 60° với đường thẳng đứng đi xuống. Tổng dọc theo đường của lực ép là
$$ p = 1 - 2\cos 60° = 0. $$
Khi bị ép, giả sử góc này tăng thêm 10°. Các liên kết giữ nguyên độ dài, và
$$ p = 1 - 2\cos 70° = 1 - \qty{0.684}{} = \qty{0.316}{}. $$
Vậy ở mỗi dấu cộng còn lại gần một phần ba mũi tên. Dấu cộng nào trong tấm cũng cho như thế, và tất cả cộng lại với nhau. Trong một tinh thể thật, góc thay đổi ít hơn 10° rất nhiều, nhưng có rất nhiều lớp điện tích.

Hãy quay lưới tổ ong 180° trong mặt phẳng của nó. Dấu cộng và dấu trừ đổi chỗ cho nhau. Với một tấm phẳng, phép quay nửa vòng cũng giống như phép nghịch đảo với một tinh thể. Lưới tổ ong không có phép ấy, còn bàn cờ thì có.

## Thạch anh và muối {#sec:fbd-quartz}

Trong muối mỏ, ion nào cũng là một tâm. Mỗi ion sodium có sáu ion chloride xung quanh, nằm thành ba cặp đối diện nhau. Mỗi ion chloride cũng vậy. Danh sách của muối có 48 phép, phép nghịch đảo là một trong số đó, và @prop:fbd-voltage nói không.

::: figure fig:fbd-salt {fig=f7-03-salt-with-a-centre width=1 interactive=salt-with-a-centre}
Một mảnh muối mỏ, và cũng mảnh ấy sau phép nghịch đảo qua ion ở giữa. Ba cặp ion bên cạnh có đánh dấu. Ion nào cũng rơi đúng vào một ion cùng loại.
:::

Thạch anh là $\ce{SiO2}$. Mỗi nguyên tử silicon nằm giữa bốn nguyên tử oxygen, và mỗi nguyên tử oxygen nối hai nguyên tử silicon. Khi ta đi dọc theo trục chính, các tứ diện leo lên theo một đường xoắn ốc. Cứ sau một phần ba vòng là đến bậc thang tiếp theo.

Đường xoắn ốc thì có tay, nên thạch anh không có gương và không có tâm. Lớp của nó là $\mathrm{D_3}$: một trục bậc ba và ba phép quay nửa vòng quanh trục ngang, tất cả sáu phép. Ở đây có một khác biệt nhỏ so với phân tử. Phép quay 120° của đường xoắn ốc chỉ đưa tinh thể lên trùng với chính nó khi kèm theo một phép dời dọc theo trục, đúng một bậc thang. Với tổng các điện tích trong một mảnh lớn, một phép dời như thế, ngắn hơn một nanômét, chẳng làm khác đi chút nào. Vậy trong mọi câu hỏi của mục này, ta quên các phép dời đi. Danh sách phép còn lại gọi là *lớp tinh thể*.

::: figure fig:fbd-quartz {fig=f7-03-quartz-without-a-centre width=1 interactive=quartz-without-a-centre}
Thạch anh, nhìn dọc theo trục chính và nhìn từ bên cạnh. Các con số cho biết độ cao của nguyên tử silicon, tính bằng bậc thang. Sau ba bậc thì mẫu hình bắt đầu lại. Hình bên phải cho thấy phép nghịch đảo biến hình bên trái thành gì: đường xoắn ốc leo theo chiều ngược lại.
:::

Bản thân thạch anh có hai dạng, một dạng xoắn trái và một dạng xoắn phải. Trong tự nhiên có cả hai.

::: example ex:fbd-quartz-numbers (Thạch anh cần bao nhiêu con số?)
*Đề bài cho.* Lớp $\mathrm{D_3}$. Trục chính của nó dựng đứng, và một trong các phép quay nửa vòng có trục là $x$.

*Cần tìm.* Lực ép dọc theo trục chính có thể tạo ra mũi tên nào, và lực ép dọc theo $x$ có thể tạo ra mũi tên nào?

*Dọc theo trục chính.* Phép quay một phần ba vòng giữ nguyên lực ép này, nên mũi tên phải nằm trên trục chính. Phép quay nửa vòng quanh một trục ngang lật ngược mũi tên. Nó lại giữ nguyên lực ép, vì chỉ đổi chỗ hai lực cho nhau. Vậy mũi tên bằng không.

*Dọc theo $x$.* Phép quay nửa vòng quanh $x$ giữ nguyên lực ép. Mũi tên phải nằm trên trục $x$. Các phép khác của lớp làm thay đổi lực ép, nên chúng không nói gì về trường hợp này. Vậy một mũi tên dọc theo $x$ là được phép, và độ lớn của nó là một con số mà phải có người đo.

*Kết quả.* Bạn phải cắt tinh thể cho đúng cách. Tấm bị ép dọc theo trục chính không cho gì. Tấm bị ép dọc theo $x$ cho điện áp.

*Kiểm tra lại.* Con số đo được cho lực ép dọc theo $x$ là 2,31 pC/N [@aktas2021]. Lực ép $\qty{1}{N}$ đưa $\qty{2.31}{pC}$ đến hai tấm kim loại. Một chương trình thử cả sáu phép với mọi kiểu ép thấy rằng thạch anh chỉ cần hai con số. Con số thứ hai thuộc về kiểu ép làm cho lớp này trượt trên lớp kia, và độ lớn của nó là 0,727 pC/N.
:::

## Ba mươi hai ô {#sec:fbd-classes}

Tinh thể lặp lại chính nó trong không gian, và vì thế chỉ còn các trục bậc 1, 2, 3, 4 và 6. @sec:wlp-turned-step cho thấy vì sao. Với điều kiện ấy, số ô không còn là vô tận mà là 32. Chúng tôi đếm chúng bằng một chương trình (`data/F7/crystal-classes`).

::: figure fig:fbd-thirty-two {fig=f7-03-thirty-two-boxes width=1}
32 lớp tinh thể với các tên của Chương 2. Có bốn dấu: có tâm, chỉ có phép quay, có mũi tên lúc nghỉ, cho điện áp khi bị ép.
:::

::: example ex:fbd-count-of-classes (Đếm bốn con số)
*Đề bài cho.* Cái bảng ở @fig:fbd-thirty-two.

*Cần tìm.* Có bao nhiêu lớp mà lực ép có thể tạo ra điện áp?

*Tâm.* 11 lớp có phép nghịch đảo. Chúng bị loại. Còn lại $32 - 11 = 21$.

*Loại thêm một lớp nữa.* Đó là lớp $\mathrm{O}$, có đủ 24 phép quay của hình lập phương và không có gì khác. Nó không có tâm. Thế mà các trục của nó nhiều đến mức cấm mọi mũi tên. Hãy ép dọc theo một cạnh hình lập phương: các phép quay một phần tư vòng quanh cạnh này đòi mũi tên nằm trên cạnh, còn một phép quay nửa vòng quanh trục ngang thì lật ngược nó. Những lực ép làm các lớp trượt lên nhau cũng không khá hơn, như chương trình cho thấy.

*Kết quả.* $21 - 1 = 20$ lớp cho phép có điện áp.

*Kiểm tra lại.* Hãy đếm theo cách thứ hai. Trong 32 lớp, 11 lớp chỉ có phép quay, 11 lớp có tâm, và 10 lớp có gương hoặc $S_4$ mà không có tâm. $11 + 11 + 10 = 32$. Con số 20 gồm mười lớp cuối và mười một lớp đầu trừ $\mathrm{O}$: $10 + 10 = 20$.
:::

::: figure fig:fbd-bars {fig=f7-03-voltage-needs-no-centre width=0.95}
Trong 32 lớp, bao nhiêu lớp có tính chất nào. Ba thanh nhỏ hơn là những phần của thanh "không có tâm".
:::

Mười trong 20 lớp ấy còn làm được nhiều hơn. Ô của chúng chính là các ô ở @der:fbd-dipole-groups, nên một tinh thể như thế có thể có mũi tên ngay lúc nghỉ, chẳng cần ép. Tourmaline là một trong số đó, với lớp $\mathrm{C_{3v}}$ [@handbookelbaite]. Bạn không nhận ra mũi tên, vì bụi và các điện tích trong không khí che nó đi. Nhưng hãy làm ấm tinh thể, và mũi tên thay đổi một chút. Trong chốc lát, điện tích hiện ra ở hai đầu. Hiện tượng này gọi là *hiện tượng hoả điện* (tiếng Anh: *pyroelectricity*). Chữ Hi Lạp ở đầu cái tên ấy nghĩa là lửa.

::: figure fig:fbd-will-it-click {fig=f7-03-check-will-it-click width=1}
Cho phần tự kiểm tra: bốn tinh thể và lớp của chúng. Mỗi khối được vẽ sao cho nó có đúng các phép của lớp mình [@handbookfluorite; @handbooksphalerite; @handbookzincite; @handbookepsomite].
:::

## Bật lửa và đồng hồ {#sec:fbd-watch}

Trong bật lửa bếp ga có gì? Trong bộ đánh lửa của một bếp nướng mà người ta đã nghiên cứu cho một bài báo, đó không phải là thạch anh, mà là một mẩu gốm nhỏ làm từ chì, zirconium, titanium và oxygen, gọi là PZT [@jaenicke2020]. Với một vật liệu như thế, khi làm ra nó người ta có thể xếp các mũi tên về cùng một hướng. Khi ấy nó đáp lại lực ép mạnh hơn nhiều. Một loại PZT cho 466 pC/N, gấp khoảng 200 lần thạch anh [@aktas2021]. Ngón tay cái của bạn nén một lò xo, và khi có tiếng "tách", một cái búa nhỏ đập vào mẩu gốm. Điện áp lên đến khoảng 5000 vôn, và một tia lửa nhảy qua không khí.

**Đừng tháo bật lửa.** Bên trong có khí ga bị nén hoặc một lò xo đang căng, và mẩu gốm có chì. Tấm ảnh cho bạn thấy tất cả những gì cần thấy.

Hiện tượng này cũng chạy theo chiều ngược lại. Hãy đặt điện áp lên hai tấm kim loại, và tinh thể dài ra hoặc ngắn lại một chút. Con số vẫn là con số ấy: 2,31 pC/N cũng là 2,31 pm/V. Một vôn làm thay đổi bề dày của một tấm thạch anh 2,31 pm. Đó là vào khoảng từ một đến hai phần trăm độ dài của một liên kết.

Bấy nhiêu là đủ cho một chiếc đồng hồ. Trong đồng hồ thạch anh có một cái âm thoa bằng thạch anh với hai nhánh, dài vài milimét. Điện áp làm cong hai nhánh, rồi chúng bật lại và rung. Mỗi lần rung lại tạo ra một điện áp, báo cho đồng hồ biết là một lần rung vừa xong. Người ta cắt cái âm thoa sao cho nó rung 32 768 lần mỗi giây. Đó là $2^{15}$. Một mạch điện nhỏ chia đôi con số ấy mười lăm lần, và còn lại một nhịp mỗi giây [@wikipediaquartzclock2026].

::: figure fig:fbd-watch {fig=f7-03-watch-with-a-fork width=1}
Đường đi từ cái âm thoa đến kim đồng hồ. Ở đây chỉ có hình vẽ: trong đồng hồ có một viên pin cúc áo, trẻ em nuốt phải thì rất nguy hiểm, nên hãy để đồng hồ đóng kín.
:::

::: check chk:will-it-click
1. Trong @fig:fbd-will-it-click, những tinh thể nào có thể cho điện áp khi bị ép?
2. Trong số ấy, tinh thể nào có thể có một mũi tên lúc nghỉ?
3. Một người bán hàng chào bạn cái bật lửa dùng tinh thể muối "cùng một lò xo cực khoẻ". Bạn trả lời thế nào?
4. Vì sao với thạch anh, bạn được phép quên các phép dời của đường xoắn ốc, còn với một phân tử ngắn đơn lẻ có hình xoắn ốc thì không?
:::
