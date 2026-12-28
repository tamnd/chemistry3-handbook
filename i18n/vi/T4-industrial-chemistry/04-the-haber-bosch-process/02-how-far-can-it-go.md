---
title: Nó đi được bao xa?
source: content/T4-industrial-chemistry/04-the-haber-bosch-process/02-how-far-can-it-go.md
source_hash: 2514b416
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tạm quên chất xúc tác, và quên cả thời gian. Hãy nghĩ đến thứ khí nằm trong một cái hộp chắc chắn, đã yên lâu đến mức không còn gì thay đổi nữa. Bao nhiêu trong đó là ammonia? Để trả lời thì không cần nhà máy, cũng không cần cái hộp. Chỉ cần một định luật và một bảng số.

## Nhiều nhất là bao nhiêu {#sec:hab-how-far}

::: law law:hab-equilibrium (Ammonia khi cân bằng) {lean="none: định luật tác dụng khối lượng cho khí lí tưởng, viết theo các phần"}
Trong một thứ khí đã yên, các phần $y$ của nitơ, hydrogen và ammonia khớp với nhiệt độ và với áp suất toàn phần $p$:
$$ K = \frac{y_{\mathrm{NH_3}}}{y_{\mathrm{N_2}}^{1/2}\; y_{\mathrm{H_2}}^{3/2}} \cdot \frac{p^\circ}{p} , \qquad p^\circ = \qty{1}{bar} . $$ {#eq:hab-law}
$K$ thuộc về phương trình cho *một* mol ammonia, @eq:hab-synthesis. Các chất khí được coi là lí tưởng.
:::

Hãy nhìn thừa số cuối cùng. $K$ không thay đổi khi bạn nén. Vậy nếu $p$ lớn lên thì phân số thứ nhất cũng phải lớn lên, và thế nghĩa là nhiều ammonia hơn. *Áp suất giúp ammonia.* Ở @sec:rfm-left nó làm hại reforming, vì ở đó số phân tử tăng lên. Ở đây số phân tử giảm đi.

Một lời dặn về $K$. Nhiều sách viết $\ce{N2 + 3 H2 <=> 2 NH3}$, với hai mol. Hằng số của họ là bình phương của hằng số chúng ta. Không bên nào sai. Nhưng một hằng số không kèm phương trình thì chỉ là nửa con số (@sec:far-cold-far).

Ba phần chưa biết là thừa mất hai. Nhà máy lấy ba phần hydrogen và một phần nitơ, và điều này giúp ta.

::: derivation der:hab-one-unknown (Một ẩn số là đủ)
Gọi phần của ammonia là $y$. Chỗ còn lại, $1-y$, vẫn là một phần nitơ và ba phần hydrogen, vì phản ứng lấy chúng đúng theo tỉ lệ này. Vậy
$$ y_{\mathrm{N_2}} = \tfrac14 (1-y) , \qquad y_{\mathrm{H_2}} = \tfrac34 (1-y) . $$
Đặt cả hai vào @eq:hab-law. Mẫu số thành
$$ \left(\tfrac14\right)^{1/2} \left(\tfrac34\right)^{3/2} (1-y)^2 = \frac{\sqrt{27}}{16}\,(1-y)^2 , $$
vì $\tfrac12 \times \tfrac34 \times \tfrac12\sqrt3 = \tfrac{3}{16}\sqrt 3$. Đưa các thừa số sang vế kia:
$$ \frac{y}{(1-y)^2} = c , \qquad c = \qty{0.3248}{}\,K\,\frac{p}{p^\circ} . $$ {#eq:hab-share}
Đây là một phương trình bậc hai, và chỉ một trong hai nghiệm của nó nằm giữa 0 và 1:
$$ y = \frac{2c + 1 - \sqrt{4c + 1}}{2c} . $$ {#eq:hab-share-solved}
:::

Nhiệt độ và áp suất đứng chung trong một con số $c$. Khi $K$ giảm còn một phần mười thì áp suất gấp mười lần đem lại đúng lượng ammonia cũ. Toàn bộ cuộc mặc cả trong ý tưởng của Haber là ở đó.

Bây giờ đến $K$. Bạn đã biết một cách đi từ hai con số trong bảng. Ở đây cách ấy tốt đến đâu?

::: example ex:hab-one-point (Một điểm của đường cong) {assume="constant-Cp"}
*Câu hỏi.* Ở 400 °C và 100 atm thì có thể có bao nhiêu ammonia?
$$ \ce{1/2 N2(g) + 3/2 H2(g) <=> NH3(g)} $$

*Cách thô.* Coi $\Delta H^\circ = -46{\,}110$ J/mol và $\Delta S^\circ = -99{,}4$ J/(K mol) là cố định. Ở $T = 673{,}15$ K
<!-- chb:allow N006 the rough way with fixed heat and entropy, the better way follows below -->
$$ \ln K = \frac{\qty{46110}{}}{\qty{8.314}{} \times \qty{673.15}{}} - \frac{\qty{99.4}{}}{\qty{8.314}{}} = \qty{8.24}{} - \qty{11.96}{} = -\qty{3.72}{} , \qquad K = \qty{0.024}{} . $$

*Một cách tốt hơn.* Ammonia nhận ít nhiệt hơn các chất khí làm ra nó: $\Delta C_p^\circ = -22{,}7$ J/(K mol) [@wagman1968]. Chỗ uốn cong của @eq:rfm-bend thêm vào
$$ \frac{-\qty{22.7}{}}{\qty{8.314}{}}\left(\ln\frac{\qty{673.15}{}}{\qty{298.15}{}} - 1 + \frac{\qty{298.15}{}}{\qty{673.15}{}}\right) = -\qty{2.73}{} \times \qty{0.257}{} = -\qty{0.70}{} . $$
<!-- chb:allow N006 from the rounded entropy -99.4; the table gives -99.38 -->
Vậy $\ln K = -4{,}42$ và $K = 0{,}0121$. Đó là *một nửa* của con số thô.

*Phần của ammonia.* 100 atm là 101,3 bar, và $c = 0{,}3248 \times 0{,}0121 \times 101{,}3 = 0{,}398$. Với @eq:hab-share-solved
$$ y = \frac{\qty{1.796}{} - \sqrt{\qty{2.592}{}}}{\qty{0.796}{}} = \qty{0.233}{} . $$
Vậy là 23,3 phần trăm. Với $K$ thô thì sẽ là 34,5.

*Nhìn lại.* Đặt 0,233 trở lại vào vế trái: $0{,}233/0{,}767^2 = 0{,}396$. Khớp. Trong chương này, mọi đường cong cân bằng đều dùng cách tốt hơn, với $\Delta C_p^\circ$ cố định.
:::

::: figure fig:hab-against-temperature {fig=t4-04-ammonia-against-temperature width=1 interactive=hab-move-the-pressure}
Các đường cong là tính ra, còn các chấm được đo năm 1923. Trong bản chuyển động, bạn đặt nhiệt độ và áp suất rồi đọc phần của ammonia.
:::

@fig:hab-against-temperature cho thấy kết quả. Đường nào cũng giảm về bên phải: *nóng thì ít ammonia hơn, ở mọi áp suất.* Và áp suất nào cao hơn thì đường của nó cũng cao hơn. Nếu chỉ nhìn bức hình này, bạn sẽ xây một nhà máy lạnh với áp suất cao.

## Bảng số năm 1923 {#sec:hab-table-1923}

Điều này có đúng không? Đã có người kiểm tra. Năm 1923, Larson và Dodge dẫn khí qua một chất xúc tác, mỗi lúc một chậm, cho đến khi phần ammonia không thay đổi nữa. Rồi họ đi từ phía bên kia, lúc đầu có quá nhiều ammonia. Chỗ hai con đường gặp nhau chính là cân bằng [@larson1923].

| Ở 400 °C | 10 atm | 30 atm | 50 atm | 100 atm |
| --- | ---: | ---: | ---: | ---: |
| đo được, phần trăm | 3,85 | 10,09 | 15,11 | 24,91 |
| tính ra, phần trăm | 3,68 | 9,71 | 14,51 | 23,34 |
| đo được chia cho tính ra | 1,05 | 1,04 | 1,04 | 1,07 |

Từ ba con số cho 25 °C, bạn đã đi đến 400 °C và 100 atm, và chỉ lệch 4 đến 7 phần trăm của giá trị. Đó là một thắng lợi. Nhưng cả bốn số đo đều *cao hơn* số tính ra, và trong @fig:hab-against-temperature, chấm nào từ 375 °C trở đi cũng nằm cao hơn đường của nó. (Hai chấm ở 10 atm ngoài cùng bên trái, ở 325 và 350 °C, nằm dưới đường chỉ một sợi tóc.) Một sai lệch lúc nào cũng nghiêng về một phía thì không phải là xui. Nó có lí do, và lí do ấy đáng đi tìm.

::: figure fig:hab-ideal-and-measured {fig=t4-04-ideal-and-measured width=1}
Phần đo được chia cho phần tính ra. Nếu phép tính hoàn hảo thì mọi chấm đều nằm trên vạch thấp nhất.
:::

@fig:hab-ideal-and-measured cho thấy hai điều cùng lúc. Các đường nóng hơn nằm cao hơn, và đã như vậy ngay từ 10 atm, nơi khí vẫn gần như lí tưởng. Vậy phần sai lệch này nằm ở $K$. Ta đã coi $\Delta C_p^\circ$ là cố định, mà nó không cố định. Khi một chương trình đi theo các nhiệt dung lên đến 500 °C [@nistheats2026], phần này gần như biến mất. Ở 10 atm nó còn đi quá đà một chút, 4,06 phần trăm thay cho 3,85. Chỉ cần nhiệt của ammonia sai 0,4 kJ là đủ gây ra điều đó, và các bảng nhiệt cũng không tốt hơn thế (@sec:sqz-turned).

Và mọi đường đều đi lên về bên phải, mạnh nhất là khi đến gần 100 atm. Áp suất có liên quan đến một điều không có trong định luật của ta.

## Một đám đông {#sec:hab-crowd}

Ta đã bỏ quên điều gì? Ta đã nói "lí tưởng". Trong khí lí tưởng, phân tử không có kích thước và không cảm thấy các phân tử khác. Ở 1 bar thì gần đúng như vậy. Ở 200 bar, trong cùng căn phòng ấy có số phân tử gấp hai trăm lần.

::: figure fig:hab-crowd {fig=t4-04-molecules-in-a-crowd width=1}
Cùng một cái hộp ở áp suất thấp và ở áp suất cao. Các đường chấm là lực kéo giữa những phân tử cạnh nhau, chỉ vẽ phỏng.
:::

Khi ấy có hai điều đáng kể (@fig:hab-crowd). Phân tử cần chỗ, và chúng vướng nhau. Và chúng kéo nhau lại (@mod:gas-van-der-waals). Hydrogen và nitơ chỉ kéo yếu, nên với chúng đám đông chủ yếu là phiền. Ammonia kéo mạnh, và điều đó bù lại việc thiếu chỗ. Vì vậy trong đám đông, ammonia đứng vững hơn định luật của ta tưởng, và có nhiều ammonia hơn.

Tập P3 biến điều này thành một con số cho mỗi chất khí, rồi dùng nó sửa lại định luật (@sec:sqz-phi-three). Ở 450 °C và 100 atm, phép sửa nâng phần của ammonia thêm khoảng 4 phần trăm giá trị của nó. Trong một nhà máy với 300 bar thì nhiều hơn, và kĩ sư phải tính nó. Với chúng ta, định luật đơn giản là đủ tốt. Chúng ta muốn thấy *vì sao* nhà máy trông như thế, và các cạnh của bức tranh thì không đổi chỗ.

::: figure fig:hab-check-point {fig=t4-04-check-read-a-point width=1}
Cho @chk:hab-how-far. Ba nhiệt độ: 400, 450 và 500 °C. Đường nào là của nhiệt độ nào?
:::

::: check chk:hab-how-far
1. Ghi nhiệt độ cho từng đường trong @fig:hab-check-point. Ở 200 bar, đường giữa cho phép bao nhiêu ammonia?
2. Một thứ khí ở 300 °C và 20 bar và một thứ khác ở 450 °C và 200 bar có phần ammonia gần bằng nhau. Con số nào của @eq:hab-share giống nhau ở cả hai?
3. Ở 500 °C và 10 atm, người ta đo được 1,20 phần trăm, còn đường cong của chúng ta cho 1,07. Sai lệch này có phải do đám đông không? Làm sao bạn biết?
4. Một cuốn sách cho $K = 1{,}5 \times 10^{-4}$ ở 400 °C, còn chúng ta cho 0,0121. Cuốn sách dùng phương trình nào?
:::
