---
title: Bài tập
source: content/Q2-computational-chemistry/08-water-around-it/exercises.md
source_hash: "79ec43c9"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu. Hai sao cần hai ý tưởng, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý ở phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra. Với một quả cầu mang một điện tích, bán kính $r$, trong nước, hãy dùng $\Delta G = -68\,580/r$ tính bằng kJ/mol với $r$ tính bằng pm. Hai điện tích đơn cách nhau 100 pm có 1389,4 kJ/mol trong khoảng không, và $RT = \qty{2.479}{kJ/mol}$. Tất cả đều là việc làm trên giấy.

## Những bước đầu tiên

::: exercise exr:sur-double-charge {level=1 kind=computation}
Một ion calcium $\ce{Ca^2+}$ có sáu hàng xóm thì có bán kính 100 pm trong tinh thể [@shannon1976; @shannonpymatgen2023].

- *(a)* Một quả cầu cỡ này mang một điện tích được lợi bao nhiêu trong nước?
- *(b)* Còn với hai điện tích?
- *(c)* Một quả cầu mang *một* điện tích phải nhỏ đến đâu để được lợi nhiều như ở (b)?
- *(d)* Cắt đôi ion calcium: hai quả cầu 100 pm, mỗi quả mang một điện tích, ở xa nhau trong nước. Bên nào được lợi nhiều hơn, hai quả cầu hay một ion? Hãy nói lí do bằng một câu.
:::

::: exercise exr:sur-good-enough-liquid {level=1 kind=context}
Bạn tìm một chất lỏng giữ các ion gần tốt bằng nước, vì nước đóng băng ở 0 °C mà dụng cụ của bạn đứng ngoài trời vào mùa đông. Theo quả cầu Born, ít nhất phải có 95 phần trăm của phần lợi lớn nhất có thể.

- *(a)* Bạn cần hằng số điện môi tương đối ít nhất là bao nhiêu?
- *(b)* Chất nào trong số này đạt: hexane (1,9), acetic acid (6,2), ethanol (24,3)? (Các giá trị lấy từ [@wikipediapermittivity2026].)
- *(c)* Một ion chloride đi từ ethanol sang nước. Quả cầu còn được lợi thêm bao nhiêu kJ/mol? Đó là thừa số nào trong một hằng số cân bằng?
- *(d)* Vậy nói ethanol "gần tốt bằng nước" có đúng không? Hãy nêu một điều mà quả cầu không biết.
:::

::: exercise exr:sur-no-dipole {level=1 kind=data}
Benzene không có moment lưỡng cực. Một người bạn nói: "Vậy môi trường trơn không cảm thấy nó, và phần điện của nó bằng không."

- *(a)* Cậu ấy có đúng không? Hãy trả lời trước khi đọc (b), và trả lời lại một lần nữa sau đó.
- *(b)* Electron của vòng nằm ở phía trên và phía dưới mặt phẳng của vòng, còn các nguyên tử hydrogen ở rìa thì hơi dương. Thành có dấu gì ở phía trên vòng, và dấu gì ở rìa?
- *(c)* Cộng mọi điện tích trên thành lại. Bạn được bao nhiêu?
- *(d)* Carbon dioxide cũng không có moment lưỡng cực. Bạn chờ đợi điều gì ở nó?
:::

::: exercise exr:sur-standard-state {level=1 kind=computation}
Methane có $\Delta G_\mathrm{hyd} = \qty{8.4}{kJ/mol}$, từ 1 mol/L trong pha khí đến 1 mol/L trong nước. Ba cuốn sách in 8,4; 16,3 và 26,3 kJ/mol, và cả ba đều đúng.

- *(a)* Hãy giải thích 16,3.
- *(b)* Cuốn sách thứ ba cũng bắt đầu với 1 bar, và nó kết thúc ở một thứ nước trong đó *mọi* phân tử đều là phân tử methane, nếu cách cư xử của dung dịch loãng còn kéo dài được đến đó. Một lít nước có 55,3 mol. Hãy giải thích 26,3.
- *(c)* Một chương trình cho 10,3 kJ/mol với methane. Hãy tính "sai số" của nó so với từng con số trong ba con số. Con số nào là một sai số thật?
:::

## Hai ý tưởng, hoặc một đồ thị

::: exercise exr:sur-two-layers {level=2 kind=derivation}
Lớp nước đầu tiên quanh một ion không quay tự do được, vì ion giữ nó. Vì vậy nó đáp lại một trường thêm vào yếu hơn nước tự do. Hãy làm một biển tốt hơn có hai phần: hằng số điện môi tương đối $\varepsilon_1$ từ thành của ion ở $r$ ra đến $R$, và $\varepsilon_2$ từ đó trở đi.

- *(a)* Giải thích cho một người bạn trong ba câu, vì sao nạp điện cho một quả cầu chỉ tốn một nửa năng lượng của hai điện tích đã đầy đủ.
- *(b)* Từ @eq:sur-born, hãy chứng tỏ rằng không gian ở xa hơn $R$ cho phần $r/R$ của phần lợi trong một môi trường trơn duy nhất.
- *(c)* Hãy chứng tỏ rằng ion trong biển hai phần được lợi
$$ \Delta G = -\frac{N_\mathrm{A} q^2}{8\pi\varepsilon_0}\left[\left(1-\frac{1}{\varepsilon_1}\right)\left(\frac1r-\frac1R\right) + \left(1-\frac{1}{\varepsilon_2}\right)\frac1R\right]. $$
- *(d)* Tính nó cho một ion chloride với $r = 181$ pm, $R = 362$ pm, $\varepsilon_1 = 5$ và $\varepsilon_2 = 78{,}4$. So với 379 kJ/mol của một môi trường trơn duy nhất và với các giá trị đã công bố 340 và 373.
- *(e)* Hằng số điện môi của lớp đầu tiên là một con số do bạn chọn. Con số nào khác trong chương này cũng thuộc loại ấy?
:::

::: exercise exr:sur-radius-from-value {level=2 kind=computation}
Hai bộ số liệu cho −500,8 và −464,8 kJ/mol với ion fluoride, và −372,8 và −340,2 với chloride [@joung2008].

- *(a)* Với mỗi giá trị trong bốn giá trị ấy, quả cầu cần bán kính nào?
- *(b)* Trong tinh thể, bán kính của fluoride là 133 pm và của chloride là 181 pm. Bộ số liệu nào hợp với quả cầu đơn giản hơn?
- *(c)* Đó có phải là lí do để tin bộ số liệu ấy hơn không?
- *(d)* Bạn muốn biết phần lợi của chloride đến mức 4 kJ/mol. Bạn phải biết bán kính chính xác đến đâu? Hãy so với độ dài của một liên kết $\ce{C-H}$, 109 pm.
:::

::: exercise exr:sur-error-of-k {level=2 kind=computation}
**Trước hết hãy đoán sai số.** Một chương trình với môi trường trơn cho −15,9 kJ/mol cho sự hydrat hoá của một ketone nhỏ mà nó chưa từng gặp. Trước khi làm tiếp, hãy viết ra một thanh sai số cho con số này. Hãy dùng @sec:sur-trust.

- *(a)* Thanh sai số là ±4 kJ/mol. Tỉ số giữa nồng độ trong nước và trong khí nằm giữa những giá trị nào?
- *(b)* Một xưởng làm sạch không khí cần tỉ số này đúng trong vòng một thừa số 1,5. Được phép sai bao nhiêu kJ/mol?
- *(c)* Bạn có giá trị đo của ketone nhỏ hơn một bậc. Bạn dùng nó thế nào?
- *(d)* Người ta hỏi chính chương trình ấy về tỉ số của ketone giữa nước và *dầu*. Sai số sẽ nhỏ hơn hay lớn hơn? Hãy nói nó phụ thuộc vào điều gì.
:::

::: exercise exr:sur-two-forms {level=2 kind=computation}
Trong nước, dạng glycine có hai điện tích nằm thấp hơn dạng không có điện tích 30,4 kJ/mol [@zwitterion2005].

- *(a)* Ở 25 °C, phần nào của các phân tử không có điện tích?
- *(b)* Một người bạn dùng môi trường trơn và tìm được 22 kJ/mol. Phần mà cậu ấy tính ra sai bao nhiêu lần? So sai số của cậu ấy với các thanh sai số ở @sec:sur-trust.
- *(c)* Dạng có hai điện tích phải được lợi trong nước nhiều hơn dạng kia bao nhiêu, nếu trong pha khí nó nằm *cao hơn* dạng kia 80 kJ/mol? (Con số 80 là do chúng tôi nghĩ ra.)
- *(d)* Cậu ấy thả dạng có hai điện tích trong pha khí, và cuối lần chạy cả hai điện tích không còn nữa. Chương trình của cậu ấy có hỏng không? Điều này nói gì về một thung lũng trong pha khí?
:::

::: exercise exr:sur-three-or-smooth {level=2 kind=context views=true}
Ion acetate $\ce{CH3COO-}$ là phần còn lại của acetic acid khi proton đã đi. Điện tích của nó được chia cho hai nguyên tử oxygen.

- *(a)* Vẽ điều bạn sẽ nhìn thấy: một cái cốc có ion này trong nước. Có gì trong đó cho bạn biết là có một điện tích?
- *(b)* Vẽ các hạt: ion và vài phân tử nước ở các nguyên tử oxygen của nó. Nguyên tử nào của mỗi phân tử nước chĩa về đâu?
- *(c)* Bây giờ vẽ cũng cảnh ấy theo cách nhìn trơn. Nét nào của bạn còn lại?
- *(d)* Viết công thức cho cách nhìn trơn, coi ion là một quả cầu mang một điện tích. Bạn lấy bán kính nào, và công thức làm mất điều gì?
- *(e)* Quyết định: môi trường trơn, hay vài phân tử có môi trường trơn bao quanh? Trước khi tính, hãy nói bạn lấy bao nhiêu phân tử và vì sao.
:::

::: exercise exr:sur-methods-paragraph {level=2 kind=context}
**Hãy đọc đoạn phương pháp này.** Nó do chúng tôi nghĩ ra.

"Mọi cấu trúc được tối ưu hoá trong pha khí bằng B3LYP/6-31G*. Có kể đến ảnh hưởng của dung môi. Hàng rào cho sự tấn công của anion là 92,4 kJ/mol, khớp rất tốt với giá trị thực nghiệm 90 kJ/mol. Chúng tôi kết luận rằng phương pháp này mô tả đúng phản ứng."

- *(a)* Câu thứ hai để ngỏ bốn câu hỏi nào về dung môi?
- *(b)* Phản ứng có một anion. Hãy nêu hai lựa chọn trong câu đầu là một rủi ro cho nó.
- *(c)* 92,4 là năng lượng hay năng lượng Gibbs, và với trạng thái chuẩn nào? Điều này có thể thay đổi bao nhiêu?
- *(d)* Viết lại câu cuối sao cho nó nói đúng điều mà sự khớp nhau cho thấy.
:::

## Ba sao

::: exercise exr:sur-two-ions-meet {level=3 kind=derivation}
Hai quả cầu 200 pm, một quả mang điện tích +1 và một quả −1, đứng cách nhau 500 pm. @fig:sur-problem-two-charges cho thấy năng lượng của chúng theo khoảng cách trong ba môi trường.

- *(a)* Tính năng lượng của cặp ở 500 pm trong khoảng không, ở $\varepsilon_\mathrm{r} = 2$ và trong nước, mỗi lần tính từ lúc hai ion ở xa nhau *trong chính môi trường ấy*.
- *(b)* Bây giờ tính mọi thứ từ lúc hai ion ở xa nhau trong *khoảng không*. Hãy chứng tỏ rằng cặp ở khoảng cách $d$ có
$$ E = -\left(1-\frac1{\varepsilon_\mathrm{r}}\right)\frac{N_\mathrm{A}e^2}{4\pi\varepsilon_0 r} - \frac{N_\mathrm{A}e^2}{4\pi\varepsilon_0\varepsilon_\mathrm{r} d}, $$
rồi tính nó cho ba môi trường.
- *(c)* *Cả cặp* được lợi bao nhiêu khi đi từ khoảng không vào nước? Hãy so với phần lợi của hai ion đứng riêng.
- *(d)* Một cặp ion đứng trong một chất lỏng béo, bên cạnh một giọt nước. Ở đâu nó tách rời dễ hơn, và những con số nào nói điều đó?
- *(e)* Một cặp ion thật trong nước có một phân tử nước ở giữa, hoặc không có. Đường cong của bạn nói gì về chuyện này?
:::

::: figure fig:sur-problem-two-charges {fig=q2-08-problem-two-charges width=1}
Cho @exr:sur-two-ions-meet. Hai ion trái dấu trong ba môi trường. Mọi năng lượng được tính từ lúc hai ion ở xa nhau trong khoảng không.
:::

::: exercise exr:sur-charge-is-born {level=3 kind=derivation views=true}
Một phân tử trung hoà mở ra, và trên ngọn đèo nó có +0,8 và −0,8 điện tích nguyên tố trên hai quả cầu 200 pm vừa chạm nhau.

- *(a)* Trong cốc: bạn chờ đợi phản ứng nhanh hơn hay chậm hơn trong một chất lỏng giữ điện tích giỏi?
- *(b)* Bằng các hạt: vẽ ngọn đèo, và các phân tử nước ở cả hai đầu.
- *(c)* Bằng công thức: chứng tỏ rằng ngọn đèo được lợi $0{,}64 \times 347{,}3 \times (1 - 1/\varepsilon_\mathrm{r})$ kJ/mol.
- *(d)* Tính phần lợi trong ethanol ($\varepsilon_\mathrm{r} = 24{,}3$) và trong nước, và thừa số giữa hai tốc độ suy ra từ đó.
- *(e)* Ở @ex:ipr-factor, một phản ứng loại này trong nước nhanh gấp 340 000 lần trong ethanol, và đó là 31,6 kJ/mol. Quả cầu giải thích được phần nào của nó? Phần còn lại là gì?
:::

::: exercise exr:sur-first-layer {level=3 kind=estimation}
Bao nhiêu phân tử nước chạm vào một ion chloride? Hãy lấy lớp từ thành của ion ở 181 pm ra đến 362 pm (@fig:sur-problem-first-layer). Trong nước lỏng, mỗi phân tử có một chỗ rộng 0,030 nm³.

- *(a)* Tính thể tích của lớp và số phân tử.
- *(b)* Theo @ex:sur-where, lớp này cho 189 kJ/mol. Mỗi phân tử được bao nhiêu?
- *(c)* Theo ước tính của P1, phân tử nước đầu tiên bên một ion trong pha khí được giữ với 59 kJ/mol, khi hai tâm cách nhau 300 pm (@ex:sti-ion-in-water). Hãy cho hai lí do vì sao (b) nhỏ hơn.
- *(d)* Làm lại (a) với một lớp kết thúc sớm hơn 30 pm, và một lớp kết thúc muộn hơn 30 pm. Điều này nói gì về "số phân tử trong lớp đầu tiên"?
- *(e)* Hãy nói bằng một câu vì sao môi trường trơn là hình ảnh kém về lớp này, kèm một con số từ (a).
:::

::: figure fig:sur-problem-first-layer {fig=q2-08-problem-first-layer width=1}
Cho @exr:sur-first-layer. Lớp nằm giữa hai mặt cầu quanh một ion chloride, vẽ đúng tỉ lệ, và một phân tử nước bên cạnh.
:::

::: exercise exr:sur-same-on-both-sides {level=3 kind=data}
Đây là ethanol từ hộp đầy ở @sec:sur-table và ba phân tử nữa từ cùng bộ số liệu [@freesolvfile2017; @mobley2014], tính bằng kJ/mol.

| Phân tử | Đo được | Tính ra |
| --- | ---: | ---: |
| ethane | 7,7 | 10,3 |
| ethanol | −20,9 | −14,2 |
| butan-1-ol | −19,7 | −13,5 |
| hexan-1-ol | −18,4 | −12,6 |

- *(a)* Tính bốn sai số.
- *(b)* Bạn chỉ cần *hiệu số* giữa hexan-1-ol và ethanol. Sai số của hiệu số tính ra lớn bao nhiêu?
- *(c)* Làm như vậy với ethanol và ethane.
- *(d)* Bạn biết giá trị đo của ethanol và không biết gì khác. Hãy đoán trước butan-1-ol với sự giúp đỡ của chương trình.
- *(e)* Cái hộp đắt hơn môi trường trơn rất nhiều, mà với các alcohol nó lệch 6 kJ/mol. Điều này cho bạn biết gì về câu "hộp đầy biết nhiều nhất"?
:::

::: exercise exr:sur-never-met {level=3 kind=context}
Một nhóm đã dựng một mô hình dung môi mới. Nó có 40 con số được khớp, khớp với 300 giá trị đo. Độ lớn trung bình của sai số cho 300 giá trị này là 2,1 kJ/mol. Nhóm viết: "Mô hình mới chính xác đến 2,1 kJ/mol."

- *(a)* Vì sao con số này không nói mô hình tốt đến đâu với phân tử của bạn?
- *(b)* Hãy lập kế hoạch cho một phép thử tốt hơn với chính 300 giá trị ấy.
- *(c)* Một người bạn chia danh sách bằng cách bốc thăm. Một người bạn khác lấy ra mọi phân tử có nguyên tử nitrogen. Phép thử nào khó hơn, và mỗi phép thử cho biết điều gì?
- *(d)* Trong phép thử khó hơn, sai số là 6 kJ/mol. Nhóm chỉ muốn viết con số của phép thử dễ hơn. Hãy viết câu nên có trong bài báo.
- *(e)* Mô hình không có phân tử nào mang hai điện tích trong danh sách của nó, mà bạn lại có một phân tử như thế. Bạn làm gì?
:::
