---
title: Một quả cầu mang điện
source: content/Q2-computational-chemistry/08-water-around-it/01-a-charged-ball.md
source_hash: "e424fa1b"
translator: agent:vi-2026-12
reviewed_by: ""
---

Mô hình đầu tiên của chúng ta về một ion trong nước không có phân tử nước nào, và cũng chẳng giống ion là mấy. Nó là một quả cầu có điện tích trong một môi trường trơn. Trong mục này, bạn tính xem quả cầu được lợi bao nhiêu, trả lời câu dự đoán bằng một dòng, và thấy mô hình dựa vào một con số chưa ai đo ở chỗ nào.

## Công để nạp điện cho một quả cầu {#sec:sur-charge}

Nước giữ một ion chloride chặt đến đâu? Hai bộ giá trị đo cho 340 và 373 kJ/mol [@joung2008]. Nhiều bằng một liên kết cộng hoá trị tốt. Mà ở đây không có liên kết nào, chỉ có một đám phân tử nhỏ quay về phía ion.

Để tính được, hãy quên các phân tử nhỏ đi. Từ nước, bạn chỉ giữ lại một con số, hằng số điện môi tương đối $\varepsilon_\mathrm{r}$. Nó nói lực hút và lực đẩy giữa các điện tích trong chất lỏng yếu hơn trong khoảng không bao nhiêu lần. Max Born dùng hình ảnh này cho các ion vào năm 1920, và mẹo của ông là một ý nghĩ có ba bước. Lấy điện tích ra khỏi ion trong khoảng không. Đặt quả cầu không điện tích vào chất lỏng. Rồi nạp điện lại cho nó ở đó.

::: figure fig:sur-charge-a-ball {fig=q2-08-charge-a-ball width=1}
Một quả cầu nhận điện tích theo từng phần nhỏ. Phần đầu tiên không tốn gì. Mỗi phần sau bị những phần đã ở đó đẩy ra. Trong chất lỏng, lực đẩy yếu hơn, nên cùng một điện tích tốn ít công hơn.
:::

Điện tích thật không đến theo những phần nhỏ hơn một electron. Trong ý nghĩ thì được, như ở @fig:sur-charge-a-ball, và kết quả chỉ phụ thuộc vào điểm đầu và điểm cuối.

::: derivation der:sur-born (Quả cầu Born) {lean="none: một tích phân theo điện tích, và hiệu của hai công như thế"}
Một quả cầu có bán kính $r$ và đã mang điện tích $q'$. Nhìn từ bên ngoài, một điện tích trải đều trên quả cầu tác dụng như thể nó nằm ở tâm. Hãy đưa một phần nhỏ $\mathrm{d}q'$ từ rất xa đến thành quả cầu. Theo định luật Coulomb (@eq:bon-coulomb), đã yếu đi $\varepsilon_\mathrm{r}$ lần, việc này tốn
$$ \mathrm{d}w = \frac{q'\,\mathrm{d}q'}{4\pi\varepsilon_0\varepsilon_\mathrm{r}\, r}. $$
Cộng mọi phần từ 0 đến điện tích đầy đủ $q$. Tổng của $q'\,\mathrm{d}q'$ là $q^2/2$, nên
$$ w = \frac{q^2}{8\pi\varepsilon_0\varepsilon_\mathrm{r}\, r}. $$
Trong khoảng không, $\varepsilon_\mathrm{r} = 1$. Bạn lấy lại được công trong khoảng không và trả công trong chất lỏng. Với một mol quả cầu, hiệu số là
$$ \Delta G = -\frac{N_\mathrm{A}\, q^2}{8\pi\varepsilon_0\, r}\left(1 - \frac{1}{\varepsilon_\mathrm{r}}\right). $$ {#eq:sur-born}
Bước ở giữa, mang quả cầu không điện tích vào chất lỏng, được coi là không tốn gì.
:::

Hãy nhìn thừa số một nửa. Hai điện tích *đã đầy đủ* ở khoảng cách $r$ có $q^2/(4\pi\varepsilon_0 r)$, còn quả cầu có một nửa số đó. Lí do nằm trong hình. Những phần đầu tiên đến nơi thì chưa có ai đẩy chúng.

Hãy thử con số một nửa mà không dùng giải tích. Đưa điện tích đến thành mười phần bằng nhau, mỗi phần một phần mười. Phần đầu gặp 0 trên quả cầu, phần thứ hai gặp 0,1, phần cuối gặp 0,9. Tổng $0{,}1 \times (0 + 0{,}1 + \dots + 0{,}9)$ là 0,45. Với một trăm phần thì được 0,495. Bạn thấy nó đi về đâu rồi.

::: example ex:sur-chloride (Một ion chloride trong ba chất lỏng)
*Trong tinh thể, một ion chloride có sáu hàng xóm thì có bán kính 181 pm [@shannon1976; @shannonpymatgen2023]. Một quả cầu cỡ này mang một điện tích được lợi bao nhiêu trong nước, trong một chất lỏng có $\varepsilon_\mathrm{r} = 10$, và trong một chất lỏng có $\varepsilon_\mathrm{r} = 2$?*

*Trước dấu ngoặc.* Bạn thuộc lòng một con số: hai điện tích đơn cách nhau 100 pm có 1389,4 kJ/mol. Quả cầu có một nửa số đó, và 181 pm thay cho 100:
$$ \frac{\qty{1389.4}{}}{2} \times \frac{100}{181} = \qty{383.8}{kJ/mol}. $$
Đây là công để nạp điện cho quả cầu trong khoảng không, và không chất lỏng nào trả lại được nhiều hơn.

*Dấu ngoặc.* Với nước, nó là $1 - 1/78{,}4 = 0{,}987$, với 10 là 0,900, và với 2 là 0,500.

*Phần lợi.* Trong nước 378,9 kJ/mol, trong chất lỏng thứ hai 345,4, trong dung môi kém 191,9.

*So sánh.* Các giá trị đã công bố của chloride là 340 và 373 kJ/mol. Quả cầu trong môi trường trơn cho 379. Với một mô hình chỉ có hai con số thì đó là một ngày đẹp trời.
:::

Chương trình có đúng dòng ấy, với các hằng số thay cho con số 1389,4 của bạn:

```go file=examples/Q2/born/born.go region=ball
// Gain is the change of the Gibbs energy in kJ/mol of a ball with the charge q
// (in elementary charges) and the radius r (in pm). It goes from empty space
// into a liquid with the relative permittivity eps.
func Gain(q, r, eps float64) float64 {
    charging := pair * q * q / (2 * r) // the work to charge it in empty space
    return charging * (1/eps - 1)
}
```

## Ở số hai đã có một nửa {#sec:sur-half}

Giờ bạn trả lời được câu dự đoán. Phần lợi trong dung môi kém là 191,9, trong nước là 378,9. Đó là 51 phần trăm, vậy C đúng. Bạn đã viết A chăng? Đa số người ta nghĩ hằng số điện môi là một sức mạnh: 78 gấp bốn mươi lần 2, vậy nước phải làm được gấp bốn mươi lần. Nhưng trong công thức không đứng $\varepsilon_\mathrm{r}$. Trong đó là $1 - 1/\varepsilon_\mathrm{r}$.

::: law law:sur-half (Ở số hai đã có một nửa phần lợi) {lean="none: nó đọc dấu ngoặc trong công thức Born ở hai chỗ"}
Một quả cầu mang điện mất đi phần $1 - 1/\varepsilon_\mathrm{r}$ của công nạp điện khi nó đi từ khoảng không vào một môi trường trơn. Ở $\varepsilon_\mathrm{r} = 2$ đã có một nửa của phần lợi lớn nhất có thể. Ở 10 là chín phần mười, và ở 78 là 98,7 phần trăm.
:::

Hãy coi $1/\varepsilon_\mathrm{r}$ là phần rắc rối *còn lại*. Trong khoảng không, nó còn nguyên. Chất lỏng có 2 để lại một nửa. Chất lỏng có 10 để lại một phần mười, và nước để lại khoảng một phần tám mươi. Từ 10 lên 78, bạn chỉ giành thêm được chỗ mà chất lỏng trước còn để lại.

::: figure fig:sur-gain-against-epsilon {fig=q2-08-gain-against-epsilon width=1 interactive=gain-against-epsilon}
Phần lợi của một quả cầu mang một điện tích, bán kính 181 pm, theo hằng số điện môi tương đối của chất lỏng. Nó leo dốc đứng rồi nằm gần như phẳng. Hãy kéo hằng số điện môi từ 1 đến 80.
:::

::: misconception mis:sur-proportional (Hằng số điện môi gấp đôi thì phần lợi gấp đôi)
"Nước có 78, ethanol có 24, vậy nước giữ một ion chặt gấp ba lần." Bước từ khoảng không vào ethanol cho 95,9 phần trăm của phần lợi lớn nhất có thể, và bước từ ethanol sang nước thêm 2,8 phần trăm nữa. Chúng tôi không tìm thấy nghiên cứu nào hỏi bao nhiêu người học nghĩ như vậy. Chữ *sức mạnh* mời ta nghĩ thế. @sec:sur-half có dấu ngoặc quyết định chuyện này. Ở @fig:sur-error-epsilon, hai ý nghĩ được vẽ trên cùng một hệ trục.
:::

::: figure fig:sur-error-epsilon {fig=q2-08-error-epsilon-proportional width=1}
Hai ý nghĩ về một quả cầu. Đường thẳng cho chất lỏng có 40 một nửa phần lợi của nước. Đường cong cho nó gần như tất cả.
:::

Như vậy, với quả cầu Born, một chất lỏng có 20 và một chất lỏng có 78 gần như nhau. Trong cốc thì không. Muối ăn tan tốt trong nước và hầu như không tan trong cồn. Hãy nhớ điều này. Một mô hình gần như không thấy khác biệt ở chỗ cái cốc cho thấy có, thì đang thiếu một thứ gì đó. @sec:sur-hydrogen-bond-lost sẽ trở lại với nó.

## Phần lợi nằm ở đâu? {#sec:sur-where}

Công thức đặt phần lợi lên quả cầu. Nhưng quả cầu trong pha khí và trong chất lỏng là một. Cái thay đổi là không gian quanh nó, và bạn có thể hỏi chuyện này vươn ra xa đến đâu.

::: figure fig:sur-field-in-the-sea {fig=q2-08-field-in-the-sea width=1}
Trái: trường quanh ion trong khoảng không và trong một môi trường trơn có $\varepsilon_\mathrm{r} = 5$. Ít vạch hơn nghĩa là trường yếu hơn. Phải: phần của tổng lợi gom được cho đến một khoảng cách tính từ tâm.
:::

Điện tích nằm bên trong một quả cầu bán kính $R$ không biết phần không gian ở xa hơn chứa gì. Vậy hãy dùng công thức với $R$ thay cho $r$, và bạn có phần lợi đến từ chỗ xa hơn $R$. Nó bằng $r/R$ của toàn bộ.

::: example ex:sur-where (Lớp đầu tiên trả một nửa)
*Bao nhiêu phần lợi của một ion chloride đến từ khoảng giữa 181 pm và 362 pm?*

*Từ chỗ xa hơn.* Không gian ở xa hơn $R = 362$ pm cho $r/R = 181/362 = 0{,}50$ của toàn bộ.

*Từ lớp ấy.* Vậy lớp nằm giữa hai khoảng cách cho nửa kia, 189 kJ/mol.

*So với nước thật.* Lớp này dày 181 pm. Trong chất lỏng, một phân tử nước cách hàng xóm của nó khoảng 280 pm. Như vậy trong lớp này chỉ có chỗ cho *một* hàng phân tử, mà còn chưa đủ một hàng.
:::

Hãy dừng lại ở kết quả này. Môi trường trơn mô tả tốt một đám đông phân tử nhìn từ xa. Mà một nửa câu trả lời lại đến từ vài phân tử chạm vào ion, nơi chẳng có gì trơn cả. Hai phân tử trong số đó khác hai thìa môi trường trơn, cũng như hai con người khác một đám đông. Quả cầu Born đúng với chloride là có phần may mắn, và giờ bạn biết phải nhìn vào đâu khi nó sai.

## Một bán kính không ai đo {#sec:sur-radius}

Trong công thức có hai con số. Hằng số điện môi thì đo được trong một cái cốc. Còn bán kính?

::: example ex:sur-radius (Một quả cầu nhỏ và một quả cầu lớn)
*Một quả cầu mang một điện tích được lợi bao nhiêu trong nước, nếu bán kính của nó là 200 pm? Và nếu là 100 pm?*

*Quả lớn.* $694{,}7 \times 100/200 \times 0{,}987 = \qty{342.9}{kJ/mol}$.

*Quả nhỏ.* $694{,}7 \times 0{,}987 = \qty{685.8}{kJ/mol}$.

*Một thay đổi nhỏ làm được gì.* Bán kính 190 pm thay cho 200 cho 360,9. Một bước 5 phần trăm ở bán kính làm phần lợi dịch đi 18 kJ/mol. Trong một hằng số cân bằng, đó là hơn một thừa số 1000.
:::

Bây giờ hãy đưa cho công thức năm ion, mỗi ion với bán kính của nó trong tinh thể. Chương trình in ra quả cầu, hai bộ giá trị đã công bố, và bán kính mà quả cầu *phải* có để cho ra trung bình của hai bộ ấy.

```go file=examples/Q2/cmd/08-born/main.go region=table
func table() {
    fmt.Println("ion   crystal    ball       published     fits")
    for _, ion := range ions {
        first, second := 4.184*ion.Schmid, 4.184*ion.Marcus
        ball := born.Gain(1, ion.Radius, water)
        fits := born.Radius(1, (first+second)/2, water)
        fmt.Printf("%-4s %5.0f pm %7.1f  %6.1f  %6.1f  %4.0f pm\n",
            ion.Name, ion.Radius, ball, first, second, fits)
    }
}
```

```text
$ go run ./Q2/cmd/08-born
A chloride ion, 181 pm, in kJ/mol
eps   1.0      0.0
eps   2.0   -191.9
eps   5.0   -307.0
eps  10.0   -345.4
eps  20.0   -364.6
eps  78.4   -378.9

ion   crystal    ball       published     fits
Li+     76 pm  -902.4  -476.1  -474.9   144 pm
Na+    102 pm  -672.4  -371.1  -364.8   186 pm
K+     138 pm  -497.0  -297.9  -295.0   231 pm
F-     133 pm  -515.7  -500.8  -464.8   142 pm
Cl-    181 pm  -378.9  -372.8  -340.2   192 pm
```

::: figure fig:sur-gain-against-radius {fig=q2-08-gain-against-radius width=1}
Năm ion mang một điện tích. Đường cong là công thức Born cho nước. Các vòng tròn đặc đứng ở bán kính trong tinh thể và ở phần lợi đã công bố, với một thanh nối hai bộ giá trị [@joung2008].
:::

Các ion âm nằm gần đường cong, còn các ion dương nằm cao hơn nó nhiều. Với lithium, quả cầu sai gần hai lần. Hãy đọc cột cuối, và một quy luật hiện ra. Các ion dương cần một quả cầu lớn hơn trong tinh thể 68, 84 và 93 pm. Các ion âm chỉ cần thêm 9 và 11 pm. Nước có một nguyên tử oxygen lớn và hai nguyên tử hydrogen nhỏ, và nó quay phía oxygen về điện tích dương, quay một nguyên tử hydrogen về điện tích âm. Vì thế các điện tích của nó không lại gần ion dương được như lại gần ion âm. Môi trường trơn không biết gì về chuyện này. Tất cả phải dồn vào bán kính.

Nói cho thật thì mô hình đang ở tình trạng như vậy. Bán kính của lỗ hổng là một con số bạn *chọn* sao cho đáp số ra đúng, và một chương trình dành cho dung môi có cả một danh sách những bán kính như thế.

Và hãy nhìn lại hai cột đã công bố. Với các ion dương, chúng khớp nhau trong vòng 7 kJ/mol, còn với các ion âm, chúng cách nhau 33 và 36. Sao hai bảng số đo lại có thể khác nhau nhiều đến thế? Bạn không thể hoà tan ion chloride mà không có thứ gì mang điện dương đi cùng. Thí nghiệm cho giá trị của cả muối. Chia nó cho hai ion thế nào là một quyết định [@duignan2017]. Trong một số bảng, mọi ion dương nằm thấp hơn ở đây 50 đến 60 kJ/mol, và mọi ion âm cao hơn chừng ấy. Hai bộ của chúng ta chia gần như nhau, nhưng chúng xuất phát từ hai giá trị khác nhau cho proton và ion hydroxide gộp lại, và chỗ khác ấy rơi vào phía ion âm [@joung2008]. Vậy là ngay cả cái đích cũng có thanh sai số hàng chục kJ/mol. Bạn đã gặp đúng rắc rối này ở P7, nơi một điện cực đứng một mình không có thế đo được (@def:abs-absolute-potential).

::: figure fig:sur-check-which-liquid {fig=q2-08-check-which-liquid width=1}
Bốn chất lỏng và hằng số điện môi tương đối của chúng [@wikipediapermittivity2026]. Bốn thanh cho thấy phần đạt được so với phần lợi lớn nhất có thể, và tên của chúng bị bỏ trống.
:::

::: check chk:a-charged-ball
1. Hãy ghép mỗi thanh ở @fig:sur-check-which-liquid với chất lỏng của nó: nước, ethanol, acetic acid, hexane.
2. Nếu bạn vẽ các thanh bằng tay, hai chất lỏng nào không phân biệt được bằng mô hình này?
3. Một ion có điện tích +2 có cùng bán kính với một ion có điện tích +1. Nó được lợi nhiều hơn bao nhiêu?
4. Một người bạn nói: "Phần lợi trải đều khắp cái cốc." Bạn trả lời thế nào?
:::
