---
title: Láng giềng chịu buông tay
source: content/O2-organic-chemistry-ii/06-the-alpha-carbon/01-the-neighbour-that-lets-go.md
source_hash: 1dca06b8
translator: agent:vi-2026-12
reviewed_by: ""
---

Liên kết C−H là liên kết tẻ nhạt nhất trong hoá hữu cơ. Xăng đầy những liên kết này, và một base có thể ở trong xăng hàng năm trời. Trong mục này, bạn sẽ tìm ra chỗ mà cùng liên kết ấy trở thành một acid. Bạn không cần gì mới cho việc này, chỉ cần bốn câu hỏi của O1 và một hình vẽ.

## Tên của các láng giềng {#sec:alp-names}

Nguyên tử carbon của C=O có các láng giềng, và chúng có tên. Người ta đếm chúng bằng chữ cái Hi Lạp, đi ra xa dần khỏi nhóm này (@fig:alp-greek).

::: figure fig:alp-greek {fig=o2-06-alpha-beta-gamma width=1}
Hãy đếm từ C=O ra ngoài. Nguyên tử carbon của chính C=O không có chữ cái. Một ketone có láng giềng ở cả hai phía.
:::

::: definition def:alp-alpha-carbon (Carbon alpha) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Carbon alpha** là một nguyên tử carbon liên kết với nguyên tử carbon của một nhóm C=O. Nguyên tử hydrogen trên nó là một *hydrogen alpha*. Nguyên tử carbon tiếp theo là carbon beta, và nguyên tử sau đó là carbon gamma.
:::

Hãy cẩn thận với một chữ. Trong O1, chữ alpha được đếm từ một nhóm rời. Quy tắc vẫn thế: bắt đầu ngay cạnh nhóm mà ta đang nói đến. Vậy luôn hỏi trước, "alpha so với cái gì?" Trong chương này, đó luôn là C=O.

::: figure fig:alp-find {fig=o2-06-find-the-alpha-hydrogens width=1}
Năm phân tử cho @chk:alp-find. Các nguyên tử H trên khung không được vẽ.
:::

## Xuống bao xa? {#sec:alp-ladder}

Bây giờ hãy so các số p$K_\mathrm{a}$. Với methane, không ai đo được số này trong nước, vì không base nào sống được trong nước lại lấy được proton của nó. Từ những phương pháp đi vòng, người ta đưa ra giá trị khoảng 56 [@wikipediacarbanion2026]. Với acetone, số này là 19,3, và với ethanal là 16,7 [@reich2024]. @fig:alp-powers đặt chúng lên cùng một cái thang.

::: figure fig:alp-powers {fig=o2-06-forty-powers width=1 interactive=forty-powers}
Bảy acid C−H trên cùng một cái thang. Hãy dời vạch, rồi đọc xem giữa nó và methane có bao nhiêu luỹ thừa của mười. Mỗi bậc thang là một thừa số mười.
:::

::: example ex:alp-powers
**Mạnh hơn bao nhiêu lần?** *Hãy so acetone, 19,3, với methane, 56. Hằng số acid tăng theo thừa số nào? Và ở 25 °C, đó là bao nhiêu năng lượng cho mỗi mol?*

*Lời giải.* Các số này là logarit, nên hãy trừ chúng: $56 - 19{,}3 = 36{,}7$. Thừa số là $10^{36{,}7} = 5 \times 10^{36}$, một số có 37 chữ số. Một luỹ thừa của mười đáng giá $RT\ln 10 = \qty{5.71}{kJ/mol}$. Với 36,7 luỹ thừa, ta được khoảng \qty{210}{kJ/mol}.

*Kiểm tra.* Năng lượng này có hợp lí không? Nó hơn một nửa độ bền của một liên kết C−C, vậy là lớn, và nó không lớn hơn sức giữ của một liên kết đơn. Giá trị cho methane là một ước lượng. Nếu nó sai ba đơn vị, thừa số thay đổi một nghìn lần, còn năng lượng chỉ thay đổi \qty{17}{kJ/mol}. Chữ số đầu của thừa số không có ý nghĩa gì. Độ lớn của nó thì có.
:::

Bạn có hình dung được $5 \times 10^{36}$ không? Một lít nước chứa $3{,}3 \times 10^{25}$ phân tử. Vậy muốn có chừng ấy phân tử, bạn cần một cái hồ 0,15 kilômét khối. Một phân tử so với một cái hồ: đó là methane so với acetone.

Nhóm $\ce{CH3}$ của acetone có gì mà methane không có? Nếu nhìn các liên kết của riêng nó thì chẳng khác gì: một nguyên tử carbon và ba nguyên tử hydrogen. Chỉ có láng giềng là mới.

## Cặp electron tìm được nhà {#sec:alp-why}

Hãy làm như ở @sec:whe-four-questions. Đừng nhìn acid. Hãy lấy proton đi, rồi nhìn phần còn lại.

Từ methane, ion $\ce{CH3-}$ còn lại. Một nguyên tử carbon giữ trọn một cặp thừa và trọn một điện tích âm. Carbon giữ electron kém, và không ai giúp nó. Từ acetone, $\ce{CH3-CO-CH2-}$ còn lại, và ở đây cặp riêng nằm cạnh một nhóm C=O. Cặp này có thể vào giữa hai nguyên tử carbon, và cặp π dời đến oxygen. Bây giờ dấu trừ ở trên oxygen, nguyên tử giữ nó tốt hơn nhiều (@fig:alp-two-drawings).

::: figure fig:alp-two-drawings {fig=o2-06-two-drawings-of-an-enolate width=1}
Ion còn lại khi acetone cho đi một proton. Đó là một ion có hai hình vẽ. Giữa hai hình chỉ có các cặp electron đã dời chỗ, không có nguyên tử nào.
:::

::: definition def:alp-enolate (Enolate) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Enolate** là ion còn lại khi một base đã lấy một hydrogen alpha, dưới dạng proton, khỏi một phân tử có C=O. Nguyên tử oxygen và carbon alpha chia nhau điện tích của nó.
:::

Hình vẽ có dấu trừ trên oxygen đáng kể hơn, vì oxygen là ngôi nhà tốt hơn. Nhưng không hình nào là chính cái ion. Hình kia cũng cần, vì nó nhắc bạn rằng carbon alpha vẫn giàu. Bạn sẽ cần điều đó ở Mục 6.4.

## Chỉ khi nằm song song {#sec:alp-lines-up}

Cặp electron chỉ vào được nếu đám mây của nó chạm vào đám mây π. Đám mây π của C=O nằm phía trên và phía dưới mặt phẳng. Một liên kết C−H nằm trong mặt phẳng ấy thì chỉ ra ngoài đám mây. Một liên kết C−H dựng lên khỏi mặt phẳng thì nằm sát cạnh đám mây (@fig:alp-lines-up).

::: figure fig:alp-lines-up {fig=o2-06-only-if-it-lines-up width=1}
Nhìn dọc theo liên kết từ carbon alpha đến C=O. Bên trái, liên kết C−H dựng lên, và cặp electron của nó chảy vào được đám mây π. Bên phải, liên kết nằm trong mặt phẳng, và hai đám mây không gặp nhau.
:::

Với acetone thì điều này không có gì khó, vì nhóm $\ce{CH3}$ quay suốt. Mỗi nguyên tử H trong ba nguyên tử của nó cứ chốc chốc lại dựng lên. Trong một vòng cứng, chuyện có thể khác: một liên kết C−H không bao giờ dựng lên được thì không phải là acid mạnh hơn liên kết của một alkane, dù C=O có ở gần đến đâu.

Vậy "ở cạnh C=O" chỉ là một nửa của quy tắc. Nửa kia là "và liên kết của nó dựng lên được".

## Ở giữa hai nhóm {#sec:alp-between}

Nếu một nguyên tử carbon có C=O ở *cả hai* phía, như nguyên tử ở giữa của pentane-2,4-dione, thì sao? Hãy lấy proton của nó đi. Cặp electron có thể đến nguyên tử oxygen bên trái hoặc bên phải. Có ba hình vẽ, và trong hai hình, dấu trừ ở trên oxygen (@fig:alp-between).

::: figure fig:alp-between {fig=o2-06-between-two-carbonyls width=1}
Một nguyên tử carbon ở giữa hai nhóm C=O. Khi proton của nó đã đi, điện tích có hai nguyên tử oxygen và một nguyên tử carbon làm nhà.
:::

Con số giảm từ 19,3 xuống 8,95 [@iupac2026]. Đó là thêm mười luỹ thừa của mười, sau 37 luỹ thừa lúc đầu. Pentane-2,4-dione là một acid C−H thắng cả phenol, chất có 9,99 và một liên kết O−H.

::: model mod:alp-between-two (Ở giữa hai nhóm C=O) {lean="none: một quy tắc rút ra từ các số pKa đo được"}
Trong nhiều liên kết C−H của một phân tử, liên kết ở nguyên tử carbon *nằm giữa hai* nhóm C=O cho proton trước tiên. Trong một ketone, p$K_\mathrm{a}$ khoảng 19, giữa hai nhóm ketone thì khoảng 9, còn các liên kết C−H không ở cạnh C=O nào thì vẫn gần các số của một alkane.
:::

## Sức đẩy trở lại {#sec:alp-push}

Trong Chương 1, bạn đã xếp các hợp chất có C=O theo độ sẵn sàng, và lí do là sức đẩy của nhóm cạnh C=O. Hãy nhìn bảng này. Thứ tự ấy lại trở về.

| Hợp chất | Láng giềng của C=O | p$K_\mathrm{a}$ của C−H alpha |
| -------------------- | -------------------- | -------------------- |
| ethanal | H | 16,7 [@reich2024] |
| acetone | $\ce{CH3}$ | 19,3 [@reich2024] |
| ethyl acetate | $\ce{OCH2CH3}$ | 25,6 [@amyes1996] |
| acetamide | $\ce{NH2}$ | 28,4 [@richard2002] |
| ethyl 3-oxobutanoate, ở giữa | $\ce{CH3}$ và $\ce{OCH2CH3}$ | 10,68 [@iupac2026] |
| pentane-2,4-dione, ở giữa | $\ce{CH3}$ hai lần | 8,95 [@iupac2026] |

Table: Các số p$K_\mathrm{a}$ của liên kết C−H alpha.

Vì sao cặp riêng của nitơ lại làm *hydrogen ở phía bên kia* thành acid yếu hơn? Vì chỗ đã có người. Trong acetamide, cặp electron của nitơ đã chảy vào C=O, và oxygen đã giàu rồi. Khi cặp của liên kết C−H cũng đến, nó gặp một ngôi nhà chật. Vậy sức đẩy làm cho một amide kiên nhẫn trong động tác A cũng làm nó khó bắt đầu động tác H. Một nguyên nhân có hai hệ quả.

Với các ester và amide, chúng tôi đã đọc phần tóm tắt của hai bài báo chứ không đọc toàn văn.

::: check chk:alp-find
1. Trong @fig:alp-find, hãy đánh dấu mọi carbon alpha và đếm các hydrogen alpha. Có một phân tử không có hydrogen alpha nào.
2. Trong năm phân tử, ở phân tử nào base sẽ lấy proton đầu tiên từ một nguyên tử carbon nằm giữa hai nhóm C=O?
3. Một người bạn nói: "Trong acetone, cả sáu nguyên tử H đều ở trên carbon, vậy cả sáu như nhau, và chúng giống các nguyên tử H của ethane." Nửa nào của câu này đúng?
4. Nhóm $\ce{CH3}$ của ethyl acetate là acid yếu hơn nhóm $\ce{CH3}$ của acetone bao nhiêu luỹ thừa của mười? Hãy nêu lí do bằng một câu.
5. Ethanal còn có nguyên tử H của CHO. Nó liên kết với chính nguyên tử carbon của C=O. Nó có phải là một hydrogen alpha không? Hãy lấy nó đi và nói cặp electron sẽ nằm ở đâu.
:::
