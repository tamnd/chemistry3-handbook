---
title: Điện tích và pH
source: content/B1-biochemistry/03-amino-acids/04-charge-and-ph.md
source_hash: 114f3a9a
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở pH 7, lysine dương và glutamate âm. Nhưng tế bào, quả chanh và bánh xà phòng có pH khác nhau. Một phân tử có *bốn* nhóm thì mang điện tích bao nhiêu ở pH 5, và làm sao tìm ra pH mà ở đó điện tích bằng số không?

## Cộng các phần lại {#sec:ami-add-shares}

Một nhóm là một câu hỏi về phần còn proton, và bạn đã làm rồi. Có nhiều nhóm hơn thì bạn cộng các phần lại. Một nhóm có nitơ là $+1$ khi nó *còn* proton. Một nhóm COOH, SH hay OH của tyrosine là $-1$ khi nó *đã mất* proton. Vậy *điện tích trung bình* là
$$ z = \sum_{\text{dương}} \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} \;-\; \sum_{\text{âm}} \frac{1}{1 + 10^{\mathrm{p}K_\mathrm{a} - \mathrm{pH}}} . $$ {#eq:ami-mean-charge}

Tổng thứ nhất lấy qua đầu amino, Arg, Lys và His. Tổng thứ hai lấy qua đầu acid, Asp, Glu, Cys và Tyr. Không có phân tử riêng lẻ nào mang điện tích 0,17. Ở mỗi lúc, một phân tử có một số nguyên điện tích, còn $z$ là trung bình trên nhiều phân tử, hoặc trên một thời gian dài của một phân tử.

Bạn đặt $\mathrm{p}K_\mathrm{a}$ nào vào? Đây là cái bẫy mà nhiều bảng số đã sa vào.

*Một nhóm trong amino acid tự do không giống nhóm ấy trong chuỗi.* Trong glycine tự do, nhóm acid ở cạnh một $\ce{NH3+}$. Nhóm này giúp proton ra đi, và giá trị là 2,35. Ở cuối một chuỗi thì không còn láng giềng ấy nữa. Ở đó người ta đo được 3,67. Vậy có hai bộ số, và một phép cộng lấy mọi con số từ *một* bộ.

| Nhóm | Trong chuỗi | Amino acid tự do |
| ------------------- | ---------- | -------------------------------------- |
| đầu acid | 3,67 | 2,35 (Gly); 1,88 (Asp); 2,18 (Lys) |
| Asp, mạch bên | 3,67 | 3,65 |
| Glu, mạch bên | 4,25 | 4,25 |
| His, mạch bên | 6,54 | 6,00 |
| đầu amino | 8,00 | 9,78 (Gly); 9,60 (Asp); 8,95 (Lys) |
| Cys, mạch bên | 8,55 | 8,08 |
| Tyr, mạch bên | 9,84 | 10,07 |
| Lys, mạch bên | 10,40 | 10,53 |
| Arg, mạch bên | 12,3 | 12,48 |

Các giá trị cho chuỗi được đo ở 25 °C, trong những chuỗi alanine ngắn có gắn thêm một nhóm khác [@thurlkill2006]. Chỉ có arginine là lấy từ một bảng khác [@wikipediaproteinogenic2026]. Các giá trị tự do lấy từ hai bảng [@nkuaminoacids2026; @wikipediaproteinogenic2026]. Trong một protein *đã cuộn gấp*, một nhóm lại có thể ở chỗ khác nữa, và cuối mục này bạn sẽ thấy.

::: example ex:ami-little-chain (Năm nhóm trong một chuỗi)
Chuỗi His-Glu-Lys-Ala có một đầu amino, một đầu acid và ba mạch bên mang điện. Ở pH 7,0, điện tích trung bình của nó là bao nhiêu?

*Lời giải.* Lấy từng nhóm với giá trị của nó khi ở trong chuỗi.

| Nhóm | $\mathrm{p}K_\mathrm{a}$ | Phần mang điện | Góp vào |
| ------------ | -------- | ------------------- | ------- |
| đầu amino | 8,00 | $1/(1 + 10^{-1{,}00}) = 0{,}909$ | $+0{,}909$ |
| His | 6,54 | $1/(1 + 10^{0{,}46}) = 0{,}257$ | $+0{,}257$ |
| Lys | 10,40 | 1,000 | $+1{,}000$ |
| Glu | 4,25 | 0,998 | $-0{,}998$ |
| đầu acid | 3,67 | 1,000 | $-1{,}000$ |

Tổng là $z = +0{,}17$.

*Kiểm tra.* Ở pH 1 mọi nhóm dương đều đầy và không nhóm âm nào đầy, vậy $z$ phải là $+3$. Ở pH 13 nó phải là $-2$. Công thức cho $+3{,}00$ và $-2{,}00$.
:::

Bạn làm như thế ở từng pH rồi vẽ kết quả ra (@fig:ami-add và @fig:ami-charge). Đường cong bắt đầu ở trên cao, xuống theo từng bậc và không bao giờ đi lên. Mỗi bậc là một nhóm nhả proton. Tại một $\mathrm{p}K_\mathrm{a}$ thì đường cong dốc, còn ở giữa hai giá trị xa nhau thì nó gần như nằm ngang.

::: figure fig:ami-add {fig=b1-03-shares-that-add width=1}
Năm nhóm của His-Glu-Lys-Ala, mỗi nhóm một đường cong, và tổng của chúng. Tính theo @eq:ami-mean-charge.
:::

::: figure fig:ami-charge {fig=b1-03-charge-against-ph width=0.95}
Điện tích trung bình của His-Glu-Lys-Ala theo pH. Nó là $+3{,}00$ ở pH 1, $+1{,}17$ ở pH 5, $-0{,}94$ ở pH 9 và $-2{,}00$ ở pH 13. Nó đi qua số không ở pH 7,27. Tính ra.
:::

## Nơi điện tích bằng số không {#sec:ami-zero}

Đâu đó trên quãng từ dương sang âm, đường cong đi qua số không. Điểm ấy có tên, và nó như một địa chỉ của phân tử.

::: definition def:ami-isoelectric-point (Điểm đẳng điện) {lean="none: một định nghĩa"}
**Điểm đẳng điện** (isoelectric point) pI của một phân tử là pH mà ở đó điện tích trung bình của nó bằng số không. Dưới pI thì phân tử dương, trên pI thì nó âm.
:::

Một phân tử có thể có hai điểm như thế không? Không, và hình dạng của các phần cho thấy vì sao.

::: derivation der:ami-one-point (Nhiều nhất một điểm có điện tích bằng không)
Tăng pH thêm một bước nhỏ. Phần $1/(1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}})$ của mỗi nhóm dương nhỏ đi, vì luỹ thừa của mười ở mẫu số lớn lên. Phần $1/(1 + 10^{\mathrm{p}K_\mathrm{a} - \mathrm{pH}})$ của mỗi nhóm âm lớn lên, và nó mang dấu trừ.

Vậy nhóm nào cũng làm $z$ giảm, và tổng giảm ở mọi bước, miễn là có ít nhất một nhóm. Một đường cong luôn đi xuống thì qua mỗi độ cao nhiều nhất một lần. Độ cao số không là một trong các độ cao ấy.

Một chuỗi có đầu amino và đầu acid. Ở pH thấp điện tích của nó lớn hơn không, ở pH cao thì nhỏ hơn không. Vậy đường cong của nó có cắt, và cắt đúng một lần.
:::

::: lean der:ami-one-point
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho số nhóm bất kì. Có ít nhất một nhóm thì điện tích giảm ở mỗi bước lên một pH cao hơn, nên nó bằng không ở nhiều nhất một pH. Có ít nhất một nhóm dương và một nhóm âm thì có đúng một pH như thế. Việc mỗi nhóm theo phần riêng của nó và không cảm thấy các nhóm khác thì đưa vào làm giả thiết. Trong một chuỗi thật, các nhóm có cảm thấy nhau một chút.
:::

Phân tử chỉ có nhóm dương, hoặc chỉ có nhóm âm, thì không có điểm đẳng điện. Đường cong của nó đến gần số không mà không bao giờ tới.

Với một amino acid có hai nhóm, bạn không cần đường cong.

::: theorem thm:ami-pi-two (Trung bình của hai giá trị) {lean="none: hai dòng đại số, viết ngay ở đây"}
Một phân tử có một nhóm mang điện dương khi còn proton, với giá trị $\mathrm{p}K_2$, và một nhóm mang điện âm khi mất proton, với giá trị $\mathrm{p}K_1$. Khi đó
$$ \mathrm{pI} = \frac{\mathrm{p}K_1 + \mathrm{p}K_2}{2} . $$ {#eq:ami-pi-two}

::: proof
Điện tích bằng số không khi hai phần bằng nhau:
$$ \frac{1}{1 + 10^{\mathrm{pI} - \mathrm{p}K_2}} = \frac{1}{1 + 10^{\mathrm{p}K_1 - \mathrm{pI}}} . $$
Hai phân số như thế chỉ bằng nhau khi hai số mũ bằng nhau, vậy $\mathrm{pI} - \mathrm{p}K_2 = \mathrm{p}K_1 - \mathrm{pI}$. Giải ra pI.
:::
:::

::: example ex:ami-glycine-pi (Số không của glycine)
Điểm đẳng điện của glycine là bao nhiêu?

*Lời giải.* $(2{,}35 + 9{,}78)/2 = 6{,}065$, và trong bảng ghi là 6,06.

*Kiểm tra.* Một bảng khác có 2,34 và 9,60, và cho 5,97 [@nkuaminoacids2026]. Bảng nào đúng? Cả hai bộ số đều đo cẩn thận, chỉ khác lượng muối hoặc khác năm. Một giá trị pI chỉ tin được đến khoảng 0,1, và trang nào in 6,065 như một sự thật là nói quá. Chuyện này ít quan trọng hơn bạn tưởng. Từ pH 5 đến pH 7, độ lớn điện tích của glycine luôn dưới 0,003.
:::

Có ba nhóm thì cũng có lối đi ngắn. Hãy tìm dạng *không* mang điện, rồi lấy hai giá trị ở hai bên nó.

::: example ex:ami-asp-lys (Ba nhóm)
Tìm pI của aspartic acid tự do (1,88; 3,65; 9,60) và của lysine tự do (2,18; 8,95; 10,53).

*Lời giải.* *Aspartic acid.* Ở pH 1 nó có một dương và không có âm. Proton đầu tiên ra đi ở 1,88, và lúc ấy phân tử có một dương và một âm: đây là dạng không mang điện. Proton tiếp theo ra đi ở 3,65. Vậy $\mathrm{pI} = (1{,}88 + 3{,}65)/2 = 2{,}77$.

*Lysine.* Nó bắt đầu với hai điện tích dương. Proton thứ nhất (2,18) đưa nó về $+1$, proton thứ hai (8,95) đưa về số không. Proton thứ ba ra đi ở 10,53, vậy $\mathrm{pI} = (8{,}95 + 10{,}53)/2 = 9{,}74$.

*Kiểm tra.* Nhóm mà ta bỏ qua phải không ảnh hưởng gì. Ở pH 2,77, nhóm amino của aspartic acid mới chỉ mất một proton trong bảy triệu. Vậy quy tắc cho hai nhóm vẫn đúng.
:::

Quy tắc "hai giá trị ở hai bên" cũng dùng được cho chuỗi nhỏ của chúng ta. Quanh số không, hai nhóm đang thay đổi là His (6,54) và đầu amino (8,00), và trung bình của chúng là 7,27. Đó đúng là điểm mà đường cong ở @fig:ami-charge đi qua.

::: figure fig:ami-builder {fig=b1-03-peptide-builder width=1 interactive=peptide-builder}
Ba chuỗi và đường cong của chúng. Trong bản đọc trên máy, bạn chọn ba mạch bên và thấy đường cong cùng số không của nó. Trên giấy, @fig:ami-charge cho thấy một đường cong với các con số.
:::

## Giữa hai bản điện cực {#sec:ami-two-plates}

Làm sao *thấy* được một điện tích mà không mắt nào nhìn ra? Hãy đặt các phân tử lên một dải giấy ướt, giữa hai bản điện cực trái dấu. Phân tử dương đi về bản âm, phân tử âm đi về bản dương, còn phân tử đang ở đúng pI của nó thì đứng yên (@fig:ami-plates). Chỉ với một pH, bạn tách được một hỗn hợp. Chương 13 biến điều này thành một công cụ.

::: figure fig:ami-plates {fig=b1-03-between-two-plates width=1}
Aspartic acid, glycine và lysine giữa hai bản điện cực, ở ba pH. Mỗi pH là pI của một chất trong ba chất, và chất ấy đứng yên. Con số là điện tích trung bình. Quãng đi của mỗi chất vẽ theo tỉ lệ với điện tích của nó.
:::

Ở pH 6,06, hỗn hợp ba chất tách ra ba hướng: aspartate với $-1{,}0$ đi về bản dương, glycine đứng yên, và lysine với $+1{,}0$ đi về bản âm. Ở pH 9,74 lysine đứng yên, còn glycine di chuyển với điện tích trung bình $-0{,}48$. Vẫn ba phân tử ấy, pH khác, thứ tự khác.

## Vì sao sữa đóng vón {#sec:ami-milk}

Bây giờ vào bếp. Giấm cho vào sữa làm ra những cục trắng. Chuyện gì đã xảy ra?

Mỗi lít sữa có khoảng 32 g protein, và bốn phần năm trong số đó là các *casein* [@wikipediamilk2026; @wikipediacasein2026]. Chúng bơi trong sữa thành những viên cầu nhỏ, và sữa trắng là vì chúng. pH của sữa là khoảng 6,7, còn pI của casein là 4,6. Vậy trong sữa, pH cao hơn pI hai đơn vị, và viên nào cũng âm. Hai viên đến gần nhau thì đẩy nhau ra.

Giấm kéo pH xuống. Các nhóm $\ce{COO-}$ nhận proton, điện tích âm mất dần, và gần pH 4,6 thì số điện tích dương còn lại bằng số điện tích âm. Không còn gì đẩy nữa. Các viên chạm nhau, những chỗ như dầu tìm thấy nhau, và chúng dính lại (@fig:ami-sticks). Bạn thấy các cục ấy, đó là *sữa đông*.

::: figure fig:ami-sticks {fig=b1-03-less-soluble-at-zero width=1}
Vẫn mười hai viên protein ấy ở ba pH. Khi có nhiều điện tích cùng dấu thì chúng ở xa nhau. Ở điểm đẳng điện, điện tích dương và âm bằng nhau, và các viên vón lại. Hình vẽ ý tưởng, không theo tỉ lệ.
:::

Đây là một quy tắc chung. *Protein tan kém nhất ở điểm đẳng điện của nó.* Đó là quy tắc về bề mặt của phân tử. Nó không phải là một định luật, và có những protein ở ngay đó vẫn nằm yên trong dung dịch, vì bề mặt của chúng giữ đủ nước.

::: example ex:ami-casein (Có thể tách ra được bao nhiêu?)
Trong 200 mL sữa có bao nhiêu casein? Lượng casein ấy cần bao nhiêu giấm?

*Lời giải.* Bốn phần năm của 32 g/L là 26 g/L, vậy 0,200 L chứa $26 \times 0{,}200 = 5{,}2$ g.

Với giấm thì hãy đếm điện tích. Tính theo trình tự, hai casein hay gặp nhất có điện tích trung bình $-10$ và $-6$ ở pH 6,7. (Chúng còn mang các nhóm phosphate, và các nhóm này làm chúng âm hơn nữa.) Lấy $-10$ và 24 000 g/mol. Khi đó 5,2 g là 0,22 mmol, và cần khoảng 2,2 mmol proton.

Giấm có 50 g acetic acid trong một lít thì có nồng độ 0,83 mol/L, vậy một thìa nhỏ 5 mL chứa 4,2 mmol. Ở pH 4,6 chỉ 41 phần trăm của nó đã nhả proton, tức là 1,7 mmol.

*Kiểm tra.* Vậy casein cần nhiều hơn *một* thìa nhỏ. Sữa còn có phosphate và citrate, chúng cũng nhận proton, nên có lẽ sẽ cần vài thìa. Bạn có thể tự đếm trong @lab:ami-casein.
:::

## Trở lại hai danh sách {#sec:ami-two-lists}

Bây giờ bạn đọc được @fig:ami-opening như một nhà hoá học. Danh sách thứ nhất là *tơ*, chuỗi nặng của fibroin ở con tằm. Danh sách ấy có 5263 chữ cái. Glycine chiếm 46 phần trăm, alanine 30 phần trăm và serine 12 phần trăm [@uniprotfibroin2026]. Đó là ba loại nhỏ nhất trong hai mươi loại. Vì ít thứ chắn chỗ đến thế, các chuỗi có thể nằm sát nhau, phiến chồng lên phiến, như bạn sẽ thấy ở Chương 4. Và chỉ 81 trong 5263 mang điện ở pH 7, tức 1,5 phần trăm. Nước chẳng tìm được mấy chỗ để nắm.

Danh sách thứ hai là *lysozyme*. Trong 129 mảnh, nó có 17 mạch bên dương và 9 mạch bên âm. Cứ năm mảnh thì một mảnh mang điện, nhiều gấp mười ba lần ở tơ, và phần lớn nằm trên bề mặt, nơi có nước. Nó cũng có những phần lớn như dầu, và chúng giữ phần bên trong dính lại với nhau. Vậy một thứ là sợi dây, thứ kia là một khối, ngoài thì ướt, trong thì như dầu. Các mảnh vẫn là những mảnh ấy. Chính *danh sách* làm nên khác biệt.

Cuối cùng là một lời dặn. Các con số cho chuỗi là của một nhóm *có nước vây quanh*. Trong một protein đã cuộn gấp, một nhóm có thể có láng giềng như dầu hoặc một điện tích ở bên cạnh, và $\mathrm{p}K_\mathrm{a}$ của nó có thể lệch đi vài đơn vị. Một đơn vị là 5,7 kJ/mol ở 25 °C, cỡ bằng một liên kết hydrogen yếu. Vậy một láng giềng làm được chuyện ấy, và các enzyme tận dụng điều này (Chương 7).

::: check chk:charge-and-ph
1. Ở @fig:ami-check-field, mỗi hàng có một phân tử, pI của nó, một pH và một mũi tên. Ở hàng nào mũi tên chỉ sai hướng?
2. Một chuỗi có đầu amino, đầu acid, hai Asp và một Lys. Điện tích của nó ở pH 1 và ở pH 13 là bao nhiêu?
3. Một protein có pI là 5,0. Trong máu có pH 7,4, nó dương hay âm?
4. Vì sao đầu amino của một chuỗi ở 8,00, trong khi glycine tự do có 9,78? Hãy nghĩ đến láng giềng mà đầu chuỗi không có.
:::

::: figure fig:ami-check-field {fig=b1-03-check-charge-and-field width=1}
Cho câu kiểm tra 1. Bốn phân tử giữa hai bản điện cực.
:::
