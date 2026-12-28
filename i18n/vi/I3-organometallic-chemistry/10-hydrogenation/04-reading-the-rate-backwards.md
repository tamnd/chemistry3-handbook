---
title: Đọc ngược một tốc độ
source: content/I3-organometallic-chemistry/10-hydrogenation/04-reading-the-rate-backwards.md
source_hash: c19043c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến đường cong ở đầu chương. Chúng ta sẽ suy ra nó, và chỉ mất bốn dòng. Rồi ta lật nó lại và dùng nó làm nhân chứng.

## Một dạng chờ, một dạng làm việc {#sec:hyg-waits-works}

::: law law:hyg-rate-with-phosphine (Tốc độ khi một phần phải rời đi) {evidence=lab:hyg-more-is-less lean="none: một kết quả cho một mô hình, cách suy ra nằm trong bài"}
Cho một phức W đứng chờ cùng một phosphine P, và gọi A là phần còn lại khi P đã đi. Hai dạng biến đổi nhanh qua lại, với $K = [\mathrm{A}][\mathrm{P}]/[\mathrm{W}]$. Chỉ A tạo ra sản phẩm, với hằng số tốc độ $k$. Khi ấy

$$\text{tốc độ} = \frac{k\,[\mathrm{Rh}]}{1 + [\mathrm{P}]/K}$$ {#eq:hyg-rate}

trong đó $[\mathrm{Rh}]$ là toàn bộ rhodium trong bình và $[\mathrm{P}]$ là phosphine tự do.

*Nó dừng ở đâu.* Định luật này cần một trao đổi nhanh, chỉ hai dạng ấy, và một phosphine rời đi. Một đôi gồm hai kim loại ở bên đường làm nó thay đổi.
:::

::: derivation der:hyg-rate-with-phosphine (Ai có phosphine, và ai không có) {lean="none: cả bốn dòng được viết ra đầy đủ"}
Toàn bộ rhodium ở một trong hai dạng:
$$[\mathrm{Rh}] = [\mathrm{W}] + [\mathrm{A}].$$

Trao đổi nhanh buộc hai dạng với nhau, nên $[\mathrm{W}] = [\mathrm{A}][\mathrm{P}]/K$. Đặt vào:
$$[\mathrm{Rh}] = [\mathrm{A}]\left(1 + \frac{[\mathrm{P}]}{K}\right).$$

Vậy phần có thể làm việc là
$$\frac{[\mathrm{A}]}{[\mathrm{Rh}]} = \frac{1}{1 + [\mathrm{P}]/K}.$$

Chỉ A tạo ra sản phẩm, và nó làm việc ấy với tốc độ $k[\mathrm{A}]$. Đó là @eq:hyg-rate.
:::

Hãy đọc định luật ở hai đầu của nó (@sec:nev-two-ends). Cho phosphine tự do thấp hơn $K$ rất nhiều. Khi ấy dấu ngoặc bằng 1, mọi kim loại đều làm việc, và thêm một chút phosphine không thay đổi gì. Cho nó cao hơn $K$ rất nhiều. Khi ấy số 1 không còn đáng kể, và

$$\text{tốc độ} \approx \frac{k\,K\,[\mathrm{Rh}]}{[\mathrm{P}]}.$$

Phosphine gấp đôi, tốc độ còn một nửa. Số mũ của $[\mathrm{P}]$ là −1. Đó là **bậc âm một**, và bây giờ bạn biết nó nói gì: trước giai đoạn chậm, *một phosphine phải đi*.

::: figure fig:hyg-slide {fig=i3-10-more-phosphine-less-speed width=1 interactive=more-phosphine-less-speed}
Bên trái là tốc độ, bên phải là phần kim loại đứng chờ và phần làm việc. Trong hình chuyển động, bạn thêm phosphine. Tính từ @eq:hyg-rate.
:::

Người ta có thấy đường cong ở đầu chương trong một cái bình thật không? Việc thêm phosphine làm chậm phản ứng này thì đã biết. Nhưng một đường cong thật có thể *đi lên* trước đã. Một lượng rất nhỏ phosphine tự do giữ cho hai nguyên tử rhodium không khép lại thành một đôi, và điều đó giúp ích [@orocarmona2007]. Chúng tôi không tìm thấy một đường cong đo được nào mà chúng tôi được phép in. Vì vậy lần nào chúng tôi cũng nói "tính ra".

## Câu trả lời cho dự đoán của bạn {#sec:hyg-prediction}

::: example ex:hyg-one-in-ten-thousand (Một trong mười nghìn)
*Câu hỏi.* Trong 10 000 nguyên tử rhodium, 9999 nguyên tử có ba phosphine, và mỗi nguyên tử ấy lấy hydrogen với tốc độ 1. Một nguyên tử có hai phosphine, và nó lấy hydrogen với tốc độ 10 000. Bên nào làm được nhiều hơn?

*Đếm.* Số đông làm được $9999 \times 1 \approx 10\,000$. Nguyên tử kia làm được $1 \times 10\,000 = 10\,000$. Hoà!

*Bây giờ thêm phosphine,* cho đến khi phosphine tự do nhiều gấp đôi. Phần của dạng hiếm giảm còn một nửa, vì phần ấy nhỏ hơn 1 rất nhiều. Giờ nó làm được 5000. Số đông vẫn làm được 10 000. Tổng đi từ 20 000 xuống 15 000.

*Nhìn lại.* Có hai điều đáng giữ lại. Một dạng chỉ chiếm một trong mười nghìn, không phổ thông thường nào cho thấy, có thể gánh một nửa công việc. Và khi có nhiều phosphine, chỉ còn lại con đường chậm. Khi ấy đường cong không đi về không. Nó nằm ngang dần.
:::

Bạn đã viết gì cho câu hỏi thứ ba? Một cái máy cần một phần trăm mới thấy sẽ nhìn thấy 9999 nguyên tử nhàn rỗi và báo cáo: "Chất xúc tác của bạn đây."

::: example ex:hyg-ten-thousand-times (Mười nghìn lần, tính bằng năng lượng)
*Câu hỏi.* Bức vách của phức có hai phosphine thấp hơn bao nhiêu, nếu ở 25 °C phức ấy nhanh gấp mười nghìn lần?

*Tính.* Một thừa số $f$ về tốc độ là một hiệu $RT \ln f$ về độ cao (@sec:pas-same-height). Vậy
$$2.479 \times \ln 10^4 = 2.479 \times 9.21 = 22.8\ \mathrm{kJ/mol}.$$

*Còn cái giá?* Chỉ chiếm một trong mười nghìn nghĩa là dạng hiếm đứng cao hơn dạng thường gặp 22,8 kJ/mol, ở lượng phosphine tự do này. Dạng hiếm được lợi ở con đèo đúng bằng số nó đã trả ở cánh cửa. Đó là trận hoà, nhìn dưới dạng một bản đồ.

*Nhìn lại.* Mỗi thừa số mười là 5,7 kJ/mol ở 25 °C. Đó là một con số đáng học thuộc lòng.
:::

## Kéo thẳng đường cong {#sec:hyg-straight}

Một đường cong đi xuống thì khó đánh giá bằng mắt. Hãy lật ngược @eq:hyg-rate:

$$\frac{1}{\text{tốc độ}} = \frac{1}{k[\mathrm{Rh}]} + \frac{[\mathrm{P}]}{k K [\mathrm{Rh}]}$$ {#eq:hyg-straight}

Bây giờ nó là một đường thẳng theo $[\mathrm{P}]$. Ở chỗ đường thẳng gặp trục đứng, không có phosphine tự do, và mọi kim loại đều làm việc. Độ dốc chia cho giá trị ấy là $1/K$.

::: figure fig:hyg-straight {fig=i3-10-straight-in-another-way width=1}
Cũng đường cong ấy, và một chia cho tốc độ. Các chấm được tính ra với những sai số nhỏ. Đường thẳng đi tiếp sang trái và gặp trục ở $-K$.
:::

Hãy nhìn chỗ đường thẳng gặp trục. Nếu hầu hết kim loại đứng chờ, giá trị này bé xíu so với các giá trị khác, và một sai số nhỏ của các điểm làm nó không chắc chắn. Khi ấy bạn biết rõ $kK$, còn riêng $k$ hay riêng $K$ thì không. Đó là một kết quả thật thà: "một phosphine rời đi, và hằng số cánh cửa của nó nhỏ hơn chừng này chừng này."

## Bậc nói gì, trong một câu {#sec:hyg-one-sentence}

Đằng sau tất cả những điều này là một quy tắc, và nó đúng cả ở rất xa hydrogen.

> Các bậc cho biết cái gì phải đến với dạng *đang chờ*, và cái gì phải rời nó, cho đến khi tới được con đèo cao nhất.

- Bậc 1 theo một chất: một phần tử của chất ấy phải đến.
- Bậc −1: một phần tử của nó phải rời đi.
- Bậc 0: nó không quan trọng. Hoặc dạng đang chờ *đã có nó rồi*, hoặc nó chỉ đến *sau* con đèo.

Vậy hãy lấy hai bình có cùng một bánh xe. Ở bình một, $\ce{RhClL3}$ đứng chờ, và hydrogen cộng vào chậm. Đường từ đó đến con đèo là: L đi, $\ce{H2}$ đến. Các bậc là −1 theo phosphine, 1 theo hydrogen, 0 theo alkene. Ở bình hai, $\ce{RhH2ClL3}$ đứng chờ, và giai đoạn chậm là lúc hydrogen bước sang alkene. Đường ấy là: L đi, S đến. Các bậc là −1 theo phosphine, *0 theo hydrogen*, 1 theo alkene. Bánh xe thì vẫn thế, còn định luật thì khác.

Theo những gì người ta biết, phức đỏ với cyclohexene và đủ hydrogen là bình hai [@orocarmona2007; @watsonhydrogenation2013]. Nếu ở đó bạn tăng gấp đôi áp suất hydrogen, hầu như không có gì thay đổi. Ai đọc vội sẽ nói: "Vậy hydrogen chẳng liên quan gì."

::: figure fig:hyg-tests {fig=i3-10-three-tests-one-step width=1}
Các phép thử, kết quả, và điều được phép kết luận. Cột cuối là cột nên đọc hai lần.
:::

## Một đường thẳng của các phosphine {#sec:hyg-line-of-phosphines}

::: example ex:hyg-slope-of-the-phosphines (Nhiều electron hơn, nhanh hơn)
Hãy đặt một nhóm lên mỗi vòng trong ba vòng của phosphine, ở phía đối diện với phosphorus. Tốc độ tương đối với cyclohexene là 1,8 khi nhóm ấy là chlorine, 41 với hydrogen, 86 với $\ce{CH3}$ và 100 với $\ce{OCH3}$ [@orocarmona2007]. Các hằng số $\sigma$ của những nhóm ấy là 0,23; 0; −0,17 và −0,27 (@eq:ham-equation). Độ dốc bằng bao nhiêu?

*Logarit.* 0,26; 1,61; 1,93; 2,00.

*Đường thẳng tốt nhất* qua bốn điểm có độ dốc $\rho = -3{,}5$. Mỗi phosphine có ba vòng, nên mỗi vòng là −1,2.

*Nó nghĩa là gì.* Dấu âm: các nhóm đẩy electron làm phản ứng nhanh hơn (@sec:ham-read-the-slope). Kim loại phải giàu.

*Nhìn lại.* Bốn điểm, và một đường thẳng lệch khỏi chúng đến một thừa số hai: đó là một xu hướng chứ không phải một định luật. Và nó có điểm dừng. Những phosphine có nhóm $\ce{C2H5}$ còn đẩy mạnh hơn, vậy mà các phức của chúng hầu như không làm việc [@orocarmona2007]. Một phosphine bám quá chặt thì không rời đi. Chúng tôi nói đó là lí do có vẻ đúng. Bốn điểm này không thể cho thấy nó.
:::

::: figure fig:hyg-phosphines {fig=i3-10-line-of-the-phosphines width=1}
Logarit của tốc độ tương đối theo hằng số của nhóm. Đường kẻ là đường thẳng tốt nhất qua bốn điểm.
:::

## Ít nhóm hơn thì đi trước {#sec:hyg-fewer-groups}

Còn alkene thì sao? Trong một bảng, các hằng số tốc độ ở 25 °C, tất cả cùng một đơn vị, là 32 cho cyclohexene, 30 cho một alkene có một nhóm, 27 khi có hai nhóm ở cùng một đầu, 10 cho dạng *cis*, 2 cho dạng *trans* và 0,6 cho một vòng có ba nhóm. Một alkene có bốn nhóm thì hoàn toàn không phản ứng [@watsonhydrogenation2013].

::: figure fig:hyg-alkenes {fig=i3-10-alkenes-in-order width=1}
Hằng số tốc độ của sáu loại alkene với phức đỏ, trên một cái thang mà mỗi bậc là một thừa số mười. R là một mạch nguyên tử carbon.
:::

Từ đầu đến cuối là một thừa số 50, tức là 9,9 kJ/mol. Cyclohexene có hai nhóm mà vẫn đứng đầu. Trong một vòng, hai nhóm bị buộc ra phía sau, và chúng tôi coi đó là lí do có vẻ đúng. Những alkene chậm có gì chung? Chỗ, hay đúng hơn là sự thiếu chỗ. Alkene phải nằm xuống giữa hai phosphine to, và nhóm nào trên nó cũng làm vướng. Nhà hoá học có thể dùng điều này. Nếu một phân tử có hai liên kết đôi, một có ít nhóm và một có nhiều, thì hydrogen đến với liên kết thứ nhất, còn liên kết thứ hai ở lại.

Nhưng đừng nói "càng nhỏ càng nhanh". Ethene không có nhóm nào cả, và nó chậm [@watsonhydrogenation2013]. Nó bám vào $\ce{RhClL2}$ chắc đến mức hydrogen không còn chỗ. Phức với ethene là một vị khách ở bên đường. Đây là lần thứ ba bạn thấy cùng một điều: thứ gì giữ quá chặt thì đứng chờ.

::: figure fig:hyg-styrene {fig=i3-10-styrene-has-a-second-road width=1}
Một trường hợp mà một bánh xe là không đủ. Với styrene, alkene có nhóm là một vòng benzene, người ta đã tìm thấy một con đường thứ hai cần đến hai phân tử styrene trên kim loại [@orocarmona2007].
:::

::: check chk:hyg-order-of-minus-one
@fig:hyg-check-order có ba đường cong của tốc độ theo một thứ được thêm vào.

1. Đường nào là bậc âm một? Hãy nhìn các con số chứ đừng nhìn hình dạng.
2. Đường cong nào nói rằng có thứ gì đó phải đến?
3. Đường nào nói rằng dạng đang chờ đã có nó rồi?

::: figure fig:hyg-check-order {fig=i3-10-check-order-of-minus-one width=1}
Ba lần tốc độ, cho một, hai và bốn phần của ba thứ khác nhau.
:::
:::
