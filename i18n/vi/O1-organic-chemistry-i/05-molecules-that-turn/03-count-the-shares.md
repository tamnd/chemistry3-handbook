---
title: Tính các phần
source: content/O1-organic-chemistry-i/05-molecules-that-turn/03-count-the-shares.md
source_hash: c5177368
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta trở lại với mười tấm ảnh. Bây giờ bạn đã biết các thung lũng của butane, một thung lũng thấp và hai thung lũng cao hơn. Có phải phân tử nào cũng nằm ở thung lũng thấp nhất không? Một quả bóng thì có, nếu bạn để nó ở đó và có chút ma sát. Nhưng lúc nào phân tử cũng bị các láng giềng hích, và những cú hích có cỡ $RT$. Vì thế, luôn có một phần của đám đông ở trên các thung lũng kia. Phần ấy lớn bao nhiêu?

## Từ năng lượng đến phần {#sec:trn-shares}

Bạn đã có sẵn dụng cụ. Trong @der:cha-boltzmann, cơ hội tìm thấy một phân tử ở một cách sắp xếp giảm theo năng lượng của cách ấy, theo thừa số $\mathrm{e}^{-E/(RT)}$ khi tính cho một mol. Ta gọi thừa số này là *trọng số* của hình dạng.

::: derivation der:trn-share-of-a-shape (Phần của một hình dạng)
1. Một phân tử có vài cấu dạng bền, đánh số 1, 2, 3 và cứ thế. Hãy cho cấu dạng thấp nhất năng lượng 0, và gọi năng lượng của các cấu dạng khác, tính từ đó trở lên cho một mol, là $E_1, E_2, \ldots$.
2. Ta coi mọi thung lũng rộng như nhau. Khi ấy mỗi cấu dạng bền được tính là một cách sắp xếp, và cơ hội tìm thấy một phân tử ở cấu dạng $i$ tỉ lệ với trọng số của nó
<!-- chb:allow U004 the energy is given for one mole of molecules -->
$$ w_i = \mathrm{e}^{-E_i/(RT)}. $$
3. Mỗi phân tử nằm ở một trong các thung lũng, nên mọi cơ hội cộng lại bằng 1. Ta được điều này khi chia cho tổng các trọng số. Phần của cấu dạng $i$ là
$$ x_i = \frac{w_i}{w_1 + w_2 + w_3 + \ldots}. $$ {#eq:trn-share}
:::

::: lean der:trn-share-of-a-shape
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:trn-share cho số cấu dạng bền bất kì. Các phần cộng lại bằng 1, và trong hai cấu dạng, cấu dạng thấp hơn luôn có phần lớn hơn. Nó cũng kiểm tra rằng tỉ số của hai phần chỉ cần đến hiệu năng lượng của chúng. Vậy bạn muốn đặt số không của năng lượng ở đâu cũng được. Có hai điều được đưa vào nguyên như thế: định luật Boltzmann, và mọi thung lũng rộng như nhau.
:::

Nếu nhiều cấu dạng bền có cùng năng lượng, mỗi cấu dạng vẫn đứng riêng trong tổng. Butane có hai dạng gauche, một dạng trái và một dạng phải, nên trọng số của gauche có mặt hai lần. Quên lần thứ hai là lỗi hay gặp nhất trong phép tính này.

::: example ex:trn-seventy-percent (Bảy mươi phần trăm)
**Các phần của butane.** *Các dạng gauche cao hơn anti 3,8 kJ/mol. Ở 25 °C, bao nhiêu phần các phân tử là anti?*

*Lời giải.* Trọng số của anti là 1. Trọng số của mỗi dạng gauche ở $T = \qty{298.15}{K}$ là
$$ \mathrm{e}^{-\frac{\qty{3.8}{kJ/mol}}{\const[4]{R} \times T}} = \qty{0.216}{}. $$
Tổng các trọng số là $1 + 0{,}216 + 0{,}216 = 1{,}432$. Phần của anti là $1/1{,}432 = 0{,}698$, tức là 70 phần trăm. Mỗi dạng gauche có $0{,}216/1{,}432 = 0{,}151$, tức là 15 phần trăm.

*Kiểm tra.* Ba phần trong @fig:trn-three-valleys cộng lại bằng 1. Và chúng nằm ở chỗ phải nằm: dạng thấp nhất có hơn một phần ba, mỗi dạng kia có chưa đến một phần ba.
:::

::: figure fig:trn-three-valleys {fig=o1-05-three-valley-shares width=0.8}
Trọng số của ba cấu dạng bền của butane ở 25 °C, và những phần tính được từ đó.
:::

Vậy một máy ảnh chụp mười phân tử sẽ bắt được khoảng bảy phân tử duỗi thẳng và ba phân tử gập. Hình ở đầu chương có bảy và ba. Trong một lần chụp thật có thể là sáu và bốn, hoặc chín và một. Với một đám đông lớn như trong bật lửa, phần ấy coi như chính xác.

## Phần không phải là một tính chất {#sec:trn-not-a-property}

Bảy mươi phần trăm số phân tử là anti. Có phải điều đó nghĩa là có hai loại phân tử butane, loại duỗi thẳng và loại gập? Hãy nhìn @fig:trn-shares.

::: figure fig:trn-shares {fig=o1-05-shares-not-shapes width=1}
Mô phỏng với một số khởi đầu cố định. Bên trái là một nghìn phân tử ở một thời điểm, với số phân tử trong mỗi thung lũng. Một chấm được vẽ ở trên đường cong chỉ để bạn nhìn thấy nó. Bên phải là một phân tử được theo dõi trong một thời gian. Nó là anti trong 69 phần trăm những thời điểm đã vẽ.
:::

Bên trái, bạn thấy nhiều phân tử ở một thời điểm. Bên phải, bạn thấy *một* phân tử ở nhiều thời điểm. Mọi phân tử theo cùng một quy tắc, và phân tử nào cũng ghé qua cả ba thung lũng. Nếu bạn theo dõi một phân tử đủ lâu, nó ở trong thung lũng thấp nhất 70 phần trăm thời gian. Phần ấy là của đám đông, hoặc của một thời gian dài. Nó không phải là của một phân tử ở một thời điểm.

::: law law:trn-one-population (Một chất) {lean="none: một phát biểu về những gì tách riêng ra được"}
Những hình dạng đổi qua lại nhanh hơn mức người ta kịp phân loại chúng thì không phải là những chất khác nhau. Chúng là một chất, có một nhiệt độ sôi và nằm trong một chiếc lọ, và tính chất của chất ấy là trung bình trên mọi hình dạng, mỗi hình dạng được tính theo phần của mình.
:::

Không có lọ butane anti, cũng không có lọ butane gauche. Một lọ chỉ có dạng duỗi thẳng sẽ lại thành hỗn hợp trước khi bạn kịp đậy nắp. Đó là chỗ khác nhau giữa các cấu dạng và các đồng phân của F4. Muốn làm butane từ đồng phân 2-methylpropane của nó thì phải có liên kết đứt. Muốn làm gauche từ anti, một phân tử chỉ cần một cú hích tốt.

Mấy chữ "nhanh hơn mức người ta kịp phân loại" rất quan trọng. Khi một ngọn đồi cao hơn nhiều, vì có những nhóm không lách qua nhau được, hoặc khi trời lạnh đến mức hiếm có va chạm nào đủ mạnh, thì cũng hai hình dạng ấy lại có thể giữ riêng ra. Vậy ranh giới giữa cấu dạng và đồng phân được vạch bằng một chiều cao và một nhiệt độ.

## Nóng hơn, lạnh hơn, và không bao giờ đủ một trăm {#sec:trn-never}

@fig:trn-temperature cho thấy các phần thay đổi theo nhiệt độ thế nào. Ở 200 K, một đêm đông lạnh ở Nam Cực, 83 phần trăm là anti. Ở 1000 K chỉ còn 44 phần trăm.

::: figure fig:trn-temperature {fig=o1-05-shares-against-temperature width=0.8}
Phần của butane anti, và phần của hai dạng gauche cộng lại, tính theo @eq:trn-share với 3,8 kJ/mol.
:::

Từ đường cong, bạn đọc được hai giới hạn. Khi lạnh, mọi phân tử đi về thung lũng thấp nhất. Khi rất nóng, các năng lượng không còn quan trọng nữa, và chỉ *số* thung lũng là đáng kể. Có ba thung lũng, nên anti giảm về một phần ba và không bao giờ thấp hơn. Ở 659 K, một nửa số phân tử là gập. Ngay cả ở đó, từng dạng gauche riêng lẻ vẫn hiếm hơn anti. Chúng cộng lại mới bằng anti, vì chúng có hai.

Cần bao nhiêu năng lượng để một hình dạng trở nên hiếm? Hãy lấy trường hợp đơn giản nhất, hai hình dạng cách nhau một năng lượng $E$. @fig:trn-never-hundred cho biết trong bao nhiêu phân tử thì bạn gặp một phân tử thuộc loại đắt hơn.

::: figure fig:trn-never-hundred {fig=o1-05-never-one-hundred width=0.8}
Trong bao nhiêu phân tử thì có một phân tử mang hình dạng đắt hơn trong hai hình dạng, ở 25 °C. Cứ lên một vạch, thang tăng mười lần.
:::

Với 5 kJ/mol là một trong 8,5, với 10 là một trong 57, và với 20 là khoảng một trong 3200. Ba con số này đáng để nhớ. Thang ấy cũng cho bạn biết vì sao không câu trả lời nào là "100 phần trăm". Một phân tử trong 3200 nghe như chẳng có gì. Nhưng một gam butane có $1{,}0\times10^{22}$ phân tử, và trong đó sẽ có $3\times10^{18}$ phân tử như thế. Một phản ứng có thể đi qua một hình dạng hiếm, nếu hình dạng ấy phản ứng còn hình dạng hay gặp thì không. Một chương sau của tập này có một trường hợp như vậy.

## Một mạch dài hiếm khi thẳng {#sec:trn-decane}

Decane có mười nguyên tử carbon thành một hàng. Nó là một trong nhiều chất lỏng có trong dầu mỏ. Ta vẽ nó thành một đường gấp khúc thẳng. Có bao nhiêu phân tử của nó trông giống hình vẽ?

::: example ex:trn-decane-straight (Một decane trong mười hai)
**Bảy liên kết xoay được.** *@fig:trn-decane có bốn hình dạng của decane. Decane có bảy liên kết C-C ở phía trong, và mỗi liên kết là anti với cơ hội 0,698, như ở butane. Bao nhiêu phần các phân tử duỗi thẳng hoàn toàn, và trung bình có bao nhiêu liên kết là gauche?*

*Lời giải.* Ta coi các liên kết như thể không liên kết nào biết đến liên kết khác. Khi ấy các cơ hội nhân với nhau. Cả bảy liên kết đều là anti trong
$$ \qty{0.698}{}^7 = \qty{0.081}{} $$
số phân tử. Đó là 8 phần trăm, tức là một phân tử trong mười hai. Số liên kết gauche trung bình là $7 \times (1 - 0{,}698) = 2{,}1$.

*Kiểm tra.* Một mạch có một liên kết xoay được là butane, và $0{,}698^1$ cho lại 70 phần trăm của nó. Mỗi liên kết thêm vào phải làm phần ấy giảm đi, và đúng là như thế.
:::

::: figure fig:trn-decane {fig=o1-05-decane-ball width=1}
Bốn cấu dạng bền của decane. Hình đầu là hình mà ta vẫn vẽ. Cả bốn, và hàng trăm hình khác nữa, là cùng một chất.
:::

Hình vẽ trong sách là cấu dạng *riêng lẻ* hay gặp nhất, vậy mà 92 phần trăm số phân tử trông khác nó. Ở đây không có mâu thuẫn. Có $3^7 = 2187$ cách kết hợp anti và gauche, và những cách hiếm thắng nhờ số đông.

Phép tính này có hai giới hạn. Thứ nhất, hai chỗ gauche liền nhau mà xoay ngược chiều nhau thì đưa hai nguyên tử carbon lại gần nhau đến 2,50 Å. Phân tử phải mở các góc ra và trả giá cho việc đó, nên những hình dạng như thế hiếm hơn nhiều so với phép tính của ta. Trong 2187 cách kết hợp, 1610 cách có một cặp như vậy ở đâu đó, và trong phép tính của ta chúng chiếm 23 phần trăm đám đông. Nếu bỏ chúng đi, cứ mười phân tử thì có một phân tử thẳng, chứ không phải mười hai. Thứ hai, ta đã dùng 3,8 kJ/mol của sách giáo khoa. Với 2,8 kJ/mol của chất khí, butane có 61 phần trăm anti, và decane còn có ít phân tử thẳng hơn nữa.

Đây là một lí do khiến dầu chảy được. Một hộp que thẳng có thể xếp ngay ngắn, que này cạnh que kia. Một hộp những mạch lúc nào cũng đổi hình dạng thì không, cho đến khi đủ lạnh. Bạn có thể tự tay cảm nhận con số ấy: trong @lab:trn-wire-chain, bạn tự tay gập mười mạch như thế và đo xem chúng dài bao nhiêu.

::: check chk:trn-shares
1. Hai hình dạng có cùng năng lượng. Phần của chúng là bao nhiêu, và nhiệt độ có làm thay đổi các phần ấy không?
2. @fig:trn-check-gas có các phần của butane với hai năng lượng, 2,8 và 3,8 kJ/mol. Thanh nào ứng với năng lượng nào?
3. Một bạn sinh viên tính cho butane ở 25 °C với 3,8 kJ/mol và được 82 phần trăm anti. Bạn ấy mắc lỗi nào?
4. Hãy nói bằng lời của bạn vì sao không ai có thể bán một lọ butane gauche.
:::

::: figure fig:trn-check-gas {fig=o1-05-check-anti-in-a-gas width=0.8}
Các phần của butane anti và butane gauche ở 25 °C, tính với hai năng lượng khác nhau.
:::
