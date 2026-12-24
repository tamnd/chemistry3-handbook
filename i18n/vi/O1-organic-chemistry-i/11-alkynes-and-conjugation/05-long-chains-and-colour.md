---
title: Những dãy dài và màu sắc
source: content/O1-organic-chemistry-i/11-alkynes-and-conjugation/05-long-chains-and-colour.md
source_hash: 30bea84b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta trở lại với củ cà rốt. Bạn có một diene với bốn nguyên tử trong một đám mây. β-Carotene có mười một liên kết đôi trong một dãy, và cứ giữa hai liên kết đôi lại có một liên kết đơn. Dãy dài hơn thì làm được gì?

## Bậc nhỏ dần đi {#sec:cjg-step}

Một phân tử nhận ánh sáng khi năng lượng của photon vừa khít với bậc từ một mức đầy lên một mức trống. Với một đơn vị ethene đứng riêng, bậc này quá lớn cho ánh sáng mà ta nhìn thấy. Trong một dãy, các mức dịch chuyển. Mỗi liên kết đôi đem đến một mức đầy và một mức trống, và càng có nhiều liên kết đôi, mức đầy cao nhất càng đến gần mức trống thấp nhất. @fig:cjg-levels cho thấy điều này ở bốn chất.

::: figure fig:cjg-levels {fig=o1-11-row-of-levels width=1}
Mức đầy cao nhất và mức trống thấp nhất của các dãy có hai, ba, bốn và mười một liên kết đôi. Các bậc được tính từ những bước sóng đo được. Điểm giữa của mỗi bậc được vẽ ở cùng một độ cao, và đó là do chúng tôi chọn.
:::

Bạn có thể nghĩ đến một sợi dây đàn. Dây dài có nốt trầm, và nốt kế tiếp ở trên nó thì gần. Một electron trong một dãy dài có nhiều chỗ hơn, và các mức của nó nằm sát nhau hơn. Đây là một hình ảnh chứ không phải một chứng minh. Các mức ấy là nghiệm của một phương trình ở Tập Q1.

Các bước sóng thì đo được: 217 nm với buta-1,3-diene và 258 nm với hexa-1,3,5-triene [@libretextsuv2026], và 304 nm với octa-1,3,5,7-tetraene [@wikipediaconjugated2026]. Nguồn thứ hai có 252 nm cho triene, vì vậy hãy coi các con số này chỉ đúng đến vài nanomet. Cả ba đều là tia tử ngoại, nên với mắt ta cả ba chất đều không có màu. Tính ra năng lượng, đó là 551, 464 và 394 kJ cho mỗi mol photon. Mắt bắt đầu nhìn thấy ở khoảng 400 nm, và đó là 299 kJ/mol.

Dãy phải dài bao nhiêu? @fig:cjg-gap có thêm nhiều điểm. Bốn điểm ở giữa là các mạch có một nhóm methyl ở mỗi đầu, với bốn đến bảy liên kết đôi [@christensen2008].

::: figure fig:cjg-gap {fig=o1-11-gap-against-length width=1}
Bước sóng bị nhận lấy, theo số liên kết đôi trong dãy. Đường này chỉ được vẽ khớp với bốn điểm có nhóm methyl. Nó chưa hề thấy β-carotene, vậy mà chỉ lệch chất ấy không quá 6 nm.
:::

::: model mod:cjg-row-and-colour (Dãy dài nhận ánh sáng nhìn thấy) {lean="none: một quy tắc rút ra từ các bước sóng đo được"}
Năng lượng của photon mà một dãy $N$ liên kết đôi liên hợp nhận lấy giảm khi $N$ tăng, gần đúng theo
$$ E = a + \frac{b}{N}. $$ {#eq:cjg-row}
Từ khoảng tám liên kết đôi trở đi, photon ấy thuộc về ánh sáng mà ta nhìn thấy, và chất có màu. Các nguyên tử oxygen và những nhóm khác ở hai đầu dãy có thể làm dịch ranh giới này.
:::

Số tám là một quy tắc ước chừng. Chính trang mà chúng tôi lấy nó cũng nêu tên một loại thuốc có bảy liên kết đôi mà màu vàng [@wikipediaconjugated2026]. Một chất cũng không nhận ánh sáng ở một vạch mảnh mà trong một dải rộng, và mép của dải có thể lấn vào vùng tím trước khi phần giữa của nó đến đó.

::: example ex:cjg-eleven
**Đoán trước củ cà rốt.** *Bốn mạch có nhóm methyl cho $a = 190{,}4$ kJ/mol và $b = 788{,}7$ kJ/mol. Với mười một liên kết đôi, bạn chờ đợi bước sóng nào?*

*Lời giải.* Từ @eq:cjg-row,
$$ E = \qty{190.4}{kJ/mol} + \frac{\qty{788.7}{kJ/mol}}{11} = \qty{262.1}{kJ/mol}. $$
Một mol photon có bước sóng $\lambda$ có năng lượng $(\qty{119627}{kJ.nm/mol})/\lambda$ (@law:lin-photon). Vậy
$$ \lambda = \frac{\qty{119627}{}}{\qty{262.1}{}}\ \text{nm} = \qty{456}{nm}. $$

*Kiểm tra.* Với β-carotene trong hexane, người ta đo được 451 nm [@omlccarotene2026]. Đó là một kết quả tốt cho một đường chỉ có điểm đến số bảy. Đừng tin nó ở đầu kia: với $N = 2$ nó cho 205 nm, còn giá trị đo được là 217.
:::

## Phần bị lấy và phần được thấy {#sec:cjg-taken}

β-Carotene nhận ánh sáng ở 451 nm và, gần như mạnh bằng thế, ở 478 nm. Đó là màu lam và màu lam lục. Từ 520 nm trở đi nó hầu như không nhận gì. Ánh sáng trắng chiếu vào củ cà rốt, phần màu lam ở lại đó, còn các phần lục, vàng, cam và đỏ quay về mắt bạn. Gộp lại, chúng trông có màu cam (@fig:cjg-taken).

::: figure fig:cjg-taken {fig=o1-11-what-is-taken-what-is-seen width=1}
Mức nhận ánh sáng đo được của β-carotene trong hexane, từ bộ dữ liệu PhotochemCAD [@omlccarotene2026; @dixon2005]. Dải ở dưới cho thấy những màu nào bị lấy và những màu nào còn lại.
:::

Vậy màu bạn thấy không phải là màu bị lấy. Nó là phần còn thừa. Điều này đảo ngược nhiều dự đoán đầu tiên: thứ lấy màu lam thì trông không có màu lam.

Chất này còn là một chất màu rất mạnh. Ở 451 nm, một lớp dày 5 cm giữ lại chín phần mười ánh sáng ấy khi chất lỏng chỉ chứa khoảng 1,4 phần triệu mol trong mỗi lít. Với khối lượng mol 536,9 g/mol, đó là 0,8 mg trong một lít. Vì thế bạn có thể hi vọng thấy màu từ một thìa nhỏ cà rốt nạo.

## Chính phân tử ấy {#sec:cjg-molecule}

Hãy xoay nó trong @fig:cjg-carotene. Phần dài ở giữa phẳng, đúng như một dãy phải thế. Cả chín liên kết đôi của mạch đều ở dạng *E*, nên phân tử là một cái que dài khoảng 3 nm. Liên kết đôi đầu tiên và liên kết đôi cuối cùng của dãy nằm trong hai vòng, và hai vòng xoắn ra khỏi mặt phẳng. Các orbital p của chúng xen phủ kém hơn với phần còn lại.

::: figure fig:cjg-carotene {fig=o1-11-carotene-turn width=1 interactive=carotene-turn}
β-Carotene nhìn từ mặt trước và nhìn từ cạnh. Nhìn từ cạnh, dãy mỏng và phẳng, còn hai vòng xoay ra khỏi nó.
:::

Cái que không có nhóm OH và không có điện tích. Nước không có gì để bám vào, còn chất béo thì có những mạch dài cùng loại. Đó là quy tắc hai đầu (@sec:sol-two-ends) cho một phân tử chỉ có đầu ưa béo. Nó tan trong dầu thực vật và hầu như không tan trong nước [@pubchemcarotene2026]. Đó là chiếc thìa của bạn, và chiếc hộp nhựa của bạn. @lab:cjg-carrot-colour đem điều này ra thử.

Một con vật có thể cắt cái que ở giữa, bằng oxygen, và được hai phân tử retinal (@fig:cjg-retinal). Trong mắt bạn có retinal gắn với một protein, và nó nhận lấy ánh sáng nhờ đó bạn nhìn thấy [@wikipediaretinal2026]. Vậy cùng một mẹo được dùng hai lần: một dãy liên kết đôi làm củ cà rốt có màu, và một nửa của dãy ấy ngắm nhìn nó.

::: figure fig:cjg-retinal {fig=o1-11-half-of-it-in-the-eye width=1}
Nhát cắt qua giữa β-carotene, và retinal, một trong hai nửa. Nó có 20 nguyên tử carbon.
:::

## Ba người họ hàng {#sec:cjg-relatives}

Cà chua có lycopene. Nó có cùng công thức với β-carotene, $\ce{C40H56}$, và cũng có mười một liên kết đôi trong một dãy. Nhưng nó không có vòng, nên không phần nào của dãy bị xoắn ra khỏi mặt phẳng. Sự xen phủ trọn vẹn làm bậc nhỏ đi một chút, và lycopene có màu đỏ chứ không phải màu cam [@wikipedialycopene2026]. Nó còn có hai liên kết đôi nữa ở gần hai đầu, nhưng chúng đứng tách ra và không được tính.

Hồng hạc lấy màu của mình từ thức ăn, và một trong các sắc tố của chúng là canthaxanthin [@wikipediaflamingo2026; @wikipediacanthaxanthin2026]. Chất này có hai nhóm C=O, mỗi vòng một nhóm, ở hai đầu dãy. Dãy dài từ mười một liên kết đôi thành mười ba. @fig:cjg-three-colours đặt cả ba cạnh nhau.

::: figure fig:cjg-three-colours {fig=o1-11-three-natural-colours width=1}
Ba người họ hàng có dãy dài: từ cà chua, từ cà rốt và từ hồng hạc.
:::

Xăng và sáp không có dãy nào như thế. Mọi liên kết của chúng đều là liên kết đơn, và bậc của một liên kết đơn ở tận sâu trong vùng tử ngoại. β-Carotene chỉ hơn chúng có vậy: không phải nguyên tử khác, chỉ là một thứ tự khác của các liên kết.

Một dãy dài phải trả giá cho màu của mình. Nó có nhiều chỗ để bị tấn công, và vì vậy bạn có thể chờ đợi một vết ố màu cam nhạt đi khi nằm lâu ngoài ánh sáng. Chương 12 cho bạn biết cái gì tấn công ở đó.

::: check chk:cjg-colour
1. Chất nào trong @fig:cjg-check-colour có màu đậm?
2. Một chất chỉ nhận ánh sáng quanh 450 nm, và nhận mạnh. Nó có màu lam không?
3. Lycopene có mười ba liên kết đôi. Vì sao ta chỉ đếm mười một?
4. Hydrogen được cộng vào mọi liên kết đôi của β-carotene. Màu sẽ ra sao?
:::

::: figure fig:cjg-check-colour {fig=o1-11-check-colour-or-not width=1}
Bốn chất cho câu 1.
:::
