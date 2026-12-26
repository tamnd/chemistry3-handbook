---
title: Chỗ nó sai
source: content/Q1-quantum-chemistry/09-small-disturbances/05-where-it-goes-wrong.md
source_hash: c4c07a3f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phương pháp mà bạn chưa bao giờ thấy thất bại là một phương pháp bạn chưa hiểu. Vậy hãy lấy một trường hợp có đáp án chính xác, rồi vặn nhiễu loạn lên cho đến khi phương pháp hỏng.

## Nhỏ so với cái gì? {#sec:nud-small}

::: example ex:nud-exact-against-series (Hai mức, chính xác và theo từng bậc)
*Hai mức cách nhau 4 đơn vị, và độ ghép là 1. Bậc hai tốt đến đâu, và số hạng tiếp theo có giúp gì không?*

*Chính xác.* Mức dưới xuống $\sqrt{2^2 + 1^2} - 2 = 0{,}2361$.

*Bậc hai.* $b^2/D = \tfrac14 = 0{,}2500$. Như thế là thừa 6 phần trăm.

*Bậc bốn.* Căn có số hạng tiếp theo, $-b^4/D^3 = -\tfrac1{64}$. (Ở đây bậc ba bằng 0.) Tổng là 0,2344, và sai số đã giảm xuống 0,7 phần trăm.

*Bây giờ với độ ghép 3.* Chính xác: 1,606. Bậc hai: 2,250. Thêm bậc bốn: 0,984. Thêm bậc sáu: 2,41. Mỗi số hạng làm nó tệ thêm.
:::

::: figure fig:nud-exact-series {fig=q1-09-exact-and-series width=1}
Độ dời của mức dưới trong hai mức theo độ ghép, với khoảng chênh 4. Đến độ ghép 1, đường của mọi bậc chạy sát nhau. Vượt quá độ ghép 2, các bậc cao rời khỏi đường cong chính xác, có bậc đi lên và có bậc đi xuống.
:::

Ranh giới ở đâu? Hãy nhìn căn $\sqrt{1 + 4b^2/D^2}$. Chuỗi của $\sqrt{1 + x}$ chỉ ổn định khi $x$ nằm giữa −1 và 1. Vậy độ ghép phải nhỏ hơn một nửa khoảng chênh, $\lvert b\rvert < D/2$. Trong @fig:nud-exact-series, đó là độ ghép 2. Phương pháp không hỏi các *mức* lớn bao nhiêu. Bạn có thể cộng 1000 vào cả hai mức mà không có gì thay đổi. Một nhiễu loạn 0,1 eV thì bé tí với mức thứ nhất của hydrogen, và lớn với hai trạng thái của một phân tử cách nhau 0,05 eV.

::: proposition prop:nud-small (Nhỏ so với khoảng chênh) {lean="none: một quy tắc về cách dùng một phương pháp; trường hợp hai mức là một phát biểu về chuỗi của một căn"}
Hai bậc đầu là tốt khi mỗi độ ghép nhỏ so với khoảng cách giữa hai mức mà nó nối, $\lvert H'_{j0}\rvert \ll \lvert E_j - E_0\rvert$. Bản thân các mức lớn bao nhiêu thì không quan trọng.
:::

Có một phép thử nhanh để bỏ túi. Hãy tính phần góp $H'_{j0}/(E_j - E_0)$ của láng giềng lớn nhất. Với phần góp 0,03, như ở hộp nghiêng, bậc hai đúng đến một phần mười của một phần trăm. Với 0,25, như trong ví dụ, nó lệch 6 phần trăm. Với 1, nó là một phỏng đoán không có giá trị gì.

::: figure fig:nud-check-use {fig=q1-09-check-can-i-use-it width=1}
Cho câu 1 của phần tự kiểm tra. Bốn trường hợp, mỗi trường hợp có một khoảng chênh và một độ ghép.
:::

## Một chuỗi trở nên xấu {#sec:nud-turns-bad}

Nếu nhiễu loạn nhỏ thì thêm bậc có luôn đưa bạn đến gần hơn không? Với hydrogen trong trường, người ta biết các bậc dưới dạng phân số. Tính bằng hartree, và với $F$ theo đơn vị của trường trong nguyên tử, chúng bắt đầu như sau
$$ E = -\tfrac12 - \tfrac94F^2 - \tfrac{3555}{64}F^4 - \tfrac{2512779}{512}F^6 - \cdots $$ {#eq:nud-long-series}

Hãy nhìn các con số: 2,25; 55,5; 4908, và số tiếp theo là 794 000. Chúng tăng nhanh hơn mọi luỹ thừa. Một $F$ nhỏ kìm chúng lại được một lúc, rồi chúng thắng.

::: figure fig:nud-turns-bad {fig=q1-09-series-that-turns-bad width=0.95}
Độ lớn của các số hạng trong @eq:nud-long-series với hai trường. Ở $F = 0{,}05$, các số hạng giảm cho đến số hạng thứ sáu rồi tăng. Ở $F = 0{,}03$, chúng giảm cho đến số hạng thứ mười một. Không trường nào nhỏ đến mức chúng giảm mãi.
:::

Ở $F = 0{,}05$, các số hạng là 0,0056; 0,00035; 0,000077; 0,000031; 0,000019 và 0,000016. Rồi chúng lại tăng: 0,000018; 0,000027; 0,000048. Vậy chuỗi tốt lên cho đến số hạng thứ sáu, và từ đó mỗi số hạng thêm vào làm hỏng tổng. Một chuỗi như thế vẫn có ích. Bạn dừng ở số hạng nhỏ nhất, và số hạng ấy cho bạn biết sai số lớn chừng nào. Với trường của @ex:nud-how-small, số hạng đầu tiên đúng đến tám chữ số.

Có phải đó chỉ là chuyện không may của vài hệ số? Không. Nó nói sự thật về nguyên tử. Hãy đi thật xa proton, về phía mà trường hạ năng lượng. Đến một khoảng cách nào đó, electron ở đấy có ít năng lượng hơn trong nguyên tử. Với $10^7$ V/m, đó là ở cách chừng 1,4 µm. Vậy một nguyên tử trong *bất kì* trường nào, dù yếu đến đâu, không bền mãi mãi. Trong một trường yếu, thời gian cho đến khi nó mất electron dài đến mức không ai sẽ thấy điều đó. Nhưng mức không còn là một mức theo nghĩa chặt nữa, và một chuỗi gồm các luỹ thừa đơn giản không thể nói với bạn điều này. Nó nói theo cách của nó: nó không bao giờ ổn định.

## Một trường hợp tốt: họ của helium {#sec:nud-helium-ions}

Chương 8 có hai electron ở một hạt nhân. Nếu không có lực đẩy giữa chúng, mỗi electron có $-Z^2/2$, và cả hai cùng nhau có $-Z^2$ hartree. Hãy lấy lực đẩy làm nhiễu loạn. Bậc một là trung bình của nó trong trạng thái chưa bị nhiễu loạn, và Chương 8 đã tính rồi: $\tfrac58Z$.

Với helium, lực đẩy không phải là chuyện nhỏ. Năng lượng đẩy thêm 1,25 hartree vào −4. Trong họ này có thành viên nào mà nó *nhỏ* không? Lực hút của hạt nhân tăng theo $Z^2$ và lực đẩy tăng theo $Z$. Vậy khi điện tích lớn, lực đẩy ngày càng ít đáng kể. Mọi thành viên của họ có chung một chuỗi,
$$ \frac{E}{E_\mathrm{h}} = -Z^2 + \tfrac58Z - \qty{0.1577}{} + \frac{\qty{0.0087}{}}{Z} + \cdots $$ {#eq:nud-family}
Con số thứ ba là bậc hai. Nó không phụ thuộc vào $Z$, vì bình phương của độ ghép và khoảng chênh đều tăng theo $Z^2$. Muốn tìm nó phải có một tổng dài. Chúng tôi đã tính nó với 50 hàm.

::: example ex:nud-ions-of-helium (Ba số hạng và một cây bút chì)
*Cần bao nhiêu năng lượng để lấy electron thứ nhất ra khỏi helium, và ra khỏi các ion Li⁺ và Be²⁺?*

*Sau khi mất,* còn lại một electron, với $-Z^2/2$. Vậy năng lượng ion hoá là
$$ E_\mathrm{i} = \tfrac12Z^2 - \tfrac58Z + \qty{0.1577}{}. $$

*Helium, $Z = 2$.* $2 - 1{,}25 + 0{,}1577 = 0{,}9077$ hartree, hay 24,70 eV. Đo được: 24,59 eV.

*Li⁺, $Z = 3$.* $4{,}5 - 1{,}875 + 0{,}1577 = 2{,}7827$ hartree, hay 75,72 eV. Theo cơ sở dữ liệu: 75,64 eV.

*Be²⁺, $Z = 4$.* $8 - 2{,}5 + 0{,}1577 = 5{,}6577$ hartree, hay 153,95 eV. Theo cơ sở dữ liệu: 153,90 eV.
:::

Ba số hạng, và sai số là nửa phần trăm với helium và 0,04 phần trăm với Be²⁺. Thêm số hạng thứ tư, helium ra 24,58 eV. @fig:nud-ions cho thấy con đường đi qua các bậc.

::: figure fig:nud-ions {fig=q1-09-helium-ions-again width=1}
Sai số của năng lượng ion hoá tính bằng phần trăm sau không bậc nào, sau một bậc và sau hai bậc, với helium và bốn ion trong họ của nó. Khi không có bậc nào thì hoàn toàn không có lực đẩy. Điện tích hạt nhân càng lớn, chuỗi càng nhanh đến đích.
:::

| Ion | Không có lực đẩy | Bậc một | Bậc hai | Bậc ba | Cơ sở dữ liệu |
| ---------- | -------- | -------- | -------- | -------- | -------- |
| He | 54,42 | 20,41 | 24,70 | 24,58 | 24,587 |
| Li⁺ | 122,45 | 71,43 | 75,72 | 75,64 | 75,640 |
| Be²⁺ | 217,69 | 149,66 | 153,95 | 153,89 | 153,896 |
| B³⁺ | 340,14 | 255,11 | 259,40 | 259,35 | 259,374 |
| C⁴⁺ | 489,81 | 387,76 | 392,05 | 392,01 | 392,091 |

Mọi con số tính bằng eV. Cột cuối lấy từ Cơ sở dữ liệu phổ nguyên tử [@kramida2024]. Chỉ giá trị của helium được đo trực tiếp. Với các ion, chính cơ sở dữ liệu cũng lấy lí thuyết tốt nhất hiện có, và nó nói điều đó bằng dấu ngoặc quanh con số. Với B³⁺ và C⁴⁺, cột cuối của chuỗi thấp hơn một chút. Lí do không nằm ở chuỗi. Đó là thuyết tương đối, cái tăng nhanh theo điện tích hạt nhân và không có trong phương trình của ta.

Còn ở đầu kia, $Z = 1$? Đó là ion H⁻, một proton với hai electron. Bậc một cho $-1 + 0{,}625 = -0{,}375$ hartree. Con số ấy *cao hơn* −0,5, năng lượng của một nguyên tử hydrogen và một electron tự do. Theo phỏng đoán này, H⁻ rã ra. H⁻ thật thì giữ được electron thứ hai, dù yếu. Ở đây lực đẩy không nhỏ so với cái gì cả, và bậc một trả lời sai ngay cả câu hỏi vật này có tồn tại hay không.

::: check chk:nud-wrong
1. Trong @fig:nud-check-use có bốn trường hợp. Ở trường hợp nào thì bậc hai tốt đến vài phần trăm? Ở trường hợp nào thì bạn dùng ma trận thay cho nó?
2. Một chuỗi có các số hạng 0,1; 0,02; 0,008; 0,006; 0,011 và 0,03. Bạn dừng ở đâu, và sai số lớn chừng nào?
3. Vì sao chuỗi của @eq:nud-family với C⁴⁺ tốt hơn với helium?
4. Một đồng nghiệp cộng bậc bốn vào một kết quả bậc hai và hoảng lên, vì năng lượng thay đổi nhiều bằng ở bậc hai. Bạn nói gì với anh ấy?
:::
