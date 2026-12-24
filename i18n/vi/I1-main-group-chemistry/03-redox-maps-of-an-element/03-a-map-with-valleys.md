---
title: Một tấm bản đồ có thung lũng
source: content/I1-main-group-chemistry/03-redox-maps-of-an-element/03-a-map-with-valleys.md
source_hash: e76bbbad
translator: agent:vi-2026-12
reviewed_by: ""
---

Đi trên núi, bạn không mang theo một danh sách độ dốc. Bạn mang bản đồ có ghi độ cao, và độ dốc nằm sẵn trong đó. Dãy Latimer là một danh sách độ dốc. Vậy các độ cao là gì?

## Độ cao là một năng lượng {#sec:fro-height}

Hãy đặt chính nguyên tố ở độ cao không. Đó là đơn chất: một kim loại, một chất khí, một tinh thể iodine. Bây giờ, với mỗi dạng, hãy hỏi xem làm ra nó từ đơn chất thì tốn bao nhiêu, trong nước có một pH cố định. Câu trả lời là một năng lượng Gibbs. Chia nó cho số nguyên tử và cho $F$, bạn được một con số tính bằng vôn.

::: definition def:fro-frost-diagram (Giản đồ Frost) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **giản đồ Frost** có số oxi hoá $z$ trên trục hướng sang phải. Độ cao của một dạng là năng lượng Gibbs để làm ra dạng ấy từ đơn chất, tính cho một nguyên tử của nguyên tố, chia cho $F$:
$$ h = \frac{\Delta G^\circ}{F}. $$ {#eq:fro-height}
Đơn chất có $z = 0$ và $h = 0$. Nếu $E^\circ$ là thế điện cực chuẩn của bước từ dạng ấy đến đơn chất thì $h = zE^\circ$. Bản đồ đúng cho một pH.
:::

Một vôn độ cao là $F \times \qty{1}{V} = \qty{96.5}{kJ}$ cho mỗi mol nguyên tử. Trong chương này chúng ta gọi hình vẽ ấy là bản đồ, vì chúng ta dùng nó như bản đồ.

Bạn có thể dựng bản đồ của chlorine từ dãy Latimer, từng bước một, như trong @fig:fro-height-is-energy. Bắt đầu ở $\ce{Cl2}$, độ cao 0. Bước đến $\ce{HClO}$ có 1,630 V và một electron. Đi *lên* cầu thang thì tốn chừng ấy năng lượng, vậy $\ce{HClO}$ đứng ở +1,630. Bước từ $\ce{Cl2}$ đến $\ce{Cl-}$ đi theo chiều kia. Nó cho 1,360 V, vậy $\ce{Cl-}$ đứng ở −1,360. Từ $\ce{HClO}$ đến $\ce{HClO2}$ có hai electron ở 1,673 V. Cộng thêm $2 \times \qty{1.673}{}$, bạn đến 4,976.

::: figure fig:fro-height-is-energy {fig=i1-03-height-is-energy width=0.95}
Từ thế điện cực đến độ cao, cho ba dạng thấp nhất của chlorine trong acid. Mỗi bước sang phải là nguyên tử bớt đi một electron.
:::

@fig:fro-chlorine-acid là toàn bộ bản đồ. Bảng dưới đây có các độ cao của nó, và cả các độ cao trong base mà mục sau sẽ cần.

::: figure fig:fro-chlorine-acid {fig=i1-03-frost-chlorine-acid width=1 interactive=build-the-map}
Bản đồ Frost của chlorine ở pH 0. Con số bên mỗi đoạn là thế của đoạn ấy, tính bằng vôn, lấy từ dãy Latimer. Trên trang web, bạn đặt từng điểm một.
:::

| $z$ | Trong acid | $h$ (V) | Trong base | $h$ (V) |
| --: | --- | --: | --- | --: |
| −1 | $\ce{Cl-}$ | −1,360 | $\ce{Cl-}$ | −1,360 |
| 0 | $\ce{Cl2}$ | 0 | $\ce{Cl2}$ | 0 |
| +1 | $\ce{HClO}$ | 1,630 | $\ce{ClO-}$ | 0,420 |
| +3 | $\ce{HClO2}$ | 4,976 | $\ce{ClO2-}$ | 1,782 |
| +5 | $\ce{ClO3-}$ | 7,291 | $\ce{ClO3-}$ | 2,323 |
| +7 | $\ce{ClO4-}$ | 9,742 | $\ce{ClO4-}$ | 3,119 |

## Độ dốc là thế điện cực {#sec:fro-slope}

Hãy lấy hai dạng trên bản đồ. Giữa chúng có một đoạn thẳng. Nó lên cao một đoạn bằng hiệu các độ cao, và đi ngang một đoạn bằng hiệu các số oxi hoá, mà hiệu thứ hai này chính là số electron. Năng lượng cho mỗi electron, chia cho $F$, là một thế. Vậy
$$ E^\circ = \frac{h_2 - h_1}{z_2 - z_1}. $$ {#eq:fro-slope}

Độ dốc giữa hai điểm *bất kì* là thế của bước giữa chúng, dù chúng có là láng giềng hay không. Quy tắc về bước bỏ qua chẳng là gì khác ngoài điều này. Hãy đi từ điểm này đến điểm kia, qua ba ngọn đồi hay theo đường thẳng: độ cao tăng thêm vẫn như nhau. Một đoạn dài nặng ký hơn một đoạn ngắn, và "dài" nghĩa là nhiều electron.

::: figure fig:fro-slope {fig=i1-03-slope-is-potential width=0.95}
Hai đoạn lấy từ bản đồ của nitơ trong acid. Đoạn dốc có 1,769 V, đoạn thoải có 0,928 V. Hình tam giác cho biết cách đọc một độ dốc.
:::

Một đoạn dốc đứng lên về bên phải, như trong @fig:fro-slope ở bên trái, nghĩa là dạng ở trên hút electron mạnh. Nó có thể rơi xuống sâu. Một đoạn đi xuống về bên phải thì ngược lại. Ở đó số *thấp hơn* dễ dàng cho electron đi, như phần lớn kim loại trong acid.

## Ở trên đồi thì tách ra {#sec:fro-hills}

Bây giờ bản đồ trả công cho bạn. Hãy nhìn oxygen trong @fig:fro-oxygen-map. Điểm của hydrogen peroxide đứng cao hơn đường thẳng nối $\ce{O2}$ với nước. Nửa mol nguyên tử oxygen ở trên cao, tại $\ce{O2}$, và nửa mol ở dưới thấp, tại nước, gộp lại có năng lượng của điểm nằm giữa đường thẳng. Vậy peroxide có nhiều năng lượng hơn hai dạng kia khi trộn theo đúng tỉ lệ, và nó có thể rơi xuống thành chúng.

::: figure fig:fro-oxygen-map {fig=i1-03-oxygen-map width=1}
Oxygen trong acid (trái) và trong base (phải). Đường mảnh nối hai đầu, và mũi tên sẫm là lối đi xuống của dạng ở giữa.
:::

::: example ex:fro-peroxide (Rơi xuống bao xa?)
Trong acid, $\ce{H2O2}$ ở −0,695 V và nước ở −2,458. Đường thẳng từ $\ce{O2}$ đến nước đi qua $z = -1$ ở một nửa số đó, −1,229. Điểm của peroxide cao hơn
$$ \qty{-0.695}{} - (\qty{-1.229}{}) = \qty{0.534}{V}, $$
và đó là 51,5 kJ cho một mol nguyên tử oxygen. Một mol $\ce{H2O2}$ có hai mol nguyên tử, vậy là 103 kJ. Đi từ thế điện cực, bạn cũng được như vậy: $\qty{1.763}{} - \qty{0.695}{} = \qty{1.068}{V}$ cho hai electron phục vụ hai phân tử, và $\qty{1.068}{V} \times F = \qty{103}{kJ/mol}$.
:::

Đường thẳng dùng được cho ba dạng bất kì, cả khi dạng ở giữa không nằm đúng chính giữa.

:::: derivation der:fro-line (Vì sao là đường thẳng) {lean="none: một trung bình có trọng số, nói bằng lời"}
Giả sử các nguyên tử ở $z$ biến đổi: một phần $s$ lên số cao hơn $z_2$, và phần $1 - s$ xuống số thấp hơn $z_1$. Không electron nào bị mất, nên số oxi hoá trung bình giữ nguyên:
$$ s\,z_2 + (1 - s)\,z_1 = z. $$
Độ cao của hỗn hợp cũng là trung bình như thế của các độ cao, $s\,h_2 + (1 - s)\,h_1$. Hai trung bình có cùng trọng số, nên hỗn hợp nằm trên đường thẳng nối hai điểm, ngay phía trên chỗ $z$ của trục. Năng lượng thoát ra là độ cao của điểm so với đường thẳng này, nhân với $F$.
::::

::: law law:fro-convexity (Đồi hay thung lũng) {lean="none: một quy tắc từ phép dẫn giải, giới hạn của nó nằm trong bài"}
Một dạng có điểm nằm *cao hơn* đường thẳng nối hai dạng khác thì có thể tự oxi hoá khử thành hai dạng ấy. Nếu nó nằm *thấp hơn* đường thẳng thì hai dạng kia có thể phản ứng với nhau và tạo ra nó. Điều này đúng ở điều kiện chuẩn và ở pH của bản đồ. Nó không nói gì về thời gian cần có.
:::

@fig:fro-hill-or-valley có hình ảnh để ghi nhớ.

::: figure fig:fro-hill-or-valley {fig=i1-03-hill-or-valley width=1}
Một quả bóng trên đồi có thể lăn xuống cả hai phía. Trong thung lũng, hai quả bóng gặp nhau. Một dạng tách ra thì phải đi về *cả hai* phía cùng một lúc, nếu không số electron sẽ không khớp. Một trong hai láng giềng thậm chí có thể đứng cao hơn, như với $\ce{NO}$. Ở trên đồi nghĩa là ở cao hơn đường thẳng nối hai láng giềng.
:::

Hình ảnh này có một giới hạn. Quả bóng lăn về một phía. Nguyên tử thì không làm thế được: cái gì nguyên tử này cho, nguyên tử khác phải nhận.

::: example ex:fro-nitrogen (Bảy dạng của nitơ)
Các năng lượng Gibbs cho độ cao của nitơ trong acid: $\ce{NH4+}$ −0,82; $\ce{N2H5+}$ +0,43; $\ce{N2}$ 0; $\ce{N2O}$ 1,77; $\ce{NO}$ 3,36; $\ce{HNO2}$ 4,39 và $\ce{NO3-}$ 6,25 V. Hãy lấy $\ce{NO}$ ở +2. Các láng giềng của nó đứng ở +1 và +3, nên đường thẳng đi qua chính giữa ở $(\qty{1.77}{} + \qty{4.39}{})/2 = \qty{3.08}{}$. Điểm của nó ở 3,36, cao hơn 0,28 V. Vậy $\ce{NO}$ ở trên đồi.
:::

Hãy làm như vậy cho từng điểm trong @fig:fro-nitrogen-map, và một dạng nổi bật hẳn lên. $\ce{N2}$ là một thung lũng sâu. Tất cả các điểm khác giữa hai đầu đều đứng trên đồi. Vậy cũng không lạ khi phần lớn nitơ trong không khí của Trái Đất là $\ce{N2}$. Nhưng $\ce{NO}$ và $\ce{N2O}$ là những chất khí có thật, và người ta mua được chúng trong bình thép. Để hiểu điều đó chúng ta sẽ cần một ý thứ hai.

::: figure fig:fro-nitrogen-map {fig=i1-03-nitrogen-map width=1}
Nitơ ở pH 0. Các độ cao là của @ex:fro-nitrogen.
:::

## Bền so với cái gì? {#sec:fro-against-what}

Manganese(III) oxide (mangan(III) oxit), $\ce{Mn2O3}$, là một chất rắn màu đen. Nó có bền trong acid không? @fig:fro-two-lines cho hai câu trả lời.

::: figure fig:fro-two-lines {fig=i1-03-one-point-two-lines width=1}
Một phần bản đồ của manganese trong acid. Điểm của Mn₂O₃ nằm cao hơn đường thẳng này và thấp hơn đường thẳng kia.
:::

So với $\ce{Mn^2+}$ và $\ce{MnO2}$ thì nó ở trên đồi, cao hơn đường thẳng của hai dạng ấy 0,26 V. Trong acid nó tách ra thành chúng. So với $\ce{Mn^2+}$ và $\ce{MnO4-}$ thì nó ở trong thung lũng, thấp hơn đường thẳng 0,03 V. Vậy nó không tách ra thành cặp *ấy*. Cả hai câu đều đúng, và từ "bền" đứng một mình thì ở đây không có nghĩa gì. Lần nào cũng phải nói bền so với cái gì.

Với điểm thấp nhất của một bản đồ, bạn cũng cần cẩn thận như thế.

::: misconception mis:fro-lowest (Điểm thấp nhất là chất bền nhất)
*"Trong acid, $\ce{Fe^2+}$ thấp nhất trên bản đồ của sắt. Vậy $\ce{Fe^2+}$ là dạng bền nhất của sắt."* Nhiều sách giáo khoa nói như vậy, và năm 2021 hai nhà hoá học đã chỉ ra vì sao nói thế là sai [@dutton2021].

Độ cao tính năng lượng với những electron đến từ *hydrogen*, vì số không của mọi thế điện cực là điện cực hydrogen. Hãy lấy một bạn cặp khác, và cả bản đồ nghiêng đi. Trong @fig:fro-lowest, electron đi đến oxygen của không khí. Bây giờ $\ce{Fe^3+}$ là thấp nhất. Điểm thấp nhất cho biết một nguyên tố kết thúc ở đâu với *một* bạn cặp, ở *một* pH. Cái không thay đổi theo bạn cặp là đồi và thung lũng, vì khi nghiêng thì mọi đường thẳng vẫn là đường thẳng. Vì thế @law:fro-convexity là công cụ chắc chắn hơn (@sec:fro-hills).
:::

::: figure fig:fro-lowest {fig=i1-03-misconception-lowest-is-best width=1}
Sắt ở pH 0. Bên trái là bản đồ quen thuộc, với hydrogen làm bạn cặp. Bên phải vẫn là ba dạng ấy, khi electron đi đến oxygen và cùng nó tạo ra nước. Điểm thấp nhất đã dời chỗ. Chỗ gãy ở Fe²⁺ không thay đổi.
:::

::: figure fig:fro-who-falls-apart {fig=i1-03-check-who-falls-apart width=0.85}
Dùng cho phần tự kiểm tra: bản đồ của một nguyên tố bịa ra, X.
:::

::: check chk:a-map-with-valleys
1. Hai dạng nào trong @fig:fro-who-falls-apart tự tách ra thành các láng giềng của mình?
2. Đọc từ hình thế của bước từ $\ce{X^2+}$ đến X.
3. Với những dạng nào thì bản đồ không nói gì về sự tự oxi hoá khử, và vì sao?
4. Một bạn cùng lớp quay ngược trục và vẽ +7 ở bên trái. Một ngọn đồi có thành thung lũng không? Dấu của độ dốc thì sao?
:::

Trên bản đồ của chlorine trong acid, chính đơn chất nằm trong một thung lũng nông. Đường thẳng từ $\ce{Cl-}$ đến $\ce{HClO}$ đi qua phía trên nó 0,135 V. Điều đó hợp với mục đầu tiên, ở đó phần lớn chlorine trong dung dịch đậm vẫn giữ nguyên. Trong base, thung lũng này không còn.
