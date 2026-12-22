---
title: Nước đóng cả hai vai
source: content/P2-general-chemistry-reactions-and-energy/08-give-a-proton-take-a-proton/02-water-does-both.md
source_hash: e012a80c
translator: agent:vi-2026-12
reviewed_by: ""
---

Bỏ mọi thứ ra khỏi cốc, chỉ để lại nước. Không acid, không base, không muối. Một máy đo nhạy vẫn thấy một dòng điện rất nhỏ. Có thứ gì trong nước mang điện tích, mà ở đó không có gì ngoài $\ce{H2O}$. Đó có thể là gì?

Bạn đã có câu trả lời, chia làm hai nửa. Nước lấy một proton của acetic acid. Nước cho ammonia một proton. Vậy hãy đặt hai phân tử nước cạnh nhau, và để mỗi phân tử đóng một vai:

::: reaction rxn:pro-water-water (Nước với nước)
$$
\ce{H2O(l) + H2O(l) <=> H3O+(aq) + OH-(aq)}
$$
:::

Một hạt làm được cả hai việc gọi là [lưỡng tính]{.idx}. Trong nước nguyên chất, mỗi ion oxonium có một ion hydroxide sinh ra cùng với nó, nên số ion loại này bằng số ion loại kia. Đó là [sự tự ion hoá của nước]{.idx}.

## Một cặp trong 550 triệu {#sec:pro-one-pair}

Có bao nhiêu cặp? Ở 25 °C, một lít nước nguyên chất có \qty{1.0e-7}{mol} ion oxonium và \qty{1.0e-7}{mol} ion hydroxide [@iapws2024, Table 3]. Cũng một lít ấy nặng 997 g [@nistfluid2026], tức là 55,3 mol nước. Chia cho nhau, bạn thấy cứ $5{,}5\times10^8$ phân tử thì có một cặp.

Hãy coi một phân tử là một ô vuông rộng một milimét. Khi đó $5{,}5\times10^8$ ô phủ kín một cái sàn 23,5 m nhân 23,5 m, như trong @fig:pro-water-ions-count. Trên cả cái sàn ấy, một ô là $\ce{H3O+}$ và một ô là $\ce{OH-}$. Bạn có thể bò cả tuần trên sàn mà không tìm thấy ô nào trong hai ô đó.

::: figure fig:pro-water-ions-count {fig=p2-08-water-ions-count width=1}
Nếu một phân tử nước là một ô vuông 1 mm thì trên cái sàn này có một ion oxonium và một ion hydroxide. Sàn có vạch ở mỗi mét, và người đứng đó cao 1,7 m. Phần bên phải được phóng to.
:::

Hiếm không có nghĩa là ít. Một giọt nước, 0,05 mL, vẫn có $3\times10^{12}$ ion mỗi loại. Chia đều cho mọi người trên Trái Đất thì mỗi người được vài trăm ion, và đó là lí do máy đo thấy được dòng điện.

## Không ion nào sống lâu {#sec:pro-not-for-long}

Hai dấu trên sàn không đứng yên. Một ion oxonium gặp một ion hydroxide thì trao proton cho nó, và cả hai lại là nước. Trong những năm 1950, Manfred Eigen tìm ra cách đo thời gian của việc này. Ông đột ngột làm lệch cân bằng của các ion rồi nhìn nó trở lại. Ông thấy rằng lần gặp nào cũng kết thúc bằng nước, và hằng số tốc độ là \qty{1.4e11}{L/(mol s)} ở 25 °C [@eigen1967, p. 193].

::: example ex:pro-how-long (Một ion sống được bao lâu?)
Khi cân bằng, các ion sinh ra nhanh bằng chúng mất đi. Trong nước nguyên chất chúng mất đi với tốc độ
$$ r = k_2[\ce{H3O+}][\ce{OH-}] = \qty{1.4e11}{L/(mol s)} \times (\qty{1.0e-7}{mol/L})^2 = \qty{1.4e-3}{mol/(L s)}. $$
Có \qty{1.0e-7}{mol/L} ion oxonium, nên một ion sống khoảng $t = \qty{1.0e-7}{mol/L} / \qty{1.4e-3}{mol/(L s)} = \qty{7.1e-5}{s}$, tức là 71 µs.

Một lít nước có 55,3 mol phân tử. Vì vậy một phân tử chờ $\qty{55.3}{mol/L} / \qty{1.4e-3}{mol/(L s)} = \qty{39500}{s}$, khoảng 11 giờ, rồi mới tách ra và cho một phân tử bên cạnh một proton.
:::

Vậy cái sàn không phải là một bức hình cố định. Một cặp dấu tắt đi sau chừng 70 phần triệu giây, và cùng lúc đó một cặp mới sáng lên ở chỗ khác. *Số* dấu mới là thứ không đổi. Ngay trong khoảng đời ngắn ngủi của mình, một dấu cũng không ở yên một ô, như bạn sẽ thấy sau đây.

## Điện tích chạy, nguyên tử ở lại {#sec:pro-relay}

Dấu cộng có một cách đi mà ion sodium không có. Hãy xem điều xảy ra trong @fig:pro-proton-relay, khi nó đứng ở đầu một hàng phân tử nước.

::: figure fig:pro-proton-relay {fig=p2-08-proton-relay width=1 interactive=proton-relay}
Một chuỗi năm phân tử nước và một proton thừa. Điện tích đi từ đầu trái sang đầu phải trong bốn bước. Proton được đánh dấu chỉ di chuyển một lần, sang phân tử bên cạnh. Các độ dài và chuỗi thẳng là do người vẽ chọn.
:::

Phân tử thứ nhất cho phân tử thứ hai một proton. Phân tử thứ hai lúc này có ba nguyên tử hydrogen, và nó cho phân tử thứ ba một. Đó là một proton *khác*. Sau bốn bước, dấu cộng đã ở cách đó mười một ångström, mà không proton nào đi xa quá một ångström. Hãy so sánh với một hàng người chuyền tay nhau những xô nước: nước đến nơi, còn người thì đứng nguyên chỗ.

Bước đi của một proton ngắn đến đâu? @fig:pro-hydronium-3d (a) vẽ một ion oxonium với những phân tử ở sát nó nhất. Mỗi proton trong ba proton của nó chỉ vào nguyên tử oxygen của một phân tử nước. Phần (b) là một trong ba đường ấy. Proton nằm cách nguyên tử oxygen của mình \qty{1.02}{Å} và cách nguyên tử oxygen tiếp theo \qty{1.54}{Å}. Muốn thuộc về nguyên tử tiếp theo, nó phải đến gần nguyên tử ấy cũng tới 1,02. Vậy nó đi $1{,}54 - 1{,}02 = \qty{0.52}{Å}$, còn dấu cộng đi trọn 2,56. Điện tích đi xa gấp năm lần proton.

::: figure fig:pro-hydronium-3d {fig=p2-08-hydronium-3d width=1}
(a) Một ion oxonium giữ ba phân tử nước. (b) Một trong ba đường của nó, trước và sau khi proton di chuyển, với các độ dài tính bằng ångström. Đây là tính toán của chúng tôi cho một nhóm đứng một mình trong chân không, không phải phép đo. Trong (b) chúng tôi giữ yên hai nguyên tử oxygen. Trong chất lỏng các độ dài này thay đổi không ngừng.
:::

Ion sodium thì phải chen qua đám đông, mang theo cả lớp áo nước chung quanh. Vì thế proton đi qua nước nhanh hơn các ion khác có cùng cỡ và cùng điện tích [@swanson2007].

Hãy nhìn lại hàng cuối của @fig:pro-proton-relay. Bây giờ mọi phân tử đều quay về hướng ngược lại. Chuỗi ấy không làm việc được lần thứ hai từ bên trái cho đến khi chúng quay lại. Trong chất lỏng thật, các phân tử lúc nào cũng quay và đi lang thang, các chuỗi hình thành rồi đứt, và điện tích thường quay về đúng đường nó đã đến. Hình chỉ vẽ một lần may mắn.

## Một tích cho mọi dung dịch {#sec:pro-product}

Hai loại ion gặp nhau thì thành nước. Vậy nếu thêm một loại, loại kia sẽ hiếm đi, vì mỗi ion của nó gặp một ion loại kia sớm hơn. Hiếm đi bao nhiêu? Chương 5 có công cụ cho việc này.

::: derivation der:pro-water (Tích số ion của nước) {lean="none: hai dòng đại số từ định luật tác dụng khối lượng"}
@rxn:pro-water-water có một hằng số cân bằng như mọi phản ứng khác. Bản thân nước không có mặt trong đó, vì dung dịch gần như là nước nguyên chất và lượng nước trong mỗi lít hầu như không đổi. Còn lại hai ion:
$$ K_\mathrm{w} = [\ce{H3O+}]\,[\ce{OH-}], $$ {#eq:pro-kw}
trong đó mỗi nồng độ được chia cho \qty{1}{mol/L}, nên $K_\mathrm{w}$ là một con số không có đơn vị.

Trong nước nguyên chất các ion sinh ra từng cặp, nên $[\ce{H3O+}] = [\ce{OH-}]$. Mỗi loại có \qty{1.0e-7}{mol/L}, vậy
$$ K_\mathrm{w} = (\qty{1.0e-7}{})^2 = \qty{1.0e-14}{} \quad\text{ở 25 °C}. $$

Bây giờ hãy thêm một acid hay một base. Nhiệt độ vẫn thế, nên $K_\mathrm{w}$ vẫn thế, và @eq:pro-kw vẫn đúng. Chỉ có một điều thay đổi: hai thừa số không còn bằng nhau.
:::

Tích này gọi là [tích số ion của nước]{.idx}. Con số của nó là do đo được. Bảng quốc tế về nước cho $10^{-13{,}99}$ ở 25 °C, và phần lớn các thí nghiệm lệch khỏi công thức đứng sau nó chưa đến 0,05 ở số mũ [@iapws2024, p. 5]. Trong một dung dịch nhiều muối, các ion tác dụng lên nhau, và tích của hai nồng độ xê dịch đi. Đến khoảng \qty{0.1}{mol/L}, ta bỏ qua điều này.

@fig:pro-kw-hyperbola vẽ quy tắc ấy hai lần.

::: figure fig:pro-kw-hyperbola {fig=p2-08-kw-hyperbola width=1}
Cùng một quy tắc trên hai loại trục. (a) Khi nồng độ này gấp đôi thì nồng độ kia còn một nửa. (b) Nếu mỗi vạch là một luỹ thừa của mười thì đường cong thành đường thẳng, và acid, nước, base cùng nằm gọn trên một trang. Tính từ $K_\mathrm{w} = 1{,}0\times10^{-14}$.
:::

::: example ex:pro-other-ion (Hydroxide trong một acid)
Một chai có hydrochloric acid \qty{0.010}{mol/L}, và mỗi phân tử $\ce{HCl}$ đều đã cho proton của mình. Trong chai có bao nhiêu hydroxide?

Acid cho $[\ce{H3O+}] = 0{,}010$. Nước thêm vào ít đến mức ta có thể quên đi: phần của nó bằng đúng phần của hydroxide, tức là
$$ [\ce{OH-}] = \frac{K_\mathrm{w}}{[\ce{H3O+}]} = \frac{\qty{1.0e-14}{}}{\qty{0.010}{}} = \qty{1.0e-12}{}, $$
tính bằng mol/L. Một giọt acid này, 0,05 mL, vẫn có $5\times10^{-17}$ mol hydroxide. Đó là ba mươi triệu ion.
:::

Vậy không có thứ nước nào không có $\ce{H3O+}$, và không có thứ nước nào không có $\ce{OH-}$. Nhiều người nghĩ rằng acid chỉ có loại này, base chỉ có loại kia, và nước trung tính không có loại nào. Hãy nhìn lại đường cong. Nó không bao giờ chạm vào trục.

Một dung dịch có [tính acid]{.idx} khi nó có nhiều $\ce{H3O+}$ hơn $\ce{OH-}$, có [tính base]{.idx} khi nó có ít hơn, và [trung tính]{.idx} khi hai loại bằng nhau.

::: check chk:water-does-both
1. Nước vôi trong có $[\ce{OH-}] = \qty{0.040}{mol/L}$ ở 25 °C. $[\ce{H3O+}]$ bằng bao nhiêu?
2. Bạn thêm một giọt acid vào nước nguyên chất. Lượng hydroxide giảm. Nó đi đâu?
3. Một cốc có 250 mL nước nguyên chất. Trong đó có bao nhiêu ion oxonium? Bạn đổ đi một nửa nước. Số ion ấy thay đổi thế nào, và $K_\mathrm{w}$ thay đổi thế nào?
4. Trong @fig:pro-proton-relay, proton được đánh dấu sẽ đi bao xa nếu điện tích chạy dọc theo một chuỗi một trăm phân tử?
:::

Ta vừa viết 0,010 cho một chai, $1{,}0\times10^{-7}$ cho chai tiếp theo và $1{,}0\times10^{-12}$ cho chai thứ ba. Mọi việc đều do số mũ làm. Vậy hãy giữ lại số mũ và bỏ phần còn lại.
