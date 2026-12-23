---
title: Cho vào bao nhiêu, còn nguyên bấy nhiêu
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/02-what-was-put-in-is-still-there.md
source_hash: 5a6e496f
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái bảng cho biết các lượng dính với nhau ra sao. Nó không cho biết trong chai có bao nhiêu thứ gì. Muốn biết điều đó, ta cần công thức pha.

## Lần lượt từng phản ứng ư? {#sec:eqc-in-its-place}

Nhiều người bắt đầu thế này. "Đầu tiên calcium lấy carbonate, vì phản ứng này mạnh. Rồi đến ammonium, với phần còn lại. Rồi đến phosphate." Nghe như người ta xếp hàng trong cửa hàng. Nhưng trong nước chẳng ai đợi ai. Mọi phản ứng chạy cùng lúc, cả chiều đi lẫn chiều về. Cuối cùng, tất cả *cùng* cân bằng, và mỗi dạng có phần trong vài phản ứng.

::: misconception mis:eqc-one-after-another (Các phản ứng chạy lần lượt)
*Người ta nghĩ:* phản ứng mạnh nhất chạy trước và lấy đủ phần nó cần, rồi đến những phản ứng yếu hơn, cho đến phản ứng cuối cùng.

*Thật ra:* thứ tự ấy nằm trong phép tính của ta chứ không nằm trong chai. Nếu bạn đi qua từng phản ứng, phản ứng thứ hai làm đổi thứ mà phản ứng đầu đã dùng, và bạn phải làm lại từ đầu. Bạn có thể đi vòng quanh như thế, và nếu kiên nhẫn thì có khi cũng đến nơi. Nhưng nước chỉ có một trạng thái mà ở đó mọi phản ứng đều cân bằng, và chương trình tìm thẳng trạng thái ấy, như bạn sẽ thấy ở @sec:eqc-count. Chúng tôi không biết nghiên cứu nào hỏi xem có bao nhiêu người nghĩ như vậy.
:::

::: figure fig:eqc-error-order {fig=f5-09-error-one-after-another width=1}
Ý sai và điều có thật. Bên trái, các phản ứng xếp hàng. Bên phải, tất cả cùng lúc chia nhau vài viên gạch.
:::

Vậy cái gì ở lại, dù các phản ứng làm gì đi nữa? Những viên gạch. Một ion calcium có thể đi một mình hoặc có bạn đi cùng. Biến mất thì không.

::: figure fig:eqc-where-calcium {fig=f5-09-where-is-the-calcium width=1}
Mỗi lít nước đã nhận hai milimol calcium, và chúng ở bốn chỗ. Mỗi chỗ có bao nhiêu là điều ta muốn biết. Còn tổng thì ta biết rồi.
:::

$$ [\ce{Ca^{2+}}] + [\ce{CaHCO3+}] + [\ce{CaCO3}] + [\ce{CaHPO4}] = \qty{2.0}{mmol/L}. $$

Nói bằng ngôn ngữ của @def:eqc-component thì ngắn thôi. Bạn đi dọc cột calcium trong @fig:eqc-table, nhân mỗi số với lượng của hàng ấy, rồi cộng lại.

::: law law:eqc-totals (Các tổng) {lean="none: một định luật tự nhiên, nguyên tử được giữ nguyên, viết cho các viên gạch của một bảng"}
Với mỗi viên gạch $j$, tổng lấy trên mọi dạng bằng đúng lượng đã cho vào, gọi là tổng $T_j$ của nó:
$$ \sum_i a_{ij}\, c_i = T_j . $$ {#eq:eqc-totals}
Định luật đúng chừng nào không có gì rời khỏi chai và không có gì vào thêm, kể cả khí và chất rắn.
:::

## Tổng của H⁺ {#sec:eqc-total-h}

Với calcium thì điều này dễ tin. Còn tổng của $\ce{H+}$ là gì? Đó *không* phải là lượng $\ce{H+}$ có trong nước. Đó là số chữ cái $\ce{H+}$ trong tất cả những gì bạn đã cho vào, đếm theo đúng cái bảng ấy. Mỗi $\ce{HCO3-}$ mang theo một, mỗi $\ce{CO2}$ mang hai và mỗi $\ce{OH-}$ mang trừ một.

::: example ex:eqc-recipe (Công thức pha của nước giếng)
Nước của chúng ta là một lít nước tinh khiết với 2,0 mmol $\ce{Ca(HCO3)2}$, 0,2 mmol $\ce{CO2}$ và 0,1 mmol $\ce{(NH4)2HPO4}$. Năm tổng là bao nhiêu?

Trước hết, tách các muối ra: 2,0 $\ce{Ca^{2+}}$, 4,0 $\ce{HCO3-}$, 0,2 $\ce{CO2}$, 0,2 $\ce{NH4+}$ và 0,1 $\ce{HPO4^{2-}}$. Rồi đếm các chữ cái.

| Cho vào | mmol/L | H⁺ | Ca²⁺ | CO₃²⁻ | PO₄³⁻ | NH₃ |
| --- | --: | --: | --: | --: | --: | --: |
| $\ce{Ca^{2+}}$ | 2,0 | | 2,0 | | | |
| $\ce{HCO3-}$ | 4,0 | 4,0 | | 4,0 | | |
| $\ce{CO2}$ | 0,2 | 0,4 | | 0,2 | | |
| $\ce{NH4+}$ | 0,2 | 0,2 | | | | 0,2 |
| $\ce{HPO4^{2-}}$ | 0,1 | 0,1 | | | 0,1 | |
| **Tổng:** | | 4,7 | 2,0 | 4,2 | 0,1 | 0,2 |

Tổng của $\ce{H+}$ là 4,7 mmol/L. Nước có pH 7,6, nên trong số đó chỉ 0,000025 mmol/L là tự do. Gần như mọi $\ce{H+}$ đều nằm trong một từ.
:::

Một tổng có thể nhỏ hơn không được chăng? Với calcium thì không bao giờ. Với $\ce{H+}$ thì được. Hãy cho 1 mmol $\ce{NaOH}$ vào một lít nước. Nó mang theo 1 mmol $\ce{OH-}$, và theo cách viết của chúng ta, đó là $-1$ mmol $\ce{H+}$. Một tổng nhỏ hơn không chẳng phải là lỗi. Nó nói rằng phần lấy đi nhiều hơn phần cho vào, như một món nợ.

::: figure fig:eqc-total-of-h {fig=f5-09-total-of-h width=1}
Ba cái chai, mỗi chai có 1 mmol/L của một chất. Tổng của H⁺ lớn hơn không ở chai acid, bằng không ở chai nước muối và nhỏ hơn không ở chai base. Còn lượng H⁺ thì lớn hơn không ở cả ba chai.
:::

Chương trình đếm bằng chính cái bảng ấy, nên không thể có chuyện đếm một kiểu mà tính một kiểu:

```go file=examples/F5/bottle/bottle.go region=totals
// Totals says how much of each stone was put in. The recipe uses names of the list.
// Water in the recipe counts nothing, so leave it out.
func Totals(species []Species, recipe map[string]float64) (map[string]float64, error) {
    totals := map[string]float64{}
    left := len(recipe)
    for _, s := range species {
        amount, found := recipe[s.Name]
        if !found {
            continue
        }
        left--
        for stone, count := range s.Parts {
            totals[stone] = totals[stone] + float64(count)*amount
        }
    }
    if left > 0 {
        return nil, unknownName(species, recipe)
    }
    return totals, nil
}
```

Hàm này đi qua danh sách. Nếu một dạng có trong công thức pha, hàm cộng các viên gạch của dạng ấy, mỗi viên nhân với lượng. Biến `left` đếm xem còn bao nhiêu tên trong công thức pha chưa gặp. Nếu cuối cùng vẫn còn sót một tên, đó là tên mà danh sách không có, và hàm báo lỗi. Nếu không, một công thức pha có `Mg+2` sẽ lặng lẽ đánh mất magnesium của nó.

## Đếm những thứ chưa biết {#sec:eqc-count}

Ta đã biết đủ chưa? Ta tìm 15 lượng, nên cần 15 phương trình. Mười dạng là những từ có nhiều hơn một chữ cái, hoặc có dấu trừ. Mỗi dạng cho một phương trình với một hằng số. Và có năm tổng. Mười với năm là mười lăm.

::: figure fig:eqc-count {fig=f5-09-count-the-unknowns width=1}
Mười lăm ẩn số và mười lăm phương trình. Biết năm viên gạch là biết tất cả. Vậy chỉ có năm ẩn số.
:::

Còn hay hơn nữa. Khi biết năm số $x_j$, bạn tính được từng lượng trong 15 lượng từ @eq:eqc-mass-action. Vậy hãy đặt định luật thứ nhất vào định luật thứ hai:

$$ \sum_i a_{ij}\, K_i\, 10^{\,\sum_k a_{ik} x_k} = T_j, \qquad j = 1 \ldots 5. $$ {#eq:eqc-five}

Năm phương trình cho năm ẩn số. Một cái chai có một trăm dạng ghép từ năm viên gạch thì vẫn chỉ có năm ẩn số. Vì thế những viên gạch đáng công.

## Điện tích là lần nhìn thứ hai {#sec:eqc-charge}

Nước không mang điện tích. Nếu bạn cộng điện tích dương của mọi ion rồi trừ đi các điện tích âm, bạn được số không. Nhưng quy tắc này nằm ở đâu trong các phương trình của chúng ta? Ta chưa hề dùng đến nó.

Nó nấp trong các tổng. Ở mỗi hàng của bảng, điện tích là tổng điện tích của các viên gạch. Vì vậy điện tích của toàn bộ nước bằng các tổng cộng lại, mỗi tổng nhân với điện tích của viên gạch ấy:

$$ \sum_i z_i\, c_i = \sum_j z_j\, T_j . $$ {#eq:eqc-charge}

::: example ex:eqc-charge (Công thức pha có trung hoà không?)
Với nước giếng, vế phải tính bằng mmol/L là
$$ \qty{4.7}{} \times 1 + \qty{2.0}{} \times 2 - \qty{4.2}{} \times 2 - \qty{0.1}{} \times 3 + \qty{0.2}{} \times 0 = \qty{4.7}{} + \qty{4.0}{} - \qty{8.4}{} - \qty{0.3}{} = 0. $$
Vậy nước sẽ trung hoà về điện, dù các hằng số là bao nhiêu.
:::

Cách kiểm tra này được việc gì? Nó không tìm ra một hằng số sai, vì trong đó không có hằng số nào. Nó cũng không tìm ra một bước tính hỏng của chương trình. Nó tìm ra một *công thức pha* không thể có. Hãy nghĩ đến nhãn của một chai nước khoáng. Nếu điện tích cộng và trừ trên nhãn không khớp nhau, thì nhãn thiếu một ion, hoặc có một con số sai (@exr:eqc-mineral-water).

::: figure fig:eqc-charge-check {fig=f5-09-charge-as-a-check width=1}
Cộng và trừ của nước giếng, rồi cũng công thức pha ấy khi có người quên ammonium. Cặp cột thứ hai hở 0,2 mmol/L. Các con số được tính ra.
:::

::: figure fig:eqc-check-totals {fig=f5-09-check-totals width=0.9}
Dùng cho phần tự kiểm tra: một công thức pha và ba tổng. Có một tổng sai.
:::

::: check chk:what-was-put-in-is-still-there
1. Trong ba tổng ở @fig:eqc-check-totals, tổng nào sai, và đúng ra phải là bao nhiêu?
2. Bạn thổi 0,3 mmol $\ce{CO2}$ vào một lít nước giếng. Những tổng nào thay đổi, và đổi bao nhiêu?
3. Bạn cho 1 mmol $\ce{NaCl}$ vào một lít nước giếng. Trong năm tổng, tổng nào thay đổi? Vì sao ở đây chương trình không cần sodium và chloride để tính pH?
4. Bạn cần bao nhiêu con số để biết hết về một cái chai có 40 dạng ghép từ 7 viên gạch?
:::
