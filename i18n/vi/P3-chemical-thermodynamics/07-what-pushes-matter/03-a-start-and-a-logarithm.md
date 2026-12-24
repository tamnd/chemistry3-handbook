---
title: Một điểm xuất phát và một logarit
source: content/P3-chemical-thermodynamics/07-what-pushes-matter/03-a-start-and-a-logarithm.md
source_hash: e8e8638c
translator: agent:vi-2026-12
reviewed_by: ""
---

Định luật của phần trước cần hai con số để so sánh. Chúng từ đâu ra? Với một chất tinh khiết, $\mu$ là năng lượng Gibbs của một mol, và Chương 6 cho biết nó thay đổi thế nào theo áp suất. Vậy ta bắt đầu từ đó. Từ chất khí tinh khiết ta sang chất khí trong một hỗn hợp, rồi từ chất khí sang mọi thứ có thể bay hơi, dù chỉ một chút.

## Nén nó lại {#sec:pot-pressure}

Lấy một mol của một chất tinh khiết và giữ nhiệt độ cố định. Từ $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$ với $\mathrm{d}T = 0$ chỉ còn lại số hạng thứ hai, và với một mol nó là
$$ \mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p. $$ {#eq:pot-dmu-dp}
Thể tích là một độ dốc: nó cho biết $\mu$ tăng nhanh bao nhiêu khi bạn nén. Ở 25 °C, một mol nước lỏng có thể tích 18,07 cm³, nên thêm một bar thì thêm $\qty{18.07e-6}{m^3/mol} \times \qty{100000}{Pa} = \qty{1.8}{J/mol}$. Như thế gần như không có gì. Một chất khí ở 1 bar có thể tích lớn gấp 1370 lần, và $\mu$ của nó phản ứng mạnh gấp 1370 lần. Vì vậy với chất lỏng hay chất rắn, áp suất hầu như không quan trọng, còn với chất khí thì áp suất là điều chính.

Với chất khí, độ dốc thay đổi trong lúc bạn nén, vì thể tích co lại. @fig:pot-why-a-logarithm vẽ đường cong này, và mấy dòng tiếp theo tìm diện tích nằm dưới nó.

::: derivation der:pot-gas-potential (Thế hoá học của khí lí tưởng) {lean="none: diện tích dưới đường cong một phần p, từ phương trình khí lí tưởng"}
Một mol khí lí tưởng có thể tích $V_\mathrm{m} = RT/p$. Thay vào @eq:pot-dmu-dp:
$$ \mathrm{d}\mu = \frac{RT}{p}\,\mathrm{d}p. $$
Cộng tất cả các bước nhỏ từ áp suất đầu $p^\circ$ đến áp suất $p$. Nhiệt độ không đổi, nên $RT$ đưa ra ngoài. Diện tích dưới $1/p$ là một logarit (F1):
$$ \mu(p) - \mu(p^\circ) = RT\int_{p^\circ}^{p}\frac{\mathrm{d}p'}{p'} = RT\,(\ln p - \ln p^\circ) = RT\ln\frac{p}{p^\circ}. $$
Trong tích phân, áp suất có thêm dấu phẩy ở trên để khỏi lẫn với điểm cuối của đường đi. Bên trong logarit ở cuối là một số thuần tuý, vì đó là một áp suất chia cho một áp suất khác. Viết $\mu^\circ$ thay cho $\mu(p^\circ)$:
$$ \mu = \mu^\circ + RT\ln\frac{p}{p^\circ}. $$ {#eq:pot-gas}
:::

::: figure fig:pot-why-a-logarithm {fig=p3-07-why-a-logarithm width=1}
Thể tích của một mol khí lí tưởng ở 25 °C theo áp suất. Diện tích dưới đường cong là phần tăng của $\mu$. Từ 1 đến 2 bar và từ 2 đến 4 bar, hai diện tích bằng nhau, mỗi phần 1,72 kJ/mol: rộng gấp đôi, cao một nửa.
:::

Vậy logarit là một diện tích. Mỗi lần áp suất tăng gấp đôi thì phải trả như nhau. Áp suất tăng gấp mười lần thì phải trả $RT\ln 10 = \qty{5.71}{kJ/mol}$ ở 25 °C, dù bạn đi từ 0,001 đến 0,01 bar hay từ 1 đến 10 bar (@fig:pot-pressure-to-mu).

Phần đầu, $\mu^\circ$, là điểm xuất phát. Nó ứng với áp suất $p^\circ = \qty{100000}{Pa}$, tức là 1 bar, và phụ thuộc vào nhiệt độ và vào chất. Phần thứ hai thì mọi chất khí đều như nhau. Một chất khí không có giá trị tuyệt đối của $\mu$, như ta đã nói ở @sec:pot-plain-sum. Phương trình chỉ cho biết nó nằm trên hay dưới điểm xuất phát của chính nó bao xa. Dưới 1 bar thì logarit âm và $\mu$ nằm dưới điểm xuất phát. Khi áp suất tiến về không thì $\mu$ giảm mãi không dừng. Vì vậy một nơi trống không sẽ nhận vài phân tử của mọi thứ. Không có gì khô hoàn toàn, và cũng không có chân không nào hoàn hảo.

::: figure fig:pot-pressure-to-mu {fig=p3-07-pressure-to-mu width=1 interactive=pressure-to-mu}
Thế hoá học của một khí lí tưởng ở 25 °C. Bên trái, vẽ theo áp suất; bên phải, vẽ theo logarit của áp suất. Hai hình cho cùng những con số, và ở bên phải mỗi lần gấp mười là một bước 5,71 kJ/mol.
:::

## Một chất khí giữa những chất khí khác {#sec:pot-gas-in-mixture}

Không khí là một hỗn hợp. $\mu$ của oxygen trong đó là bao nhiêu? Công thức ở trên dành cho một chất khí tinh khiết, và ta không được dùng nó khi chưa có lí do. Lí do như sau. Nó dùng một bức tường chỉ cho một chất khí đi qua. Ta tưởng tượng ra bức tường này, và lập luận không đòi hỏi phải có ai làm được nó cho từng chất khí.

::: derivation der:pot-gas-in-mixture (Mỗi chất khí có logarit riêng) {lean="none: một lập luận vật lí với một bức tường tưởng tượng"}
Bên trái bức tường là một hỗn hợp các khí lí tưởng, bên phải là B tinh khiết, cả hai ở nhiệt độ $T$. Bức tường cho B đi qua và chặn mọi chất khác. Hãy đợi đến khi không còn gì thay đổi. Khi ấy có hai điều đúng.

*Thứ nhất,* áp suất của B ở hai bên bằng nhau. Các phân tử của khí lí tưởng không cảm thấy nhau. Các phân tử B đập vào tường từ bên trái giống hệt như khi không có chất nào ở cùng, và phần áp suất này là áp suất riêng phần $p_\mathrm{B}$. Số phân tử đi qua từ bên trái phải bằng số đi qua từ bên phải. Vậy khí tinh khiết ở bên phải cũng có áp suất $p_\mathrm{B}$.

*Thứ hai,* thế hoá học của B ở hai bên bằng nhau, theo @law:pot-downhill. Ở đây hai bên có thể có áp suất toàn phần khác nhau, vì bức tường cứng. Định luật vẫn đúng. Hai thể tích cố định, nên năng lượng Helmholtz $A$ thế chỗ cho $G$. Độ dốc của nó theo $n_\mathrm{B}$ vẫn là $\mu_\mathrm{B}$ ấy, và @eq:pot-two-rooms có cùng một dạng.

Bên phải, B tinh khiết, và @eq:pot-gas cho $\mu$ của nó ở áp suất $p_\mathrm{B}$. Vậy ở bên trái cũng là con số ấy:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln\frac{p_\mathrm{B}}{p^\circ}. $$ {#eq:pot-gas-in-mixture}
:::

Ở bước thứ hai, ta đã nói rằng độ dốc của $A$ vẫn là $\mu_\mathrm{B}$ ấy. Kiểm tra điều này chỉ mất hai dòng, và đó là @exr:pot-helmholtz-price.

Vậy mỗi chất khí trong không khí có áp suất riêng, điểm xuất phát riêng và $\mu$ riêng, như thể các chất khác không có ở đó. @fig:pot-gases-in-a-mixture cho thấy điều này với nitơ và oxygen. Đây là một phát biểu về khí lí tưởng. Chương 8 sửa lại nó cho các khí thật, và ở đó áp suất riêng phần được hiệu chỉnh.

::: figure fig:pot-gases-in-a-mixture {fig=p3-07-gases-in-a-mixture width=1}
Một bức tường mà chỉ oxygen đi qua được, ở giữa không khí và oxygen tinh khiết. Khi không còn gì thay đổi, oxygen có cùng áp suất riêng phần ở hai bên, 0,21 bar. Các áp suất toàn phần thì không bằng nhau.
:::

::: example ex:pot-moist-air (Từ bản tin thời tiết đến một năng lượng)
Bản tin thời tiết cho độ ẩm 50 phần trăm ở 25 °C. Hệ là một giọt nước cùng với không khí trong phòng. Hơi nước đi qua lại giữa hai bên, ở 1 bar và 25 °C. Nước trong không khí nằm thấp hơn giọt nước bao xa?

Độ ẩm là một tỉ số. Nó so áp suất riêng phần của nước trong không khí với áp suất trong không khí đã đầy, là 0,0317 bar ở 25 °C. Trong không khí đã đầy không có gì di chuyển, nên ở đó hơi nước có $\mu$ của chất lỏng. Viết @eq:pot-gas-in-mixture cho căn phòng và cho không khí đã đầy, rồi trừ. Điểm xuất phát $\mu^\circ$ và áp suất $p^\circ$ mất đi:
$$ \mu_\mathrm{air} - \mu_\mathrm{drop} = RT\ln\frac{p}{p_\mathrm{full}} = \qty{2.479}{kJ/mol} \times \ln \qty{0.50}{} = \qty{-1.72}{kJ/mol}. $$
Nước trong không khí nằm thấp hơn 1,72 kJ/mol, nên giọt nước khô đi. Hãy để ý thứ mà ta đã không cần đến: chính con số 0,0317.

*Cách thứ hai.* Tập P2 lấy từ bảng năng lượng Gibbs của phản ứng từ chất lỏng sang hơi, 8,56 kJ/mol, rồi cộng thêm $RT\ln 0{,}016$ (@sec:far-towel). Kết quả là −1,7 kJ/mol. Hai cách khớp nhau, và phải như vậy, vì cái bảng và không khí đã đầy cùng mô tả một cân bằng.
:::

Với công thức này, thời tiết biến thành các năng lượng, như trong @fig:pot-humidity-scale.

::: figure fig:pot-humidity-scale {fig=p3-07-humidity-scale width=1}
Thế hoá học của nước trong không khí ở 25 °C, tính từ nước lỏng. Một sa mạc, một phòng khách, không khí ở trên nước muối bão hoà, sương mù. Thang năng lượng chia đều, còn các độ ẩm chen chúc ở phía trên.
:::

Trong hình có một điểm mà lát nữa ta cần: không khí ở trên dung dịch muối ăn bão hoà có độ ẩm 75,3 phần trăm ở 25 °C [@greenspan1977].

## Vì sao các chất khí trộn vào nhau {#sec:pot-gases-mix}

Hai chất khí trong hai căn phòng trộn vào nhau khi bạn mở cửa. Không ai đẩy chúng, và không có nhiệt nào truyền đi. Logarit cho biết $G$ giảm bao nhiêu.

::: example ex:pot-mix-air (Một mol không khí từ các phần của nó)
Hệ là 0,79 mol nitơ và 0,21 mol oxygen, lúc đầu ở trong hai căn phòng, mỗi phòng ở 1 bar và 25 °C. Bức tường giữa hai phòng được lấy đi. Không có vật chất nào đi qua ranh giới bên ngoài. $G$ thay đổi bao nhiêu?

Lúc đầu, mỗi chất khí có áp suất $p^\circ$, và $\mu$ của nó là $\mu^\circ$. Sau đó, áp suất toàn phần vẫn là 1 bar, và các áp suất riêng phần là 0,79 và 0,21 bar. Dùng tổng đơn giản, @eq:pot-sum, cho lúc trước và lúc sau:
$$ \Delta G = \qty{0.79}{}\,(\mu_\mathrm{N} - \mu_\mathrm{N}^\circ) + \qty{0.21}{}\,(\mu_\mathrm{O} - \mu_\mathrm{O}^\circ) = RT\,(\qty{0.79}{}\ln \qty{0.79}{} + \qty{0.21}{}\ln \qty{0.21}{}). $$
Biểu thức trong ngoặc là $-0{,}186 - 0{,}328 = -0{,}514$, nên với một mol không khí
$$ \Delta G = \qty{2.479}{kJ/mol} \times (\qty{-0.514}{}) = \qty{-1.27}{kJ/mol}. $$
Cả hai logarit đều âm, nên kết quả âm với mọi tỉ lệ. Các chất khí luôn trộn vào nhau. Đảo dấu con số ấy, bạn có một hoá đơn: ai muốn lấy các khí tinh khiết ra từ một mol không khí thì phải trả ít nhất 1,27 kJ công.
:::

Tổng quát, với một mol hỗn hợp các khí lí tưởng ở áp suất toàn phần không đổi $p^\circ$,
$$ \Delta_\mathrm{mix}G = RT\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}). $$ {#eq:pot-mixing}
@fig:pot-mixing-lowers-g cho thấy điều này với mọi tỉ lệ. Đường cong thấp nhất ở chính giữa, tại $-RT\ln 2$. Ở hai đầu, nó dốc vô hạn. Một chất khí gần như tinh khiết được lợi rất nhiều từ chút đầu tiên của một chất khí khác, nên chút cuối cùng là phần khó lấy ra nhất.

::: figure fig:pot-mixing-lowers-g {fig=p3-07-mixing-lowers-g width=1}
Độ biến thiên của năng lượng Gibbs khi hai khí lí tưởng tạo thành một mol hỗn hợp ở 25 °C và áp suất không đổi. Chấm tròn là không khí.
:::

Nếu cả hai phòng chứa cùng một chất khí thì sao? Hãy lấy đi bức tường giữa hai phòng nitơ ở 1 bar. Công thức với $x = 0{,}5$ sẽ cho −1,72 kJ/mol, và như thế là vô lí: chỉ cần đẩy bức tường trở lại là mọi thứ như cũ. Vậy sai ở đâu? Trong @eq:pot-mixing, mỗi chất khí bắt đầu ở $p^\circ$ và kết thúc ở áp suất *riêng phần* của nó, là áp suất thấp hơn. Khi chỉ có một chất khí thì không có phần nào cả. Áp suất của nó lúc trước là 1 bar và lúc sau cũng 1 bar, nên $\ln 1 = 0$ (@fig:pot-same-gas-no-gain). Phần được không đến từ việc các phân tử đi lang thang. Trong cả hai trường hợp chúng đều làm thế. Nó đến từ hai chất khí *khác nhau* mà mỗi chất đều có thêm chỗ.

::: figure fig:pot-same-gas-no-gain {fig=p3-07-same-gas-no-gain width=1}
Bên trên, hai chất khí khác nhau: sau đó mỗi chất có chỗ rộng gấp đôi. Bên dưới, hai phía cùng một chất khí: khi bức tường đã lấy đi, áp suất vẫn như cũ, và đẩy bức tường trở lại thì không tốn gì.
:::

## Chất đã tan {#sec:pot-solute}

Đường trong trà không có áp suất nào để bạn đọc. Vậy mà vẫn logarit ấy dùng được cho nó, chừng nào dung dịch còn loãng.

::: derivation der:pot-solute (Thế hoá học trong dung dịch loãng) {lean="none: dựa vào định luật Henry, một định luật rút ra từ phép đo"}
Lấy một chất tan B có thể bay hơi, như oxygen trong nước. Cho dung dịch tiếp xúc với một chất khí và chờ đến khi cân bằng. Theo @law:pot-downhill, $\mu$ của B trong dung dịch và trong chất khí bằng nhau:
$$ \mu_\mathrm{B} = \mu^\circ_\mathrm{B,\,gas} + RT\ln\frac{p_\mathrm{B}}{p^\circ}. $$
Bây giờ đến một quan sát. Trong dung dịch loãng, nồng độ gấp đôi thì áp suất trong chất khí cũng gấp đôi, $p_\mathrm{B} = k\,c_\mathrm{B}$, với một hằng số $k$. Đó là định luật Henry, và Chương 10 có các phép đo cùng với giới hạn của nó. Thay vào, rồi chia và nhân với $c^\circ = \qty{1}{mol/L}$, để bên trong cả hai logarit là số thuần tuý:
$$ \mu_\mathrm{B} = \mu^\circ_\mathrm{B,\,gas} + RT\ln\frac{k\,c^\circ}{p^\circ} + RT\ln\frac{c_\mathrm{B}}{c^\circ}. $$
Hai số hạng đầu không phụ thuộc vào nồng độ. Gộp lại, chúng là một điểm xuất phát mới, $\mu^\circ_\mathrm{B}$, cho chất tan:
$$ \mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln\frac{c_\mathrm{B}}{c^\circ}. $$ {#eq:pot-solute}
:::

Còn đường thì sao, nó có bay hơi đâu? Chất nào cũng có *một* áp suất nào đó ở trên dung dịch của nó, dù không dụng cụ nào tìm ra được. Lập luận chỉ cần áp suất ấy không đúng bằng không.

Điểm xuất phát mới là một thứ kì lạ. Đó là $\mu$ mà B sẽ có ở 1 mol/L, *nếu* đến đó dung dịch loãng vẫn còn theo đúng đường ấy. Một dung dịch thật 1 mol/L không theo đúng hẳn. Với các ion, độ lệch rất lớn, và Chương 10 cùng Chương 11 sẽ lo việc đó. Các chương ấy viết một công thức cho mọi trường hợp, $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}$, và số thuần tuý $a_\mathrm{B}$ gánh tất cả những gì không lí tưởng. Trong chương này, nó là $p_\mathrm{B}/p^\circ$ với chất khí, $c_\mathrm{B}/c^\circ$ với dung dịch loãng và 1 với chất lỏng hay chất rắn tinh khiết.

Vậy là @fig:pot-price-of-one-more đã có lí do của nó. Cái giá bắt đầu từ âm vô cùng cho phân tử đầu tiên rồi leo lên theo một logarit.

## Hai chiếc cốc, một chiếc hộp {#sec:pot-two-cups}

Bây giờ đến hai chiếc cốc ở trang mở đầu. Một cốc chứa nước tinh khiết, cốc kia chứa dung dịch muối bão hoà, và cả hai đứng dưới một chiếc hộp ở 25 °C. Chất cần theo dõi là nước. Nó có ba chỗ để ở: cốc thứ nhất, không khí trong hộp, cốc thứ hai.

Giá ở cốc thứ nhất thì đơn giản. Nước tinh khiết là số không của ta. Với cốc thứ hai, trước hết hãy để nó đứng dưới một chiếc hộp riêng. Không khí ở đó đạt độ ẩm 75,3 phần trăm, rồi không có gì thay đổi nữa. Vậy nước trong dung dịch có $\mu$ của không khí ấy:
$$ \mu_\mathrm{salt\ cup} - \mu_\mathrm{water\ cup} = \qty{2.479}{kJ/mol} \times \ln \qty{0.753}{} = \qty{-0.70}{kJ/mol}. $$
Nước trong nước muối nằm thấp hơn nước tinh khiết 0,70 kJ/mol. Trong chiếc hộp chung, nước rời cốc tinh khiết, vì không khí chưa đầy, và nó đi vào cốc muối, vì với cốc ấy thì không khí đã quá đầy. Hai cốc không cần chạm vào nhau. Không khí là cánh cửa.

Vậy câu trả lời là C, và cốc dâng lên là cốc muối. Khi nào thì dừng? Nước muối càng nhận thêm nước thì càng loãng, và $\mu$ của nước trong đó leo dần về số không. Chừng nào trong cốc còn muối thì nó không bao giờ tới nơi. Vì vậy đến giọt nước tinh khiết cuối cùng cũng đi sang, nếu hộp kín và bạn đủ kiên nhẫn. Mất bao lâu thì thế hoá học không nói. @lab:pot-two-cups-one-box hỏi chính hai chiếc cốc.

Còn muối thì sao? Với sodium chloride, $\mu$ trong không khí đã bằng $\mu$ trong dung dịch ở một áp suất nhỏ đến mức cả đời bạn cũng không có chút muối nào sang được cốc tinh khiết. Cánh cửa mở với nước và đóng với muối, và ta chỉ cần có thế.

::: check chk:a-start-and-a-logarithm
1. Một chất khí đi từ 2 bar đến 20 bar ở 25 °C. $\mu$ của nó tăng bao nhiêu? Hãy tìm câu trả lời trong @fig:pot-check-tenfold, rồi tìm mà không dùng hình.
2. Trong một căn phòng kín ở 25 °C, độ ẩm là 90 phần trăm. Hơi nước nằm thấp hơn nước lỏng bao xa? Hãy so với trường hợp 50 phần trăm. Số nào lớn gấp hơn năm lần số kia?
3. Hai chai nitơ, đều ở 1 bar và 25 °C, một lớn một nhỏ, được nối với nhau. $G$ thay đổi bao nhiêu?
4. Nồng độ của một loại thuốc trong một dung dịch loãng giảm từ 0,10 xuống 0,010 mol/L. Có người nói rằng bây giờ $\mu$ nhỏ đi mười lần. Đúng ra thì sao?
:::

::: figure fig:pot-check-tenfold {fig=p3-07-check-tenfold width=0.8}
Cho câu 1. Thế hoá học của một khí lí tưởng ở 25 °C theo logarit của áp suất, với hai chỗ đánh dấu.
:::
