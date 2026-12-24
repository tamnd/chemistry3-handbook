---
title: Hằng số nào quan trọng
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/05-which-constant-matters.md
source_hash: d4c5f0c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chương trình có mười lăm cái tên và chín chữ số trông rất tự tin. Nhưng nó chỉ tốt bằng danh sách và những hằng số mà ai đó đã đưa cho nó. Trong số đó, ta nên nhìn kĩ những hằng số nào?

## Đáp án cho dự đoán của bạn {#sec:eqc-predict-answer}

Hãy nhân đôi mọi hằng số trong bảng, chỉ trừ hằng số của nước. pH đi từ 7,601 lên 7,612. Gần như chẳng đổi gì. Nhiều người nghĩ phải đổi nhiều lắm, vì mọi thứ đều đã đổi. Vậy tại sao?

Hãy xem cái gì giữ pH. Trong nước này, đó là cặp có lượng lớn nhất, $\ce{CO2}$ và $\ce{HCO3-}$. Hãy lấy @eq:eqc-mass-action cho cả hai rồi trừ cho nhau:

$$ \mathrm{pH} = \lg K_{\ce{CO2}} - \lg K_{\ce{HCO3-}} + \lg \frac{[\ce{HCO3-}]}{[\ce{CO2}]} = \qty{16.681}{} - \qty{10.329}{} + \lg\frac{\qty{3.862}{}}{\qty{0.2176}{}} = \qty{7.601}{} . $$

Chỉ *hiệu* của hai hằng số là có tác dụng. Nhân đôi cả hai thì hiệu giữ nguyên. Nhân đôi một trong hai thì nó dời đi $\lg 2 = 0{,}30$. Chương trình nói rằng khi ấy pH tăng 0,24 với $\ce{CO2}$ và giảm 0,23 với $\ce{HCO3-}$. Ít hơn 0,30 một chút, vì các lượng cũng nhường đi một phần.

::: figure fig:eqc-double-one {fig=f5-09-two-tables-two-answers width=1}
Bên trái là pH thay đổi ra sao khi nhân đôi một hằng số, và khi nhân đôi tất cả. Bên phải là phần calcium có bạn đi cùng, với hai giá trị cho hằng số của một cặp. Các giá trị được tính ra.
:::

Vậy đây là một câu hỏi mà bạn có thể đặt cho bất cứ chương trình nào: *đổi một con số, rồi xem cái gì dời đi.* Hỏi thế chẳng tốn gì. Nó cho bạn biết hai hay ba con số nào trong một bảng dài đáng để bạn cẩn thận, và những con số nào có sai cũng không hại.

## Hai bảng không khớp nhau {#sec:eqc-two-tables}

Các hằng số trong bảng của ta lấy từ một tệp dữ liệu của PHREEQC, một chương trình của Cục Khảo sát Địa chất Hoa Kỳ [@parkhurst2013]. Ai cũng đọc được tệp ấy, và chương trình đi kèm không chỉ một tệp dữ liệu. Với mười bốn dạng của ta, hai trong số các tệp ấy khớp nhau khá tốt. Với cặp $\ce{CaHCO3+}$ thì không.

::: example ex:eqc-which-constant (Tin số nào trong hai số?)
Tệp `wateq4f.dat` cho $\lg K = 1{,}106$ với $\ce{Ca^{2+} + HCO3- <=> CaHCO3+}$ [@usgswateq4f2026]. Tính theo các viên gạch của ta, đó là $1{,}106 + 10{,}329 = 11{,}435$. Tệp `phreeqc.dat`, ở bản tháng 12 năm 2026, ghi 6,27 cho đường đi từ các viên gạch của ta. Chuyện này quan trọng đến đâu, và ta tin ai?

*Có quan trọng không?* Chương trình trả lời:

```text
$ go run ./F5/cmd/09-two
lg K    salt     pH     with a partner
11.435  no     7.601    7.8 %
11.435  yes    7.584    5.6 %
 6.270  no     7.606    3.4 %
 6.270  yes    7.588    2.2 %
```

(`salt` là có tính đến muối hay không, `with a partner` là phần calcium có bạn đi cùng.) pH dời đi 0,005. Chẳng ai nhận ra. Nhưng phần calcium có bạn đi cùng giảm từ 7,8 xuống 3,4 phần trăm (những dòng không tính muối). Nếu bạn muốn biết pH, lấy số nào cũng được. Nếu bạn muốn biết calcium tự do, bạn phải chọn.

*Ta tin ai?* 6,27 với các viên gạch của ta nghĩa là $6{,}27 - 10{,}329 = -4{,}06$ cho riêng cặp ấy. Vậy nó nói rằng trên thực tế không có cặp nào như thế. Con số kia thì có lai lịch. Một báo cáo năm 1991 ghi nó là $1{,}11 \pm 0{,}07$, nêu nguồn là phép đo của Plummer và Busenberg năm 1982, và gọi bộ hằng số của họ là chính xác nhất và khớp với chính nó nhất [@ball1991; @plummer1982]. Chúng tôi chỉ đọc được phần tóm tắt của bài viết về phép đo ấy, và công thức ở đó cho 1,106 ở 25 °C. Vì vậy ta lấy 11,435. Vì sao tệp kia ghi 6,27 thì chúng tôi không biết.
:::

Trong báo cáo ấy còn một chuyện thứ hai. Với $\ce{H+ + PO4^{3-} <=> HPO4^{2-}}$, nó in 12,5, còn tệp dữ liệu của ta ghi 12,346. Số nào đúng? Hãy dùng hàng của $\ce{H2PO4-}$. Với 12,346, hằng số giữa $\ce{H2PO4-}$ và $\ce{HPO4^{2-}}$ là $19{,}553 - 12{,}346 = 7{,}207$. Với 12,5 thì nó sẽ là khoảng 7,06. Năm 1943, Bates và Acree đã đo hằng số này rất cẩn thận, và họ được 7,198 [@bates1943]. Vì thế ta coi 12,5 là một chỗ chép nhầm, hoặc một giá trị đã bị làm tròn ở đâu đó. Chẳng ai phải đo lại mới thấy điều này. Một phép trừ là đủ.

::: misconception mis:eqc-constants-exact (Hằng số trong bảng là chính xác)
*Người ta nghĩ:* một con số có ba chữ số thập phân trong một bảng in là một sự thật, như số chữ cái trong một từ.

*Thật ra:* mỗi hằng số là một phép đo do ai đó làm, có độ không đảm bảo, ở một nhiệt độ và trong một thứ nước. Những người khác chép lại, đôi khi chép nhầm. Ba chữ số thập phân cho bạn biết nó được viết ra sao, chứ không cho biết nó chắc đến đâu. Hai bảng ở @ex:eqc-which-constant khác nhau một trăm nghìn lần. Chuyện này làm đáp án dời đi bao xa, bạn sẽ thấy ở @sec:eqc-shake bên dưới. Chúng tôi không tìm thấy nghiên cứu nào cho biết có bao nhiêu người nghĩ như vậy.
:::

## Lắc các hằng số {#sec:eqc-shake}

Nếu các hằng số không chính xác, pH của ta chắc đến đâu? Bạn có thể cầm bút chì đi theo từng độ không đảm bảo qua các phương trình. Có một cách dễ hơn. Hãy dời mỗi hằng số một chút, tuỳ may rủi, và xa đến mức độ không đảm bảo của nó cho phép. Giải. Làm lại, một trăm lần. Rồi nhìn vào một trăm đáp án.

::: figure fig:eqc-shake {fig=f5-09-shake-the-constants width=0.95}
Một trăm đáp án cho nước giếng. Trong mỗi đáp án, cả mười hằng số đều được dời đi một cách ngẫu nhiên. pH chỉ xê dịch vài đơn vị ở chữ số thập phân thứ hai, còn phần calcium xê dịch tới một phần ba giá trị của nó. Các giá trị được tính ra.
:::

pH là $7{,}60$, và một trăm đáp án phân tán 0,015. Phần calcium có bạn đi cùng là 7,8 phần trăm, và chúng phân tán 0,7. Hằng số nào tác động đến pH nhiều nhất? Hãy lắc từng hằng số một. Hai hằng số của $\ce{CO2}$ và $\ce{HCO3-}$ giữ pH, nhưng người ta biết chúng đến 0,01, và cả hai gộp lại chỉ làm phân tán 0,008. Hằng số của cặp $\ce{CaCO3}$ thì chỉ biết đến 0,14, và riêng nó đã làm phân tán 0,013. Vậy một hằng số ít quan trọng có thể gây hại nhiều hơn một hằng số quan trọng, nếu không ai biết rõ nó.

Với bốn trong mười hằng số, báo cáo không ghi độ không đảm bảo, nên ở đó chúng tôi tự phỏng đoán. Phần ghi chú cuối chương có danh sách.

Nhưng hãy cẩn thận. Cách này cho bạn biết độ không đảm bảo của *các con số trong danh sách* gây ra điều gì. Nó không nói gì về những thứ không có trong danh sách.

## Thứ mà danh sách không có {#sec:eqc-missing}

Hãy bỏ $\ce{CaHPO4}$ ra khỏi danh sách rồi giải lại. Chương trình vẫn chạy, mọi tổng đều khớp, điện tích bằng 0, và pH chỉ dời đi 0,02. Nhưng $\ce{HPO4^{2-}}$ bây giờ là 0,072 mmol/L chứ không phải 0,041. Gần gấp đôi, mà không bài kiểm thử nào nhận ra.

::: figure fig:eqc-missing {fig=f5-09-missing-species width=1}
Phosphate trong nước giếng, với danh sách đầy đủ và với danh sách thiếu một cặp. Ở cả hai, mọi bài kiểm thử đều đạt. Các giá trị được tính ra.
:::

::: misconception mis:eqc-not-listed (Chương trình không liệt kê tức là không có)
*Người ta nghĩ:* nếu trong nước còn thứ gì khác thì chương trình đã báo cho tôi.

*Thật ra:* chương trình chỉ biết 15 cái tên mà bạn đưa cho nó, và nó chia các tổng cho những cái tên ấy. Nếu thiếu một dạng, phần của dạng ấy chạy sang các dạng khác, và mọi cuốn sổ vẫn khớp. Một chương trình tìm được các lượng. Nó không tìm được các tên. Muốn tìm tên thì cần hoá học, một danh sách thứ hai để so, hoặc một phép đo (@lab:eqc-phosphate-buffers). Và một cuốn sổ khớp không nói rằng nước này uống được: vi trùng và nitrate không có trong danh sách. Chúng tôi không tìm thấy nghiên cứu nào về ý nghĩ này.
:::

::: figure fig:eqc-error-found {fig=f5-09-error-program-found-it width=0.95}
Ý sai và điều có thật. Chương trình lấy những gì bạn cho vào rồi chia cho những cái tên bạn đưa.
:::

Còn *chúng ta* đã bỏ ra ngoài những gì? Từ các viên gạch của ta, tệp dữ liệu còn có thêm ba cặp: $\ce{CaOH+}$, $\ce{CaPO4-}$ và $\ce{CaH2PO4+}$. Chúng tôi đã cho chúng vào một lần để xem. Cặp nhiều nhất có 0,0037 mmol/L, và pH đi từ 7,601 xuống 7,595. Vậy ở đây ta được phép bỏ chúng ra, và bây giờ ta biết chắc điều đó. Trong nước có tính base thì sẽ khác.

## Muối làm đổi luật chơi {#sec:eqc-salt}

Còn thiếu một điều, và nó làm con số nào cũng dời đi một chút. Quanh mỗi ion trong nước còn có những ion khác. Một đám mây điện tích trái dấu làm cho mỗi ion bớt hăng phản ứng. Định luật của ta dùng các lượng thường, như thể không có đám mây nào.

Phải hiệu chỉnh nhiều hay ít là tuỳ vào tất cả các ion gộp lại, tức là vào *lực ion* $I = \frac{1}{2}\sum c_i z_i^2$. Với nước giếng của ta, nó là 5,87 mmol/L. Hiệu chỉnh thế nào bằng quy tắc Davies thì tập về phân tích định lượng đã chỉ ra (@eq:act-davies). Với chương trình thì việc này không nặng: giải, tính $I$, hiệu chỉnh các hằng số, giải lại, cho đến khi không gì dời đi nữa.

```go file=examples/F5/bottle/salt.go region=salt
// SolveWithSalt is Solve with the rule of Davies for ions in salt water.
// It solves, finds the ionic strength, corrects the constants, and solves again
// until nothing moves.
func SolveWithSalt(species []Species, totals map[string]float64) (Result, error) {
    r, err := Solve(species, totals)
    if err != nil {
        return Result{}, err
    }
    for round := 0; round < 50; round++ {
        strength := Strength(species, r.Amounts)
        lg := Davies(strength)
        r, err = Solve(corrected(species, lg), totals)
        if err != nil {
            return Result{}, err
        }
        r.atPH = lg // a pH is read with the activity of H+, and H+ has one charge
        if math.Abs(Strength(species, r.Amounts)-strength) < 1e-9 {
            return r, nil
        }
    }
    return Result{}, fmt.Errorf("the ionic strength does not settle in 50 rounds")
}
```

Với nước giếng, pH đi từ 7,60 xuống 7,58, và phần calcium có bạn đi cùng từ 7,8 xuống 5,6 phần trăm. Bạn đã thấy điều này ở những dòng có chữ `yes` trong @ex:eqc-which-constant.

::: figure fig:eqc-salt {fig=f5-09-activities-left-out width=0.95}
Trong nước muối, hằng số giữa H₂PO₄⁻ và HPO₄²⁻ dời đi bao xa, theo quy tắc Davies. Khi có nhiều muối hơn, đường này còn đi tiếp, nhưng ở đó quy tắc kém đúng dần. Các giá trị được tính ra.
:::

Trong giếng hay trong hồ, phần hiệu chỉnh này nhỏ. Trong máu, trong dung dịch đệm của phòng thí nghiệm hay trong nước biển thì không nhỏ. Ở @sec:eqc-data-lab, bạn sẽ thấy nó lớn đến đâu, với những dung dịch mà đã có người đo pH.

::: check chk:which-constant-matters
1. pH của một dung dịch do $\ce{NH4+}$ và $\ce{NH3}$ giữ. Hằng số nào trong @fig:eqc-table phải đúng?
2. Mọi bài kiểm thử của một chương trình đều đạt. Hãy kể hai lỗi vẫn có thể còn ở đó.
3. Với ion nào thì phần hiệu chỉnh do muối lớn hơn, $\ce{H2PO4-}$ hay $\ce{HPO4^{2-}}$? Vì sao?
4. Hai bảng ghi 9,25 và 9,24 cho cùng một hằng số. Với những câu hỏi nào thì chênh lệch này đáng kể?
:::
