---
title: Nhiệt độ tốt nhất là một cuộc đua
source: content/E3-food-chemistry/06-enzymes-at-work/06-an-optimum-is-a-race.md
source_hash: 9ed0bc4b
translator: agent:vi-2026-12
reviewed_by: ""
---

Sách nói rằng mỗi enzyme có một *nhiệt độ tốt nhất*. Với PPO của giống táo Amasya, đó là 18 °C [@oktay1995]. Với PPO của chuối, đó là 30 °C [@unal2007], còn với bromelain là 50 °C [@martins2014] hoặc khoảng 60 °C [@efsa2026bromelain], tuỳ ai đo. Hai phòng thí nghiệm, một loại enzyme, hai nhiệt độ tốt nhất? *Nhiệt độ tốt nhất có phải là một tính chất của enzyme không?*

## Hai việc cùng nhanh lên một lúc {#sec:cut-hill}

Hãy làm ấm một ống nghiệm có enzyme và cơ chất của nó. Có hai việc xảy ra, và cứ thêm một độ thì cả hai đều nhanh lên.

- *Phản ứng* nhanh lên. Năng lượng hoạt hoá $E_\mathrm{a}$ của nó thường gần 50 kJ/mol, nên mười độ cho hệ số khoảng 2.
- *Sự mất đi* nhanh lên. Ngày càng nhiều phân tử enzyme bỏ hình dạng của mình. Việc này có năng lượng lớn hơn nhiều, ta gọi nó là $E_\mathrm{d}$. Với PPO của chuối, đó là 155 kJ/mol [@unal2007], của lựu là 113 [@rayan2020], và của mít là 103 [@tao2013jackfruit]. Với bromelain, bạn đã tìm được 152 ở @ex:cut-bromelain. Ở gần 60 °C, mười độ cho hệ số từ 3 đến 5.

Khi lạnh, sự mất đi chậm đến mức không ai thấy. Vậy lúc đầu hơi ấm có ích. Nhưng sự mất đi tăng nhanh hơn phần có ích. Ở một nhiệt độ nào đó nó đuổi kịp, và từ đó trở đi, ấm hơn nghĩa là ít hơn.

::: law law:cut-race (Cuộc đua) {evidence=lab:fas-n2o5 lean="none: tích của phương trình Arrhenius và một sự mất đi bậc một"}
Một enzyme được giữ ở nhiệt độ $T$ trong thời gian $t$. Hoạt tính của nó ở cuối là tốc độ mà một enzyme còn nguyên có ở nhiệt độ này, nhân với phần enzyme còn giữ được hình dạng:
$$ A(T,t) = A_0\,\mathrm{e}^{-E_\mathrm{a}/(RT)}\;\mathrm{e}^{-k_\mathrm{d}(T)\,t}, \qquad k_\mathrm{d}(T) = k_0\,\mathrm{e}^{-E_\mathrm{d}/(RT)}. $$ {#eq:cut-race}
Thừa số thứ nhất tăng theo $T$, thừa số thứ hai giảm. Tích của chúng là một ngọn đồi, và chỗ của đỉnh đồi tuỳ vào $t$. Định luật này đúng khi sự mất đi có bậc một và không quay lại được.
:::

::: figure fig:cut-hill {fig=e3-06-hill-of-two-curves width=0.95 interactive=hill-of-two-curves}
Hai đường cong và tích của chúng. Màu vàng đất: tốc độ của enzyme còn nguyên, bằng 1 ở 90 °C. Màu xanh: phần còn lại. Màu đỏ: hoạt tính, tích của hai đường, vẽ sao cho đỉnh bằng 1. Hãy kéo thời gian của phép thử và xem ngọn đồi đi về đâu. Mô hình với 50 và 155 kJ/mol, và chu kì bán huỷ 85,6 min ở 60 °C.
:::

*Đỉnh ở đâu?* Một dòng đại số cho ta một kết quả đáng nhớ.

::: derivation der:cut-optimum (Đỉnh của ngọn đồi) {lean="none: một đạo hàm được cho bằng không, với các bước trong bài"}
1. Lấy logarit. Đỉnh của nó ở cùng nhiệt độ ấy:
$$ \ln A = \ln A_0 - \frac{E_\mathrm{a}}{RT} - k_\mathrm{d}\,t. $$
2. Lấy đạo hàm. Với $k_\mathrm{d}$, đó là $k_\mathrm{d}\,E_\mathrm{d}/(RT^2)$, theo phương trình Arrhenius:
$$ \frac{\mathrm{d}\ln A}{\mathrm{d}T} = \frac{E_\mathrm{a}}{RT^2} - \frac{E_\mathrm{d}}{RT^2}\,k_\mathrm{d}\,t. $$
3. Ở đỉnh, nó bằng không. Thừa số $1/(RT^2)$ mất đi:
$$ k_\mathrm{d}(T_\mathrm{opt})\;t = \frac{E_\mathrm{a}}{E_\mathrm{d}}. $$ {#eq:cut-optimum}
:::

Hãy đọc nó thành lời. *Nhiệt độ tốt nhất là nhiệt độ mà đến cuối phép thử thì một phần nhất định của enzyme đã mất.* Với 50 và 155 kJ/mol, phần còn lại là $\mathrm{e}^{-50/155} = 0{,}72$. Vậy ở nhiệt độ tốt nhất của mình, enzyme đã mất hơn một phần tư. Và phép thử dài hơn thì cần $k_\mathrm{d}$ nhỏ hơn, nên nhiệt độ tốt nhất của nó nằm thấp hơn.

## Tính nó ra {#sec:cut-moving-top}

::: example ex:cut-optimum (Một enzyme, bốn nhiệt độ tốt nhất)
*Câu hỏi.* PPO của chuối có chu kì bán huỷ 85,6 min ở 60 °C, và sự mất đi của nó có năng lượng hoạt hoá 155 kJ/mol [@unal2007]. Phản ứng của nó được 50 kJ/mol, do chúng tôi chọn. Nhiệt độ tốt nhất cho phép thử 10 min là bao nhiêu, và cho 1 h là bao nhiêu?

*Kế hoạch.* Lấy $k_\mathrm{d}$ ở 60 °C từ chu kì bán huỷ. Lấy giá trị $k_\mathrm{d}$ mà đỉnh cần từ @eq:cut-optimum. Rồi tìm nhiệt độ có giá trị ấy, bằng phương trình Arrhenius.

*Tính.* Ở 60 °C: $k_\mathrm{d} = \ln 2/(85{,}6\ \mathrm{min}) = 0{,}00810$ mỗi phút. Ở đỉnh cần $k_\mathrm{d}\,t = 50/155 = 0{,}323$. Trong phép thử 10 min, đó là $k_\mathrm{d} = 0{,}0323$ mỗi phút, bằng 3,98 lần giá trị ở 60 °C. Vậy
$$ \frac{1}{T_\mathrm{opt}} = \frac{1}{\qty{333.15}{}} - \frac{\qty{8.314}{} \times \ln \qty{3.98}{}}{155\,000} = \qty{0.0030016}{} - \qty{0.0000741}{} = \qty{0.0029275}{}\ \mathrm{K^{-1}}, $$
và $T_\mathrm{opt} = 341{,}6$ K = 68 °C. Trong phép thử 1 h, đó là $k_\mathrm{d} = 0{,}00538$ mỗi phút, bằng 0,664 lần giá trị ở 60 °C, và cũng cách ấy dẫn đến 58 °C.

*Kiểm tra.* Phép thử dài hơn có nhiệt độ tốt nhất thấp hơn. Ở 58 °C, chu kì bán huỷ là $\ln 2/0{,}00538 = 129$ min, dài hơn ở 60 °C, đúng như phải thế. Sau một giờ còn lại 72 phần trăm.

*Điều đó nghĩa là gì.* Một enzyme, hai nhiệt độ tốt nhất, và không ai nhầm cả. Nhiệt độ tốt nhất mà không kèm thời gian của phép thử thì chỉ là nửa con số.
:::

::: figure fig:cut-optimum-moves {fig=e3-06-optimum-moves width=0.95}
Cùng một enzyme trong bốn phép thử: một phút, mười phút, một giờ và một ngày. Mỗi đường cong được vẽ với đỉnh của nó ở độ cao 1. Đỉnh đi từ 83 °C xuống 40 °C. Đây là mô hình: người ta chỉ đo sự mất đi từ 60 đến 75 °C, và đường cong cho một ngày nằm xa ngoài khoảng này.
:::

Hãy mang điều này về bếp. Trong chảo, bạn cần vài phút, nên một enzyme có thể làm việc ở 60 °C một lúc và làm được nhiều. Trên kệ, bạn cần vài tuần. Phô mai ở 8 °C có những enzyme tồn tại nửa năm. Trong ống nghiệm, không ai gọi 8 °C là nhiệt độ tốt nhất của chúng, nhưng với *thời gian* này thì nó có thể là một nhiệt độ tốt.

## Mô hình gãy ở đâu {#sec:cut-model-breaks}

Bây giờ hãy đưa mô hình ra xét xử. Bài báo cho chu kì bán huỷ cũng cho nhiệt độ tốt nhất của PPO ở chuối: 30 °C [@unal2007]. Mô hình của chúng tôi nói 83 °C cho phép thử một phút và 68 °C cho mười phút. Không thời gian nào mà người ta dùng cho một phép thử như thế đưa nó về 30 °C được. Ở 30 °C, trong một giờ enzyme hầu như không mất gì.

Enzyme của mít còn nói rõ hơn. Nó bền ở dưới 40 °C, và nhiệt độ tốt nhất của nó là 8 °C [@tao2013jackfruit]. Vậy từ 8 đến 40 °C, cứ thêm một độ thì nó chậm đi, *dù nó không mất đi*.

Hẳn còn một chuyện khác đang diễn ra, và chuyện ấy phải quay lại được. Người ta đã xây dựng kĩ một ý tưởng: giữa hình dạng tốt và hình dạng đã mất có một dạng thứ ba. Nó không có hoạt tính, và khi lạnh nó trở về dạng tốt. Dạng tốt và dạng nghỉ ở trong một cân bằng dịch chuyển theo nhiệt độ [@daniel2013]. Như thế thì enzyme có thể có một nhiệt độ tốt nhất thật sự của riêng mình, và trên đó còn thêm cuộc đua của mục này. Ngoài ra còn những lí do đơn giản hơn. Nước ấm chứa ít oxygen hơn, mà PPO cần oxygen. Và một phép thử nóng có thể dùng hết cơ chất trước khi người ta đọc đồng hồ.

::: figure fig:cut-six-tops {fig=e3-06-six-best-temperatures width=0.95}
Nhiệt độ tốt nhất từ sáu bài báo, đúng như đã đo [@tao2013jackfruit; @oktay1995; @rayan2020; @unal2007; @martins2014; @efsa2026bromelain]. Các phép thử có cơ chất khác nhau và thời gian khác nhau, nên đây không phải là bảng xếp hạng các loại quả.
:::

Vậy cuộc đua còn lại gì? Nó đúng ở nơi mà sự mất đi là điều bạn thấy: trong một phép thử dài, trong một phép thử nóng, trong một cái hộp. Dưới mức đó, nhiệt độ tốt nhất trong một bài báo là bản tường thuật về một phép thử, với cơ chất ấy, pH ấy và thời gian ấy. Vì thế hãy đọc dòng ghi dưới bảng trước khi đọc con số trong bảng.

Và câu trả lời cuối cùng cho phần dự đoán: ở 90 °C, sự hoá nâu ngừng sớm, còn lát trong phòng thì tiếp tục. Trong mô hình của chúng tôi, một nửa enzyme đã mất sau 50 giây. Trong quãng ngắn ấy, bao nhiêu màu nâu được làm ra? Mô hình cho một câu trả lời lạ. Nó nói rằng trước khi mất đi, enzyme làm việc nhanh gấp khoảng 50 lần so với trong phòng, và như thế thì được nhiều quinone bằng một giờ trong phòng. Bài báo về chuối nói ngược lại, vì trên 30 °C, enzyme của nó chậm hơn chứ không nhanh hơn. Vậy ở đây không được tin mô hình, và phải có người đo. Còn một điều nữa quyết định: nhiệt vào nhanh đến đâu. Phần bên trong của một miếng dày ở lại khoảng giữa nguy hiểm trong nhiều phút, và nó có thể *nâu hơn* so với khi không đun.

::: check chk:cut-race
1. Nếu muốn nói phải đun một cái hộp bao lâu để chấm dứt enzyme, bạn cần biết năng lượng nào trong hai năng lượng?
2. Một cửa hàng bán một enzyme "có nhiệt độ tốt nhất là 65 °C". Bạn hỏi câu gì trước khi dùng nó suốt một đêm?
3. Giả sử $E_\mathrm{a}$ và $E_\mathrm{d}$ bằng nhau. Khi đó @eq:cut-optimum nói gì về phần còn lại ở đỉnh?
4. Ở 50 °C, một enzyme có hoạt tính bằng một nửa so với ở 30 °C. Bạn làm nguội nó về 30 °C và đo lại. Có thể có hai kết quả nào, và mỗi kết quả cho bạn biết gì?
:::
