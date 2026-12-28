---
title: Cái màng chảy xuống
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/03-a-film-runs-down.md
source_hash: f93975bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ quay lại cái thìa. Một lớp si-rô bám trên tường, và chính trọng lượng của nó kéo nó xuống. Một mặt bám vào tường. Mặt kia chỉ chạm không khí. Nó chảy nhanh đến đâu, và nó mỏng đi đến đâu?

## Đường cong của tốc độ {#sec:vsc-film-profile}

Trước khi có công thức nào, hãy đoán đường cong. Ở tường, tốc độ bằng không. Ở mặt thoáng, không khí hầu như không cản gì, nên hầu như không có động lượng nào đi sang đó. Không có mật độ dòng nghĩa là không có độ dốc. Vậy đường cong phải bắt đầu nằm ngang ở mặt thoáng và kết thúc bằng số không ở tường. Ở giữa, mỗi lát mỏng góp thêm trọng lượng của mình vào mật độ dòng, nên đường cong càng lúc càng dốc (@fig:vsc-film-profile).

::: figure fig:vsc-film-profile {fig=t2-02-film-profile width=1}
Màng si-rô dày 1 mm trên bức tường thẳng đứng. Bên trái là mặt thoáng, ở đó tốc độ lớn nhất và đường cong nằm ngang. Bên phải là tường. Tốc độ trung bình bằng hai phần ba tốc độ lớn nhất.
:::

Ta đo $x$ từ mặt thoáng về phía tường. Màng dày $\delta$.

::: theorem thm:vsc-film (Màng chảy xuống) {lean="none: một kết quả về một mô hình chất lỏng; phần suy ra ở ngay dưới"}
Màng dày $\delta$ trên tường thẳng đứng, chảy êm và ở trạng thái dừng, có tốc độ
$$ u(x) = \frac{\rho g}{2\eta}\,(\delta^2 - x^2) . $$ {#eq:vsc-film-profile}
Tốc độ lớn nhất ở mặt thoáng, và tốc độ trung bình bằng hai phần ba số ấy:
$$ u_\mathrm{face} = \frac{\rho g\,\delta^2}{2\eta},\qquad \bar u = \frac{\rho g\,\delta^2}{3\eta} . $$ {#eq:vsc-film-mean}
:::

::: derivation der:vsc-film (Cái màng từ các lát mỏng của nó) {lean="none: một cân bằng trên lớp mỏng và hai phép tích phân"}
1. Cân bằng của lát mỏng cho $\mathrm{d}\tau_\mathrm{s}/\mathrm{d}x = \rho g$ (@sec:vsc-shell). Ở mặt thoáng $\tau_\mathrm{s} = 0$. Vậy $\tau_\mathrm{s} = \rho g\,x$: ở mỗi chỗ, mật độ dòng bằng trọng lượng của tất cả phần màng nằm phía ngoài chỗ ấy.
2. Định luật Newton đổi mật độ dòng thành độ dốc: $\mathrm{d}u/\mathrm{d}x = -\rho g\,x/\eta$.
3. Lấy tích phân. $u = C - \rho g\,x^2/(2\eta)$ với một số $C$.
4. Chất lỏng bám vào tường, nên $u = 0$ tại $x = \delta$. Từ đó $C = \rho g\,\delta^2/(2\eta)$.
5. Trung bình của $\delta^2 - x^2$ từ 0 đến $\delta$ là $\delta^2 - \delta^2/3 = \tfrac23\,\delta^2$. Đó là tốc độ trung bình.
:::

::: example ex:vsc-film (Hai màng si-rô)
*Câu hỏi.* Màng si-rô dày 1,0 mm chảy nhanh đến đâu? Với 1286 kg/m³ và 58,5 mPa s, tốc độ ở mặt thoáng là
$$ u_\mathrm{face} = \frac{1286\times\qty{9.81}{}\times(\qty{1.0e-3}{})^2}{2\times\qty{0.0585}{}}\ \text{m/s} = \qty{0.108}{m/s} , $$
và trung bình là 0,072 m/s. Màng dày bằng một nửa chỉ có một phần tư: 0,027 và 0,018 m/s.

*Nhìn lại.* Màng 0,1 mm có tốc độ bằng một phần trăm, mỗi giây 1 mm ở mặt thoáng. Màng mỏng tự giữ lấy mình. Đây là nửa đầu của câu trả lời cho chuyện cái thìa.
:::

Cũng công thức ấy có dùng cho nước được không? Với 1 mm nước, nó cho 4,9 m/s. Thay số vào thì dễ, nhưng công thức chỉ đúng với dòng chảy êm, mà màng nước như thế thì không êm. Ở @sec:vsc-reynolds, bạn sẽ có một phép thử nói cho bạn biết điều ấy trước khi dùng công thức.

## Vì sao chút cuối cùng dường như chẳng bao giờ đi hẳn {#sec:vsc-drain}

Trên thìa, không ai rót thêm si-rô từ phía trên. Màng cứ chảy đi, nên nó mỏng dần, mà màng mỏng hơn thì chảy chậm hơn. Càng còn ít thì càng ở lại lâu.

::: derivation der:vsc-drain (Sau một thời gian thì màng dày bao nhiêu?) {lean="none: một cân bằng cho cái màng thay đổi chậm"}
1. Qua mỗi mét bề ngang của tường, mỗi giây có thể tích $\delta\,\bar u = \rho g\,\delta^3/(3\eta)$ chảy qua.
2. Một chỗ gồ nhỏ trên màng chảy xuống mà vẫn là một chỗ gồ. Ở chỗ màng dày $\delta$, dày thêm $\Delta\delta$ thì mỗi giây có thêm thể tích $\rho g\,\delta^2/\eta\times\Delta\delta$. Vậy chỗ có bề dày $\delta$ đi xuống với tốc độ $\rho g\,\delta^2/\eta$.
3. Mọi bề dày đều xuất phát ở mép trên, lúc thời gian bằng không. Sau thời gian $t$, bề dày $\delta$ đã xuống đến độ sâu $z = \rho g\,\delta^2 t/\eta$.
4. Đổi ngược lại:
$$ \delta(z,t) = \sqrt{\frac{\eta\,z}{\rho g\,t}} . $$ {#eq:vsc-drain}
5. Bề dày trung bình từ mép trên xuống đến độ sâu $z$ bằng hai phần ba bề dày tại $z$, vì trung bình của một căn bậc hai bằng hai phần ba giá trị cuối của nó.
:::

Màng mỏng ở trên và dày ở dưới, hình dạng của nó là nửa parabol nằm nghiêng (@fig:vsc-film-on-sheet-shape). Theo thời gian nó chỉ mỏng đi, theo *căn* của thời gian.

::: figure fig:vsc-film-on-sheet-shape {fig=t2-02-film-on-sheet-shape width=1}
Si-rô trên tấm cao 10 cm sau 30 s, 2 phút và 8 phút. Bề dày vẽ to gấp năm trăm lần. Mỗi đường cong có thời gian gấp bốn đường trước nó, và bề dày bằng một nửa.
:::

::: example ex:vsc-drain (Tấm nhựa chảy hết si-rô)
*Câu hỏi.* Một tấm 10 cm × 10 cm vừa ra khỏi si-rô, hai mặt đều dính si-rô. Sau một phút, trên đó còn bao nhiêu? Ở mép dưới, màng dày
$$ \delta = \sqrt{\frac{\qty{0.0585}{}\times\qty{0.10}{}}{1286\times\qty{9.81}{}\times60}}\ \text{m} = \qty{88}{\micro m} . $$
Trung bình là hai phần ba số ấy, 59 µm. Trên 200 cm² thì đó là 1,2 cm³, tức là 1,5 g.

| thời gian, s | 30 | 60 | 120 | 240 | 480 |
| --- | ---: | ---: | ---: | ---: | ---: |
| màng trung bình, µm | 83 | 59 | 41 | 29 | 21 |
| si-rô trên tấm, g | 2,1 | 1,5 | 1,1 | 0,75 | 0,53 |

*Nhìn lại.* Từ phút thứ nhất đến phút thứ tư, khối lượng còn một nửa. Từ phút thứ tư đến phút thứ mười sáu, nó lại còn một nửa. Chẳng có giọt nào là giọt cuối cùng.
:::

::: figure fig:vsc-film-gets-thin {fig=t2-02-film-gets-thin width=1 interactive=vsc-film-gets-thin}
Bề dày trung bình của màng trên tấm 10 cm theo thời gian, cho si-rô và cho nước. Đường cong lúc đầu xuống nhanh, rồi hầu như không xuống nữa. Trên màn hình, một thanh trượt đổi thời gian.
:::

Đây là phần còn lại của câu trả lời. Sau mười phút cái thìa vẫn bóng, vì mỗi lần mất bớt là màng mỏng đi, mà màng mỏng hơn thì chảy chậm hơn. Phần còn lại nằm sát thành, nơi hầu như không gì chuyển động. Với nước cũng là định luật ấy, và màng mỏng hơn bảy lần. Sau một phút nó còn trung bình 9 µm. Rồi nó khô đi, còn si-rô thì không.

Định luật này có ích. Ở @sec:vsc-lab-question, bạn sẽ cân một cái màng như thế và từ đó tìm ra độ nhớt. Và khi người thợ sơn không vui, cũng là vì định luật này.

::: figure fig:vsc-paint-and-runs {fig=t2-02-paint-and-runs width=1}
Hai lớp của cùng một thứ sơn. Lớp mỏng khô trước khi kịp chảy. Lớp dày gấp đôi chảy nhanh gấp bốn, và để lại những vệt sơn chảy.
:::

Lớp sơn là một cái màng trên tường. Dày gấp đôi thì chảy nhanh gấp bốn, lại lâu khô hơn. Vì thế sơn hai lớp mỏng tốt hơn sơn một lớp dày. Sơn tốt còn làm được gì nữa, bạn xem ở @sec:vsc-start-stress.

::: check chk:a-film-runs-down
1. Màng dày lên gấp ba. Tốc độ ở mặt thoáng thay đổi thế nào, và thể tích chảy xuống trong mỗi giây thay đổi thế nào?
2. Một chai si-rô đứng dốc ngược và chảy dần. Sau 10 phút, trên thành chai còn 6 g. Khi nào thì còn 3 g?
3. Ở chỗ nào trong màng thì ứng suất cắt lớn nhất, và với màng si-rô 1 mm thì nó là bao nhiêu?
:::
