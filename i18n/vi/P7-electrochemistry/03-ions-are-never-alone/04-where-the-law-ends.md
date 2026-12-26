---
title: Định luật dừng ở đâu
source: content/P7-electrochemistry/03-ions-are-never-alone/04-where-the-law-ends.md
source_hash: dcc75606
translator: agent:vi-2026-12
reviewed_by: ""
---

Định luật giới hạn không hề biết nó đang nói về loại ion nào. $\ce{H+}$, $\ce{Na+}$, $\ce{K+}$: một điện tích là một điện tích. Ở 0,001 mol/kg các bảng đều đồng ý. Ở 0,1 thì chúng ghi 0,797 cho hydrochloric acid, 0,779 cho muối ăn và 0,735 cho potassium nitrate [@hamer1972]. Ta đã bỏ quên điều gì?

## Ion có cỡ của nó {#sec:com-size}

Ta đã coi ion là một điểm. Nhưng tâm của một ion chloride không thể lại gần ion sodium bao nhiêu tuỳ thích. Có một khoảng cách ngắn nhất $a$, và làn sương bắt đầu từ đó. Khi ấy nó ở xa hơn một chút, và nó trả ít hơn một chút.

Xa hơn bao nhiêu? Đám mây vốn có tác dụng như một điện tích trên mặt cầu ở $\lambda_\mathrm{D}$. Nếu làn sương chỉ bắt đầu ở $a$ thì mặt cầu lùi ra thêm $a$:
$$ \ln\gamma_\mathrm{B} = -z_\mathrm{B}^2\,\frac{r_\mathrm{c}}{2(\lambda_\mathrm{D} + a)}. $$ {#eq:com-two-lengths-size}
Trông như đoán mò, thế mà trong lí thuyết này nó đúng hoàn toàn. @exr:com-no-size-in-it làm phép tính ấy.

::: law law:com-with-size (Đám mây của một ion có cỡ) {lean="none: định luật của một mô hình có một con số phải khớp"}
Với một muối trong nước, khi khoảng cách ngắn nhất giữa tâm các ion của nó là $a$,
$$ \lg\gamma_\pm = -\frac{A\,|z_+z_-|\sqrt{I_m}}{1 + B a\sqrt{I_m}}, \qquad B = \qty{3.28}{nm^{-1}} \text{ ở 25 °C}. $$ {#eq:com-with-size}
Tích $Ba\sqrt{I_m}$ là tỉ số $a/\lambda_\mathrm{D}$.
:::

Phần sửa lại là một tỉ số của hai độ dài. Nếu $a$ bằng một phần mười của $\lambda_\mathrm{D}$ thì nó lấy bớt khoảng một phần mười của số mũ. Vậy không cần thí nghiệm nào bạn cũng nói được định luật giới hạn phải hỏng ở đâu: *ở nơi đám mây không lớn hơn hẳn các ion.* Với $a = \qty{0.5}{nm}$, điều đó bắt đầu ở vài phần nghìn mol.

::: figure fig:com-add-a-size {fig=p7-03-add-a-size width=1}
Định luật với ba cỡ, theo căn của lực ion. Ở mép trái mọi đường cong đều có độ dốc của định luật giới hạn. Các chấm là hydrochloric acid, các ô vuông là potassium nitrate [@hamer1972].
:::

::: example ex:com-four-formulas (Bốn con số cho một acid)
$\gamma_\pm$ của hydrochloric acid ở 0,10 mol/kg là bao nhiêu?

*Định luật giới hạn.* $\ln\gamma = -0{,}715/(2\times0{,}963) = -0{,}371$, nên $\gamma = 0{,}690$.

*Với cỡ 0,50 nm.* $\ln\gamma = -0{,}715/(2\times1{,}463) = -0{,}244$, nên $\gamma = 0{,}783$.

*Quy tắc Davies* (@eq:act-davies). $\lg\gamma = -0{,}509\,(0{,}316/1{,}316 - 0{,}030) = -0{,}107$, nên $\gamma = 0{,}782$.

*Bảng.* 0,797 [@hamer1972]. Cái pin ở đầu chương cho $\mathrm{e}^{-11{,}67/51{,}39} = 0{,}797$, cũng số ấy.

Định luật không có cỡ sai 13 phần trăm. Hai công thức kia sai 2 phần trăm.
:::

Quy tắc Davies không xa lạ gì với ta. Phần đầu của nó có $1 + \sqrt{I}$ ở chỗ ta có $1 + Ba\sqrt{I_m}$. Vậy đó là định luật của ta với $a = 1/B = \qty{0.30}{nm}$, cho muối nào cũng thế. Phần thứ hai là một đường thẳng đi lên, tìm ra bằng cách thử.

## Một cỡ không phải là cỡ {#sec:com-size-moves}

Bây giờ hãy lật định luật lại. Một $\gamma$ đo được thì cho $a$. Nếu $a$ là cỡ của một vật nào đó, mọi hàng của một bảng phải cho cùng một $a$.

| $m$, mol/kg | $\ce{HCl}$, nm | $\ce{NaCl}$, nm | $\ce{KNO3}$, nm |
| --- | --- | --- | --- |
| 0,01 | 0,54 | 0,46 | 0,21 |
| 0,05 | 0,58 | 0,46 | 0,21 |
| 0,1 | 0,61 | 0,47 | 0,20 |
| 0,2 | 0,67 | 0,48 | 0,19 |
| 0,5 | 0,87 | 0,50 | 0,16 |

::: figure fig:com-size-that-moves {fig=p7-03-size-that-moves width=1}
Cỡ $a$ tính từ mỗi hàng của ba bảng. Với muối ăn nó gần như không đổi. Với hydrochloric acid nó lớn dần, còn với potassium nitrate nó quá nhỏ. Đường xám là khoảng cách giữa tâm potassium và tâm fluoride trong tinh thể, 0,27 nm. Tính từ [@hamer1972].
:::

Muối ăn là một học trò gương mẫu. Số 0,47 nm của nó lớn hơn 0,28 nm giữa $\ce{Na+}$ và $\ce{Cl-}$ trong tinh thể. Điều đó hợp lí, vì giữa hai ion có thể có một lớp nước. Hydrochloric acid thì không ngoan. $a$ của nó lớn dần khi acid đặc hơn, mà chẳng ion nào to ra chỉ vì bạn cho thêm nó vào.

Potassium nitrate là ví dụ rõ nhất trong ba. Nó đòi 0,20 nm. Nhưng potassium và fluoride, một ion nhỏ hơn nitrate, khi chạm nhau có tâm cách nhau 0,27 nm [@wikipediaionicradius2026]. Hai ion không thể gần hơn mức chạm nhau. Vậy 0,20 nm không phải một khoảng cách. Đó là chỗ công thức giấu một điều mà nó không biết. Các ion của muối này ở sát nhau thường hơn mức mà làn sương trơn tru cho phép, và một $a$ quá nhỏ là cái núm duy nhất để chỉnh điều đó.

*Một con số mà bạn khớp thì lúc nào cũng ra. Việc nó ra không phải là dấu hiệu rằng nó đúng như tên gọi.* Hãy giữ câu này cho cả phần còn lại của cuốn sách. Bạn sẽ còn khớp nhiều con số.

## Lấy công thức nào? {#sec:com-which-one}

::: figure fig:com-four-formulas {fig=p7-03-four-formulas width=1}
Ba công thức lệch bao xa so với bảng của hydrochloric acid, tính bằng phần trăm. Dải xám là 1 phần trăm. Đường cong thứ tư có $a$ khớp riêng cho acid này, 0,60 nm. Tính từ [@hamer1972].
:::

Trong @fig:com-four-formulas mỗi công thức rời dải xám ở một chỗ khác nhau, và không công thức nào ở lại mãi. Với ba muối, dải kết thúc ở đây:

| Công thức | $\ce{HCl}$ | $\ce{NaCl}$ | $\ce{KNO3}$ |
| ------------------------ | ------------ | ------------ | ------------ |
| định luật giới hạn | 0,005 | 0,006 | 0,013 |
| cỡ 0,50 nm cho tất cả | 0,06 | 0,7 | 0,011 |
| Davies | 0,035 | 0,14 | 0,015 |
| cỡ riêng, khớp đến 0,1 mol/kg | 0,15 (0,60 nm) | 0,39 (0,47 nm) | 0,22 (0,20 nm) |

Các số là nồng độ molan mà tại đó chỗ sai vượt 1 phần trăm. @lab:com-three-salts để bạn tự tìm ra chúng. Mỗi hàng của bảng có một bài học. Định luật giới hạn kết thúc sớm với tất cả. Một quy tắc làm cho mọi muối thì tốt với muối này và tồi với muối kia, và bạn không biết trước là muối nào. Một cỡ riêng giúp được mọi muối, và nó đòi bạn một phép đo.

::: figure fig:com-which-formula-when {fig=p7-03-which-formula-when width=1}
Một bảng chỉ đường nhỏ. Câu hỏi không phải là "nồng độ của tôi bằng bao nhiêu", mà là "đám mây của tôi dày bao nhiêu so với một ion".
:::

Quá nửa mol thì chính bức tranh cũng vỡ. Ở 1 mol/kg độ dài Debye là 0,30 nm, bằng một phân tử nước. Một làn sương mỏng hơn một ion thì không còn là làn sương. Và $\gamma$ của nhiều muối lại đi *lên*, vì nước trở nên khan hiếm. A1 kể chuyện đó ở @sec:act-scarce, còn Tập P11 có các loại nước muối rất đặc. Lực kéo và nhiệt trong chương này không thể làm đường cong quay đầu.

::: check chk:where-it-ends
1. Ở lực ion nào thì $\lambda_\mathrm{D}$ bằng 0,50 nm? Ở đó định luật có cỡ làm gì với số mũ?
2. Có người báo cáo $a = \qty{0.05}{nm}$ cho một muối. Phép đo có sai không? Bạn sẽ đi tìm điều gì?
3. Bạn cần $\gamma$ của một điện tích đơn ở 0,0005 mol/kg, ở 0,05 mol/kg và ở 2 mol/kg. Mỗi trường hợp bạn dùng công cụ nào?
4. Với muối ăn ở 0,10 mol/kg, quy tắc Davies đúng đến 0,3 phần trăm, còn với potassium nitrate nó sai 6 phần trăm. Điều này nói gì về một ước lượng cho một muối chưa có bảng?
:::
