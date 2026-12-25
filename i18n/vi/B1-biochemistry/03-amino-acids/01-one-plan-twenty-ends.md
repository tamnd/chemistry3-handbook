---
title: Một bản vẽ, hai mươi cái đuôi
source: content/B1-biochemistry/03-amino-acids/01-one-plan-twenty-ends.md
source_hash: 84f85654
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai mươi phân tử thì nhiều quá để học thuộc, nhưng đủ ít để hiểu. Bí quyết là nhìn ra bạn đã biết sẵn bao nhiêu phần của mỗi phân tử.

## Chỉ vẽ một lần {#sec:ami-common-part}

Hãy nhìn bốn phân tử ở @fig:ami-common. Đó là glycine (glyxin), alanine, serine và lysine. Lấy ngón tay che phần có màu của từng hình. Phần còn lại giống nhau cả bốn lần: ở giữa là một nguyên tử carbon, một bên là nitơ, bên kia là một carbon với hai oxygen, và thêm một hydrogen.

::: figure fig:ami-common {fig=b1-03-field-common-part width=1}
Bốn amino acid ở pH 7. Phần sẫm giống nhau ở cả bốn. Phần có màu là mạch bên, và chúng chỉ khác nhau ở đó.
:::

Carbon ở giữa có tên riêng: *carbon α* (đọc là "carbon alpha"). Nó có bốn liên kết, vậy có bốn láng giềng: nhóm có nitơ, nhóm có hai oxygen, một H, và một thứ nữa. Mọi khác biệt nằm ở láng giềng thứ tư. Nó tên là *mạch bên*, và sách cũ ghi nó là R.

::: definition def:ami-amino-acid (Amino acid và mạch bên) {lean="none: một định nghĩa"}
**Amino acid** (axit amin) của protein là phân tử có một nhóm amino và một nhóm carboxylic acid trên cùng một nguyên tử carbon, là carbon α. Láng giềng thứ ba của carbon này là một nguyên tử hydrogen. Láng giềng thứ tư là **mạch bên**, và mỗi loại trong hai mươi loại có mạch bên của riêng mình.
:::

Cái tên ghép từ tên hai nhóm, *amino* và *acid*. Ở pH 7 chẳng nhóm nào trông giống tên của mình, và lát nữa bạn sẽ thấy. Trong nhà có một thành viên hơi lệch quy tắc. Ở *proline*, mạch bên vòng lại và bám vào nitơ, thế là hai bên khép thành một vòng năm nguyên tử. Tất cả các loại khác theo đúng bản vẽ.

::: figure fig:ami-build {fig=b1-03-build-one-in-steps width=1}
Vẽ một amino acid theo bốn bước. Một nguyên tử carbon. Bốn láng giềng của nó. Proton chuyển từ acid sang nitơ. Rồi đến mạch bên, ở đây là $\ce{CH2OH}$ của serine.
:::

Vậy đây là cách để bạn vẽ bất kì loại nào trong hai mươi loại (@fig:ami-build). Vẽ carbon α. Viết $\ce{H3N+}$ ở bên trái và $\ce{COO-}$ ở bên phải. Đặt H xuống dưới, mạch bên lên trên. Từ nay bạn không phải học cả một amino acid nữa. Bạn chỉ học một mạch bên, và mạch bên nhỏ nhất là một nguyên tử duy nhất.

::: figure fig:ami-pick {fig=b1-03-pick-a-side-chain width=0.8 interactive=pick-a-side-chain}
Một amino acid trong không gian, carbon α ở giữa. Vị trí các nguyên tử là vị trí lí tưởng của Chemical Component Dictionary, một hình dạng trong nhiều hình dạng [@wwpdbccd2026]. Trong bản đọc trên máy, bạn đổi mạch bên từng bước và xoay phân tử. Trên giấy, @fig:ami-build cho thấy cùng một bản vẽ ấy.
:::

## Hai điện tích cùng một lúc {#sec:ami-two-charges}

Trên chai ghi $\ce{H2N-CH2-COOH}$. Công thức này có điều gì đó lạ. Bên trái là một base, bên phải là một acid. Chúng ở trong cùng một phân tử, cách nhau hai liên kết, lại ở trong nước, nơi proton chuyền tay nhau suốt ngày. Cả hai có giữ nguyên như thế được không?

Hãy tính thành số. Mỗi nhóm là một bài toán về phần còn proton, theo @eq:pro-share. Nhóm acid của glycine có $\mathrm{p}K_\mathrm{a}$ là 2,35, còn nhóm có nitơ là 9,78 [@wikipediaproteinogenic2026]. Phần của nhóm *còn* giữ proton là $1/(1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}})$.

::: example ex:ami-glycine-form (Trong cốc có dạng nào?)
Glycine ở trong nước, pH 7,0. Bao nhiêu phần số phân tử có COOH? Bao nhiêu phần có NH$_2$?

*Lời giải.* Nhóm acid: pH 7,0 cao hơn $\mathrm{p}K_\mathrm{a}$ của nó $7{,}0 - 2{,}35 = 4{,}65$ đơn vị. Phần còn giữ proton là
$$ \frac{1}{1 + 10^{\qty{4.65}{}}} = \qty{2.2}{} \times 10^{-5}, $$
tức 0,0022 phần trăm. Nitơ: pH 7,0 *thấp hơn* $\mathrm{p}K_\mathrm{a}$ của nó 2,78 đơn vị. Phần đã mất proton là
$$ \frac{1}{1 + 10^{\qty{9.78}{} - \qty{7.0}{}}} = \qty{1.7}{} \times 10^{-3}, $$
tức 0,17 phần trăm.

*Kiểm tra.* Lấy 100 000 phân tử. Hai phân tử có COOH, và 166 phân tử có NH$_2$. Tất cả số còn lại, 99 832, có $\ce{COO-}$ và $\ce{NH3+}$ cùng một lúc.
:::

Vậy công thức trên chai sai với hầu hết các phân tử trong cốc. Proton đã chuyển từ acid sang base, ngay trong nhà, và phân tử mang một điện tích dương và một điện tích âm cùng một lúc (@fig:ami-shares). Tính cả phân tử thì nó trung hoà.

::: figure fig:ami-shares {fig=b1-03-why-both-charges width=1}
Các dạng của glycine ở từng pH. Từ pH 4 đến pH 8, gần như tất cả là dạng có cả hai điện tích. Dạng không có điện tích nào quá hiếm so với thang này, nên đường của nó nằm sát trục. Tính từ hai giá trị $\mathrm{p}K_\mathrm{a}$.
:::

::: definition def:ami-zwitterion (Ion lưỡng cực) {lean="none: một định nghĩa"}
**Ion lưỡng cực** (zwitterion) là phân tử có một điện tích dương và một điện tích âm ở hai chỗ khác nhau, và tính cả phân tử thì không mang điện. *Zwitter* là một từ tiếng Đức, chỉ một thứ là hai thứ cùng một lúc.
:::

Phân tử đúng như trên chai, *không* có điện tích nào, hiếm đến đâu? Hai con số ở trên không trả lời câu này. Chúng cho biết bao nhiêu phân tử có COOH, mà phần lớn những phân tử ấy có một $\ce{NH3+}$ bên cạnh. Nhưng người ta đã nghiên cứu câu hỏi này rồi. Với $\ce{^+H3N-CH2-COO-}$ và $\ce{H2N-CH2-COOH}$ trong nước ở 25 °C, hiệu năng lượng Gibbs là khoảng 30,4 kJ/mol [@zwitterion2005]. Theo @eq:far-gibbs-constant, đó là tỉ số
$$ e^{\qty{30.4}{}/\qty{2.479}{}} = \qty{2.1}{} \times 10^{5}. $$
Cứ một phân tử như trên chai thì có 210 000 ion lưỡng cực, tức là khoảng *năm phần triệu*. Nếu bạn đã đoán "hơn một trăm nghìn lần" thì bạn đúng.

Bây giờ đến một điều làm cả những bạn học giỏi cũng ngạc nhiên. Tỉ số này *như nhau ở mọi pH*. Để đi từ dạng này sang dạng kia, không proton nào phải từ nước đến hay đi vào nước. Nó chỉ đổi chỗ trong phân tử. Ở pH 1, cả hai dạng cộng lại chỉ là một phân tử trong 23, và ở pH 13 chưa đến một phân tử trong một nghìn. Nhưng lúc nào cũng có 210 000 phân tử dạng này cho mỗi phân tử dạng kia.

Hai điện tích ấy làm gì cho chất? Chúng biến nó thành một thứ muối có cả hai ion trong cùng một phân tử. Trong tinh thể, đầu dương của mỗi phân tử nằm cạnh đầu âm của các láng giềng. Vì thế glycine là một chất rắn màu trắng và cứng. Nó không nóng chảy, mà phân huỷ ở khoảng 233 °C, và một lít nước ở 25 °C hoà tan được 250 g [@wikipediaglycine2026]. Để so sánh, hãy nghĩ đến acetic acid. Nó gần như to bằng glycine và chỉ có một trong hai nhóm, và trong phòng ấm nó là chất lỏng.

::: check chk:one-plan-twenty-ends
1. Ở @fig:ami-check-common có ba amino acid. Hãy khoanh phần chung của từng phân tử.
2. Có một mạch bên là $\ce{CH(CH3)2}$. Hãy viết cả amino acid ấy ở pH 7.
3. Ở pH nào thì đúng một nửa glycine có COOH? Ở đó, nitơ của hầu hết các phân tử mang điện tích gì?
4. Một người bạn nói: "Ở pH 1 có nhiều acid, vậy cuối cùng tôi cũng tìm thấy $\ce{H2N-CH2-COOH}$ ở đó." Nửa nào của công thức là đúng?
:::

::: figure fig:ami-check-common {fig=b1-03-check-common-part width=1}
Cho câu kiểm tra 1. Ba amino acid ở pH 7, vẽ theo ba hướng.
:::
