---
title: Gần hạt nhân hay ở xa?
source: content/P1-general-chemistry-the-structure-of-matter/06-an-electron-is-not-a-planet/04-near-the-nucleus-or-at-a-distance.md
source_hash: 5a223bf5
translator: agent:vi-2026-12
reviewed_by: ""
---

Đám mây dày nhất ở hạt nhân. Vậy electron thường gặp nhất ở sát hạt nhân. Có đúng không? Hãy đếm các chấm trước khi bạn nói có.

## Các chấm trong một lớp vỏ {#sec:orb-dots-in-a-shell}

Hãy nghĩ đến dân cư của một thành phố hình tròn. Ở trung tâm, nhà cửa đứng sát nhau; càng ra ngoài càng có nhiều vườn. Phần đông người dân sống ở đâu, ở trung tâm chăng? Kilômét vuông quanh toà thị chính là nơi đông đúc nhất. Nhưng chỉ có một kilômét vuông như thế. Vành đai cách toà thị chính 5 km có nhiều kilômét vuông hơn hẳn, nên có nhiều người hơn.

Nguyên tử là một thành phố ba chiều. Hãy cắt không gian quanh hạt nhân thành những lớp vỏ dày như nhau, như một củ hành. @fig:orb-shells-of-an-onion cho thấy chúng lớn lên nhanh thế nào. Thể tích của một lớp vỏ mỏng bằng diện tích của nó nhân với bề dày, mà diện tích mặt cầu là $4\pi r^2$. Ở khoảng cách gấp đôi thì thể tích gấp bốn.

::: figure fig:orb-shells-of-an-onion {fig=p1-06-shells-of-an-onion width=0.85}
Năm lớp vỏ dày như nhau. Quả cầu nhỏ ở giữa có thể tích là 1, và lớp thứ năm có thể tích gấp 61 lần.
:::

Vậy có hai điều kéo về hai phía ngược nhau. Càng ra ngoài, mật độ càng giảm, còn thể tích càng tăng. Số chấm trong một lớp vỏ là tích của hai con số ấy. Bảng dưới đây tính cho các lớp vỏ dày 1 pm, với 10 000 chấm của mức thấp nhất trong hydrogen.

| Khoảng cách, pm | Mật độ, $10^{-6}$ trên $\text{pm}^3$ | Thể tích lớp vỏ, $\text{pm}^3$ | Số chấm trong 10 000 |
|---:|---:|---:|---:|
| 5 | 1,78 | 314 | 5,6 |
| 20 | 1,01 | 5030 | 51 |
| 53 | 0,291 | 35 200 | 102 |
| 100 | 0,0491 | 126 000 | 62 |
| 200 | 0,00112 | 503 000 | 5,6 |

Hãy so hàng đầu với hàng cuối. Ở 5 pm, đám mây dày gấp một nghìn sáu trăm lần ở 200 pm. Lớp vỏ ở đó lại nhỏ hơn một nghìn sáu trăm lần. Vì vậy hai lớp vỏ có số chấm bằng nhau. Ở khoảng giữa, con số leo lên đến một điểm cao nhất, và @fig:orb-density-times-shell cho biết nó ở đâu. Nó nằm ở $a_0$, tức 53 pm.

::: figure fig:orb-density-times-shell {fig=p1-06-density-times-shell width=1}
Mật độ nhân với thể tích lớp vỏ cho số chấm trong lớp vỏ. Đường cong thứ nhất cao nhất ở hạt nhân, đường cong thứ ba cao nhất ở 53 pm, và cả hai đều thuộc về cùng một đám mây.
:::

Bây giờ bạn có hai câu đều đúng, và chúng không mâu thuẫn với nhau. *Chỗ dày đặc nhất là hạt nhân.* *Khoảng cách hay gặp nhất là 53 pm.* Câu thứ nhất so những mẩu không gian to bằng nhau. Câu thứ hai so các lớp vỏ, mà chúng không to bằng nhau. Khi nghe nói rằng electron "chủ yếu" ở một nơi nào đó, hãy hỏi người ta nói theo nghĩa nào. Trong bài thực hành ở nhà của chương này, bạn sẽ tự làm cả hai đồ thị bằng một cây bút và một tờ giấy.

Đồ thị thứ ba có tên riêng. Nó là [phân bố xuyên tâm]{.idx} của orbital, và ta cũng sẽ vẽ nó cho những orbital khác. Ngay tại hạt nhân, nó bằng không. Điều đó không có nghĩa là electron không bao giờ ở đó. Nó có nghĩa là một lớp vỏ có bán kính bằng không thì không có thể tích.

## Có bao nhiêu chấm ở bên trong? {#sec:orb-how-many-inside}

Hãy cộng các lớp vỏ từ hạt nhân trở ra, bạn sẽ biết bao nhiêu chấm nằm trong một quả cầu. Với đám mây này, tổng ấy viết được trong một dòng. Gọi $x = r/a_0$ là khoảng cách đếm bằng bán kính Bohr. Phần các chấm nằm trong khoảng cách này là
$$ 1 - \mathrm{e}^{-2x}\,(1 + 2x + 2x^2). $$ {#eq:orb-inside}

::: example ex:orb-inside (Trong một, hai và bốn bán kính Bohr)
Với $x = 1$, phần ấy là
$$ 1 - 5\,\mathrm{e}^{-2} = \qty{0.323}{}. $$
Vậy chỉ 32,3 phần trăm số chấm nằm trong bán kính của vòng tròn Bohr. Với $x = 2$, ngoặc bằng $1 + 4 + 8 = 13$, và phần ấy là
$$ 1 - 13\,\mathrm{e}^{-4} = \qty{0.762}{}. $$
Với $x = 4$ thì được $1 - 41\,\mathrm{e}^{-8} = 0{,}986$.
:::

Đây là câu trả lời cho phần dự đoán ở đầu chương. Bạn có 1000 nguyên tử, và bạn đoán xem có bao nhiêu electron ở xa hơn 106 pm, tức là xa hơn hai bán kính Bohr. Phần ấy là $1 - 0{,}762 = 0{,}238$, vậy có chừng 238 electron. Nếu bạn đã nói "không electron nào" thì trong đầu bạn có một quỹ đạo. Hành tinh không rời quỹ đạo của nó. Đám mây thì không có ranh giới như vậy.

@fig:orb-chance-inside cho biết phần ấy ở mọi khoảng cách.

::: figure fig:orb-chance-inside {fig=p1-06-chance-inside width=0.85}
Phần các chấm nằm trong một quả cầu quanh hạt nhân. Một nửa số chấm nằm trong vòng 71 pm.
:::

Đường cong tiến sát 100 phần trăm mà không bao giờ tới. Bao giờ cũng còn sót một chút. Trong vòng 222 pm có 99 chấm trên 100, và một chấm ở xa hơn.

## Nguyên tử kết thúc ở đâu? {#sec:orb-where-does-the-atom-end}

Vậy là đám mây không có rìa, mà bạn vẫn cần vẽ nó. Các sách theo chung một quy ước. Họ vẽ cái mặt mà bên trong nó có 90 phần trăm số chấm. Với mức thấp nhất của hydrogen, đó là một quả cầu bán kính 141 pm (@fig:orb-boundary-surface).

::: figure fig:orb-boundary-surface {fig=p1-06-boundary-surface width=0.85}
Cùng một đám mây, vẽ theo hai cách. Bên trái là **hình mô phỏng**. Vài chấm nâu trông như nằm trong vòng tròn. Thật ra chúng ở phía trước hoặc phía sau quả cầu.
:::

Mỗi hình giấu đi một điều. Hình chấm giấu ranh giới, vì chẳng có ranh giới nào. Quả cầu nhẵn giấu điều này: bên trong nó không đều, và cứ mười chấm thì có một chấm nằm ngoài. Nó trông như có một lớp da, mà không có lớp da nào cả. Đồ thị xuyên tâm giấu hướng. Khi thấy một quả cầu nhẵn hay một quả tạ nhẵn trong sách, hãy tự thêm vào trong đầu: *90 phần trăm, và dày nhất ở một chỗ nào đó bên trong.*

Thế còn vòng tròn của Bohr thì sao? @fig:orb-cloud-not-orbit đặt nó bên cạnh đám mây.

::: figure fig:orb-cloud-not-orbit {fig=p1-06-cloud-not-orbit width=0.85}
Quỹ đạo của Bohr và đám mây, trên cùng một thang đo. Bên phải là **hình mô phỏng**. Vòng tròn nét đứt có bán kính của quỹ đạo.
:::

Cả hai đều có năng lượng $-13{,}6$ eV, và trong cả hai đều có con số 53 pm. Ở quỹ đạo, đó là khoảng cách duy nhất. Ở đám mây, đó là khoảng cách hay gặp nhất, còn khoảng cách trung bình thì dài gấp rưỡi, 79 pm. Quỹ đạo thì phẳng, đám mây thì tròn về mọi phía. Con số của Bohr tốt, bức tranh của ông thì không.

::: simulation sim:orb-hydrogen-orbitals (Một nguyên tử của riêng bạn) {sim=hydrogen-orbitals}
Chương trình tính đám mây của một electron quanh một hạt nhân. Với mức thấp nhất, nó ghi ra đồ thị xuyên tâm, phần các chấm nằm trong mỗi khoảng cách, và vị trí của một nghìn chấm.

- Hãy gieo một nghìn chấm khác bằng `-seed 7`. Đếm những chấm ở xa hơn 106 pm. Bạn được số gần 238 đến đâu, và `-seed 8` cho bao nhiêu?
- Cho hạt nhân điện tích 2 bằng `-charge 2`. Hãy đoán trước: bây giờ khoảng cách hay gặp nhất là bao nhiêu?
- Lấy một hạt nhân không phải một điểm mà mềm và rộng, bằng `-soft 30`. Hạt nhân thật không như vậy. Đám mây dịch vào trong hay ra ngoài, và mức năng lượng đi lên hay đi xuống?
:::

::: check chk:near-the-nucleus-or-at-a-distance
1. Một người bạn nói: "Đồ thị xuyên tâm bằng không ở hạt nhân, vậy electron không bao giờ ở đó." Bạn ấy đã lẫn lộn điều gì?
2. Một lớp vỏ ở 150 pm có thể tích gấp mấy lần một lớp vỏ dày như thế ở 50 pm?
3. Hãy tính phần các chấm nằm trong ba bán kính Bohr.
4. Một cuốn sách vẽ 1s thành một quả cầu nhẵn. Hãy nêu hai điều mà hình vẽ ấy giấu đi.
:::
