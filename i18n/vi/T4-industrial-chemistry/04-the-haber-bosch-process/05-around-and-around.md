---
title: Đi vòng rồi lại vòng
source: content/T4-industrial-chemistry/04-the-haber-bosch-process/05-around-and-around.md
source_hash: 7feb5c66
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 450 °C và 200 bar, chưa đến một phần tư khí có thể là ammonia, mà một cái tháp thật còn dừng lại trước đó. Sau một lượt, khoảng 15 phần trăm nitơ và hydrogen đã phản ứng. 85 phần trăm kia đi ra y như lúc đi vào. Bạn sẽ làm gì với chúng?

## Khí trở về {#sec:hab-around}

::: definition def:hab-synthesis-loop (Vòng tổng hợp) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Vòng tổng hợp** là một vòng ống dưới áp suất. Trong đó khí đi qua tháp tổng hợp, trao lại sản phẩm của mình, rồi trở về tháp cùng với khí mới.
:::

::: figure fig:hab-loop {fig=t4-04-synthesis-loop width=1}
Cái vòng. Khí mới vào từ bên trái, ammonia lỏng ra ở phía dưới, và một dòng xả nhỏ ra ở phía trên.
:::

Hãy đi theo khí trong @fig:hab-loop. Một máy nén đưa khí mới lên áp suất của vòng. Trong tháp, một phần khí phản ứng. Rồi khí được làm lạnh, và lúc này ammonia giúp ta một việc mà cha mẹ của nó không giúp.

::: figure fig:hab-cold {fig=t4-04-cold-takes-it-out width=1}
Nóng, lạnh, tách ra. Chỉ có ammonia thành chất lỏng.
:::

Các phân tử ammonia dính vào nhau, nhờ những liên kết hydrogen giữa chúng. Khi lạnh, và dưới áp suất, chúng thành chất lỏng. Nitơ và hydrogen vẫn là khí, dù ở một trăm độ dưới không (@fig:hab-cold). Vậy chỉ một cái bình là tách được chúng, không cần gì ngoài cái lạnh. Chất lỏng chảy ra ở phía dưới, ở khoảng 20 °C dưới không [@wikipediahaberprocess2026]. Phần còn lại đi vòng tiếp nhờ một cái quạt, và cái quạt chẳng phải làm nhiều, vì áp suất đã có sẵn.

Đây là nửa thứ hai trong ý tưởng của Haber, và năm 1909 ông đã có nó trên bàn. Không ai phải bằng lòng với một lượt.

## Cái vòng được lợi gì {#sec:hab-loop-gains}

Nếu ngoài ammonia không có gì rời khỏi vòng thì cuối cùng toàn bộ khí sẽ thành ammonia. Điều đó tốt quá nên không thật, và lát nữa bạn sẽ thấy vì sao. Phải để một phần nhỏ của khí đi, đó là *dòng xả*.

::: example ex:hab-loop (15 phần trăm và 90 phần trăm)
*Câu hỏi.* Mỗi lượt, 15 phần trăm nitơ và hydrogen phản ứng. Trong phần khí chưa phản ứng, 2 phần trăm bị xả đi. Bao nhiêu phần trăm khí mới trở thành ammonia, và bao nhiêu khí đi vòng quanh?

*Một mol đi qua tháp.* 0,15 mol phản ứng. Còn lại 0,85 mol, và 98 phần trăm trong đó trở về: 0,833 mol. Vậy cứ một mol đi vào thì 0,167 mol không trở về, và khí mới phải thế chỗ.

*Dòng khí.* Cứ 1 mol khí mới thì tháp nhận $1/0{,}167 = 5{,}99$ mol.

*Phần phản ứng.* Trong 5,99 mol này, 15 phần trăm phản ứng: 0,898 mol. Vậy 90 phần trăm khí mới trở thành ammonia.

*Viết bằng chữ.* Với $X$ cho một lượt và $f_\mathrm P$ cho phần khí chưa phản ứng bị xả đi,
$$ X_\mathrm{tot} = \frac{X}{1 - (1-X)(1-f_\mathrm P)} . $$ {#eq:hab-loop}
Bạn đã biết quy luật này từ @thm:rec-rounds. Với dòng xả 1 phần trăm, nó cho 95 phần trăm và gấp 6,3 lần khí mới. Với 5 phần trăm, nó cho 78 phần trăm và 5,2 lần.

*Nhìn lại.* Hai giới hạn. Không có dòng xả thì $X_\mathrm{tot} = 1$. Với $f_\mathrm P = 1$, khi không gì trở về, $X_\mathrm{tot} = X = 0{,}15$. Cả hai đều phải như thế.
:::

::: figure fig:hab-purge {fig=t4-04-purge-and-gain width=1 interactive=hab-purge-and-gain}
Phần thành ammonia, và lượng khí đi vòng quanh, theo dòng xả. Trong bản chuyển động, bạn đặt dòng xả và phần của một lượt.
:::

Vậy *một lượt nghèo chưa phải là một nhà máy nghèo* (@fig:hab-purge). Giá phải trả là kích cỡ: tháp, các thiết bị làm mát và các ống phải nhận gấp sáu lần khí mới. Vì thế không ai vui với 5 phần trăm mỗi lượt, tuy cái vòng sẽ bỏ qua cho điều đó. Khi ấy dòng khí sẽ gấp 14 lần khí mới.

Một điều cần cẩn thận khi bạn đọc các con số ở nơi khác. "15 phần trăm" có thể có hai nghĩa. Nếu 15 phần trăm khí *phản ứng* thì khí đi ra chỉ có 8 phần trăm ammonia, vì hai phân tử thành một: $0{,}15/(2 - 0{,}15) = 0{,}081$. Còn nếu khí đi ra có 18 phần trăm ammonia thì chừng 27 đến 31 phần trăm đã phản ứng, tuỳ xem lúc đầu trong khí có bao nhiêu ammonia. Sách cho 15 phần trăm với các nhà máy cũ và 25 đến 35 với các nhà máy mới hơn [@wikipediahaberprocess2026; @cheema2018]. Hãy luôn hỏi: phần của khí đi vào, hay của khí đi ra?

## Vị khách không bao giờ phản ứng {#sec:hab-argon}

Rốt cuộc xả để làm gì? Vì một vị khách. Nitơ lấy từ không khí, mà trong không khí có gần 1 phần trăm argon (agon). Hydrogen lấy từ methane, và còn sót lại một ít methane. Cả hai đi xuyên qua tháp như thể cái tháp không có ở đó. Và cả hai sẽ ở lại trong vòng mãi mãi.

::: figure fig:hab-argon-builds-up {fig=t4-04-argon-builds-up width=1}
Argon trong vòng, hết vòng này đến vòng khác. Khí mới có 1 phần trăm argon.
:::

Mỗi vòng mang thêm vào một ít, và không gì lấy nó ra (@fig:hab-argon-builds-up, đường trên cùng). Argon không làm hại sắt. Nhưng nó chiếm chỗ và chiếm áp suất, còn nitơ và hydrogen phải chia nhau phần còn lại. Cuối cùng cái tháp sẽ đầy argon.

Dòng xả chấm dứt chuyện này. Vòng chỉ đầy dần cho đến khi lượng argon đi ra bằng lượng đi vào. Khi ấy sổ sách rất đơn giản:
$$ \text{argon trong khí mới} = \text{argon trong dòng xả} . $$

::: example ex:hab-argon (Phải bỏ đi bao nhiêu?)
*Câu hỏi.* Khí mới có 1 phần trăm argon. Trong vòng, ta cho phép 10 phần trăm. Dòng xả lớn bao nhiêu?

*Sổ sách.* Lấy 100 mol khí mới, trong đó có 1 mol argon. Dòng xả có 10 phần trăm argon, và nó phải mang 1 mol này đi. Vậy nó là 10 mol, một phần mười của khí mới tính theo mol.

*Tốn bao nhiêu.* Trong 10 mol này có 9 mol nitơ và hydrogen. Khí mới có 99. Vậy 9,1 phần trăm khí tốt ra đi cùng argon.

*Nhìn lại.* Vì một vị khách 1 phần trăm mà nhà máy bỏ mất 9 phần trăm. Nếu bạn cho phép 20 phần trăm argon thì dòng xả giảm còn 5 mol và phần mất còn 4 phần trăm, nhưng khi ấy một phần năm áp suất trong tháp chẳng làm gì cả. Đây lại là @eq:rec-inert: dòng xả bằng lượng đi vào chia cho phần của nó lúc đi ra.
:::

(Ở đây chúng ta tính dòng xả theo phần của khí *mới*, còn ở ví dụ trước theo phần của khí *chưa phản ứng* trong vòng. Con số thứ hai trông nhỏ hơn, vì trong vòng có nhiều khí hơn hẳn. Hãy đọc hai lần xem bài viết nói theo cách nào.)

Dòng xả không phải là rác. Trong đó có hydrogen, nên ít nhất người ta cũng đốt nó dưới một nồi hơi. Các nhà máy tốt hơn thì lấy lại hydrogen trước, và có nơi tách riêng argon ra rồi bán [@wikipediahaberprocess2026].

::: check chk:hab-around
1. Trong một lượt, 25 phần trăm phản ứng, và 2 phần trăm khí chưa phản ứng bị xả đi. Bao nhiêu phần trăm khí mới trở thành ammonia?
2. Vì sao nhà máy lấy được ammonia ra bằng cách làm lạnh, mà hydrogen thì không?
3. Khí mới có 0,5 phần trăm argon, và vòng cho phép 10 phần trăm. Cứ 100 mol khí mới thì xả đi bao nhiêu mol?
4. Một người hàng xóm nói: "85 phần trăm khí bị vứt đi, thật là một vụ bê bối." Bạn trả lời gì, trong hai câu?
:::
