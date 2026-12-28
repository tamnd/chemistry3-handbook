---
title: Các tầng với chỗ làm mát ở giữa
source: content/T4-industrial-chemistry/04-the-haber-bosch-process/06-beds-with-cooling-between.md
source_hash: 0013b8ef
translator: agent:vi-2026-12
reviewed_by: ""
---

Có một điều chúng tôi đã lặng lẽ bỏ qua. Phản ứng toả nhiệt, 46 kJ cho mỗi mol. Chỗ nhiệt ấy đi đâu? Vào khí. Và điều này thay đổi hình dáng của cả cái tháp.

## Khí tự làm nóng mình {#sec:hab-beds}

::: example ex:hab-self-heating (Mười phần trăm và một trăm độ) {assume="constant-Cp"}
*Câu hỏi.* Khí đi vào một tầng xúc tác ở 400 °C với 3 phần trăm ammonia và đi ra với 10 phần trăm. Không có gì làm mát nó. Nó nóng đến bao nhiêu?
$$ \ce{1/2 N2(g) + 3/2 H2(g) <=> NH3(g)} $$

*Nhiệt.* Ở 400 °C, phản ứng cho 52,5 kJ/mol, nhiều hơn 46,1 ở 25 °C, vì $\Delta C_p^\circ$ âm. Con số này đi theo các nhiệt dung lên đến nhiệt độ ấy [@nistheats2026].

*Nó phải làm ấm cái gì.* Một mol khí nhận khoảng 30 J cho mỗi độ. Giả sử một lượng nhỏ $\mathrm dy$ ammonia được làm ra trong 1 mol khí. Khi ấy có $52{\,}500\,\mathrm dy$ jun đi ra, và khí ấm lên
$$ \frac{\qty{52500}{} \times \qty{0.01}{}}{30} \approx \qty{17}{K} $$
cho mỗi phần trăm ammonia. Một chương trình tính cả việc nhiệt, nhiệt dung và số mol thay đổi ra sao thì cho 16,8 K lúc đầu và 15 K ở gần 10 phần trăm.

*Tổng.* Bảy bước, mỗi bước khoảng 16 K, là 112 K. Khí đi ra ở 512 °C.

*Nhìn lại.* Thế là nhiều. Ở 400 °C và 200 bar thì có thể có 34 phần trăm. Ở 512 °C chỉ còn 14. Khí đã tự chạy đến bức tường của chính mình.
:::

::: figure fig:hab-one-bed {fig=t4-04-one-bed-too-hot width=1}
Một tầng dài. Khí leo theo đường đỏ, và chỗ đường đỏ gặp đường xanh thì khí yên.
:::

@fig:hab-one-bed cho thấy điều này nghĩa là gì. Khí đi về bên phải và lên trên, vì thêm ammonia nghĩa là thêm nhiệt. Đường xanh là mức nhiều nhất có thể, và nó đi xuống. Hai đường gặp nhau ở 535 °C và 11,5 phần trăm. Tại đó khí yên. Bạn có thể làm tầng ấy dài gấp mười lần, và cũng không có gì xảy ra thêm.

Làm gì bây giờ? Bắt đầu lạnh hơn chăng? Ở 350 °C, đường đỏ sẽ kết thúc ở 12,8 phần trăm, mà dưới ấy chất xúc tác quá chậm. Không, có một cách hay hơn. *Dừng lại trước bức tường, làm mát khí, rồi cho nó chạy tiếp.*

::: figure fig:hab-converter {fig=t4-04-converter-cut-open width=1}
Một tháp tổng hợp có ba tầng, cắt đôi. Khí đi qua các tầng từ trên xuống dưới và được làm mát ở giữa.
:::

::: figure fig:hab-stairs {fig=t4-04-staircase-of-ammonia width=1}
Cũng khí ấy trong bức hình của nhiệt độ và ammonia. Mỗi tầng đi lên về bên phải, và mỗi lần làm mát đi trở lại bên trái.
:::

Trong @fig:hab-converter, tầng thứ nhất kết thúc ở 523 °C và 10,7 phần trăm. Khí trao nhiệt đi và vào tầng thứ hai ở 430 °C. Ở đó nó leo lên 14,6 phần trăm, và ở tầng thứ ba lên 18,2. Ba tầng ngắn cho 18 phần trăm, trong khi một tầng dài cho 11,5. Trong @fig:hab-stairs, điều này trông như một cầu thang. Quy tắc cho mô hình của chúng tôi thì đơn giản: tầng nào cũng dừng 20 độ trước bức tường.

Việc làm mát không lãng phí gì cả. Trong nhiều tháp, khí nóng giữa các tầng đun sôi nước, và nhà máy dùng hơi ấy. Trong những tháp khác, người ta trộn khí mới còn lạnh vào. Cái tháp đầu tiên có những luồng khí lạnh như thế chạy năm 1942 [@appl1997].

## Đường nhiệt độ tối ưu {#sec:hab-best}

Cầu thang nên đi ở đâu? Càng sát bức tường càng tốt? Không, vì gần bức tường thì phản ứng chậm: nó đi lùi gần nhanh bằng đi tới. Xa về bên trái thì cũng chậm, vì ở đó lạnh. Ở giữa có một chỗ tốt nhất, và với mỗi phần ammonia lại là một chỗ khác.

::: definition def:hab-best-line (Đường nhiệt độ tối ưu) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Đường nhiệt độ tối ưu** nối lại, cho từng thành phần của khí, nhiệt độ mà ở đó phản ứng nhanh nhất.
:::

::: derivation der:hab-best-temperature (Giữa quá lạnh và quá xa)
Hãy nghĩ đến một bước đi tới với ngọn đồi $E_\mathrm f$ và một bước đi lùi với ngọn đồi $E_\mathrm b$. Khí có thành phần cố định. Tốc độ tổng cộng của nó là
$$ r = r_\mathrm f - r_\mathrm b = A\,\mathrm e^{-E_\mathrm f/RT} - B\,\mathrm e^{-E_\mathrm b/RT} , $$
trong đó $A$ và $B$ chứa các áp suất và không phụ thuộc vào $T$. Phản ứng toả nhiệt, nên ngọn đồi của đường về cao hơn: $E_\mathrm b > E_\mathrm f$.

*Khi cân bằng*, hai phần bằng nhau. Điều này xảy ra ở nhiệt độ $T_\mathrm{eq}$, vậy
$$ \frac{B}{A} = \mathrm e^{(E_\mathrm b - E_\mathrm f)/RT_\mathrm{eq}} . $$

*Ở nhiệt độ tối ưu*, độ dốc của $r$ theo $T$ bằng không. Độ dốc của $\mathrm e^{-E/RT}$ là $\mathrm e^{-E/RT}\,E/(RT^2)$, vậy
$$ A\,E_\mathrm f\,\mathrm e^{-E_\mathrm f/RT} = B\,E_\mathrm b\,\mathrm e^{-E_\mathrm b/RT} , \qquad \frac{B}{A} = \frac{E_\mathrm f}{E_\mathrm b}\,\mathrm e^{(E_\mathrm b - E_\mathrm f)/RT_\mathrm{best}} . $$

Đặt hai biểu thức bằng nhau, lấy logarit và giải ra $T_\mathrm{best}$:
$$ T_\mathrm{best} = \frac{T_\mathrm{eq}}{1 + \dfrac{R\,T_\mathrm{eq}}{E_\mathrm b - E_\mathrm f}\,\ln\dfrac{E_\mathrm b}{E_\mathrm f}} . $$ {#eq:hab-best}
Cả logarit lẫn hiệu số đều dương, nên $T_\mathrm{best}$ luôn *thấp hơn* $T_\mathrm{eq}$.
:::

Thấp hơn bao nhiêu? Lấy 100 kJ/mol cho đường đi và 150 cho đường về, các số tròn của chúng tôi. Ở 15 phần trăm ammonia và 200 bar, bức tường nằm ở 504 °C, tức 777 K. Khi ấy
$$ T_\mathrm{best} = \frac{777}{1 + \dfrac{\qty{8.314}{} \times 777}{\qty{50000}{}}\ln \qty{1.5}{}} = \frac{777}{\qty{1.052}{}} = \qty{738}{K} = \qty{465}{\degree C} . $$
Đó là khoảng 40 độ trước bức tường. Một kĩ sư của hãng nêu 30 đến 50 độ cho sắt thật [@appl1997]. Đường đứt đoạn trong @fig:hab-stairs được vẽ bằng @eq:hab-best, và cầu thang đi qua đi lại quanh nó. Một cầu thang có thật nhiều bậc tí hon sẽ đi đúng theo đường ấy. Nhưng mỗi bậc tốn một thiết bị làm mát, nên ba hay bốn bậc là phải đủ.

Bạn sẽ gặp lại chính cầu thang này với sulfur trioxide (lưu huỳnh trioxit) ở Chương 6 (@sec:cnt-beds-and-coolers). Ở đó nó còn đến gần đích hơn nữa.

## Ngọn lửa không được tắt {#sec:hab-lit}

Khí nóng rời tháp thì làm ấm khí lạnh đi vào. Điều này đã có trong kế hoạch của Haber [@haber1920], và nó có nghĩa là một cái tháp lớn không cần lửa. Nó tự giữ ấm cho mình.

Nó còn có một nghĩa lạ lùng.

::: figure fig:hab-lit {fig=t4-04-heat-that-feeds-itself width=1}
Nhiệt được làm ra và nhiệt đi mất, theo nhiệt độ. Chỗ hai đường cắt nhau thì hai lượng bằng nhau. Hình chỉ cho thấy ý chính, không có con số.
:::

Trong @fig:hab-lit, hai đường cắt nhau ba lần. Ở chỗ "đang cháy", tháp chạy nóng. Ở chỗ "đã tắt", nó lạnh và chẳng làm gì, tuy vẫn dòng khí ấy đi qua. Chỗ ở giữa là một bờ vực: ấm hơn một chút là leo lên "đang cháy", lạnh hơn một chút là trượt xuống "đã tắt". Ngọn nến thì cháy hoặc không cháy, và chưa ai thấy cây nến nào cứ cháy một nửa. Một điều kiểu này đã khiến các kĩ sư bận rộn: phần lớn công trình về việc một cái tháp như thế ổn định đến đâu bắt nguồn từ một sự cố ở Đức năm 1989 [@cheema2018].

## Năng lượng, ngày trước và bây giờ {#sec:hab-energy}

Một tấn ammonia tốn bao nhiêu năng lượng? Trước hết là con số nhỏ nhất có thể. Nếu methane cho hydrogen và không khí cho nitơ thì tất cả viết được trong một dòng:
$$ \ce{7 CH4 + 10 H2O + 8 N2 + 2 O2 -> 16 NH3 + 7 CO2} . $$ {#eq:hab-whole}

::: figure fig:hab-one-tonne {fig=t4-04-one-tonne-of-ammonia width=1}
Một tấn ammonia. Trong hộp là thứ mà phương trình đòi. Bên cạnh là thứ mà một nhà máy tốt lấy.
:::

::: example ex:hab-energy (Từ phương trình đến nhà máy)
*Câu hỏi.* Một tấn ammonia cần ít nhất bao nhiêu methane, và một nhà máy tốt lấy bao nhiêu?

*Số mol.* 1 t ammonia là $10^6/17{,}03 = 58{\,}720$ mol. Mỗi mol cần $7/16$ mol methane: 25 690 mol, tức 0,41 t.

*Năng lượng.* Methane cho 802 kJ/mol khi cháy thành hơi nước (@def:enr-heating-value). Vậy đây là 20,6 GJ.

*Carbon dioxide.* Số mol bằng số mol methane, $25{\,}690 \times 44{,}01$ g = 1,13 t.

*Nhà máy.* Một nhà máy tốt năm 1991, làm 1800 t mỗi ngày, lấy 28 GJ cho mỗi tấn [@appl1997]. Nếu tất cả là methane thì $28/20{,}6 \times 1{,}13 = 1{,}54$ t carbon dioxide đi ra, 1,13 từ phương trình và 0,41 từ ngọn lửa (@sec:rfm-two-carbons).

*Phần ở lại bên trong.* Ammonia cũng cháy, và một tấn của nó cho 18,6 GJ.

*Nhìn lại.* Nhà máy ở mức 28 GJ lấy nhiều hơn phương trình một phần ba. Ít cỗ máy nào đến gần giới hạn của chính mình như thế.
:::

::: figure fig:hab-hundred-years {fig=t4-04-hundred-years-of-energy width=1}
Năng lượng cho một tấn, từ từng con số đã công bố. Chỗ nào nguồn cho một khoảng hay một quãng nhiều năm thì chấm đứng ở giữa.
:::

Một trăm năm trước, hydrogen đến từ than cốc và hơi nước, và một tấn tốn 95 đến 100 GJ [@rouwenhorst2022]. Năm 1940, một nhà máy lớn dùng than cốc tốn 88 GJ, và 1800 người làm việc trong đó cho 800 t mỗi ngày. Năm 1991, một nhà máy dùng khí thiên nhiên tốn 28 GJ, và 100 người làm ra 1800 t [@appl1997]. Những nhà máy tốt nhất thời nay tốn 26 [@rouwenhorst2022].

Hãy nhìn cái sàn trong @fig:hab-hundred-years. Đường nâu từng xuống nhanh, còn bây giờ nó bò, vì giữa 26 và 20,6 chẳng còn bao nhiêu. *Sẽ không bao giờ có ai làm được ammonia từ methane với 15 GJ, dù người ấy giỏi đến đâu.* Ai muốn hạ lượng carbon dioxide xuống nữa thì phải đổi nguồn hydrogen, và đó là một nhà máy mới, với cái sàn của riêng nó.

Còn 2,7 GJ nhiệt của chính phản ứng tổng hợp? Nó không bị bỏ phí. Nó làm ấm khí đi vào, và phần còn lại có thể làm ra hơi nước. Không có nó, con số 28 GJ sẽ lớn hơn.

::: check chk:hab-beds
1. Khí có 5 phần trăm ammonia vào một tầng ở 420 °C. Mỗi phần trăm thêm đem lại 16 K. Ở 11 phần trăm, nó nóng bao nhiêu?
2. Trong @fig:hab-one-bed, vì sao một tầng dài hơn không giúp được gì?
3. Với 10 phần trăm ammonia, bức tường nằm ở 552 °C. Hãy tính nhiệt độ tối ưu bằng @eq:hab-best với hai ngọn đồi trong bài.
4. Chỗ methane của phương trình cho bao nhiêu, một nhà máy tốt lấy bao nhiêu, và trong ammonia có bao nhiêu? Hãy xếp ba con số theo thứ tự.
:::
