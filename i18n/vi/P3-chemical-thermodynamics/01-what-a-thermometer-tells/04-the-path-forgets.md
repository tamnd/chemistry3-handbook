---
title: Đường đi bị quên
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/04-the-path-forgets.md
source_hash: c42c6ba6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người leo núi gặp nhau ở một trạm nghỉ trên núi. Một người lên bằng lối tắt dốc đứng, người kia đi vòng quanh hồ, xa hơn nhiều. Cả hai xuất phát từ cùng một ngôi làng. Hãy hỏi họ trạm nghỉ cao hơn ngôi làng bao nhiêu, và cả hai phải trả lời như nhau, 800 m. Hãy hỏi họ đã đi bao xa, và bạn nhận được hai câu trả lời.

::: figure fig:zer-two-hikers {fig=p3-01-two-hikers width=0.96}
Hai lối đi từ một ngôi làng đến một trạm nghỉ. Độ cao đi lên được thì như nhau. Độ dài quãng đường thì không.
:::

Độ cao thuộc về nơi chốn. Biết trạm nghỉ ở đâu là bạn biết độ cao của nó, và bạn đến bằng lối nào cũng không quan trọng. Độ dài chuyến đi thì không thuộc về nơi nào cả. Không ai đứng trong trạm mà đo được "số kilômét của trạm".

## Có sẵn, hay đã đi qua {#sec:zer-the-path-forgets}

Tấm bản đồ các trạng thái cũng giống như ngọn núi. Một chất khí ở 20 L và 360 K có một áp suất, một khối lượng riêng và một năng lượng. Nó có những thứ ấy dù một giờ trước nó ở đâu, vì một hệ ở trạng thái cân bằng không có trí nhớ. Ta đặt tên cho những đại lượng như vậy.

::: definition def:zer-state-function (Hàm trạng thái) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hàm trạng thái** là một đại lượng có đúng một giá trị ở mỗi trạng thái cân bằng của hệ. Vì vậy độ biến thiên của nó giữa hai trạng thái chỉ phụ thuộc vào hai trạng thái ấy, chứ không phụ thuộc vào đường đi giữa chúng:
$$ \Delta X = X_\text{cuối} - X_\text{đầu}. $$ {#eq:zer-delta}
:::

Thể tích, áp suất, nhiệt độ và khối lượng là các hàm trạng thái. Nội năng $U$ cũng vậy, như bạn sẽ thấy ở chương sau. Nhiệt và công thì không. Chúng là số kilômét trong câu chuyện này. Công là năng lượng đi qua ranh giới vì có thứ gì đó bị đẩy. Nhiệt là năng lượng đi qua ranh giới vì có chênh lệch nhiệt độ. Khi đường đi đã hết, cả hai đều đã dừng, và cái còn lại là trạng thái mới.

Tập F1 đã cho thấy điều này bằng con số ở @sec:state-or-path. Ở đó, một mol khí nở từ 10 L đến 20 L theo ba đường, và ở cả hai đầu nó đều ở 25 °C. Mỗi đường, khí sinh ra một công khác nhau. Bây giờ ta đi thêm một bước. Lần này nhiệt độ ở điểm cuối cũng khác, nên năng lượng cũng thay đổi.

::: example ex:zer-two-ways-one-state (Hai đường đến một trạng thái)
*Hệ.* 1 mol khí lí tưởng gồm các nguyên tử riêng lẻ, như helium, trong một xi lanh. Nó bắt đầu ở 10 L và \qty{300}{K}, và kết thúc ở 20 L và \qty{360}{K}. Nguyên tử của một chất khí như thế chỉ có năng lượng của chuyển động, $U = \frac{3}{2}nRT$ (@sec:var-two-capacities).

*Đường 1, nóng lên trước.* Pit-tông được khoá, và khí được làm nóng từ 300 K đến 360 K. Không có công nào. Nhiệt là $q = \frac{3}{2} \times \qty{8.314}{J/(mol.K)} \times \qty{1}{mol} \times \qty{60}{K} = \qty{748}{J}$. Rồi khí nở ra từ từ trong một bể ở 360 K. Năng lượng của nó giữ nguyên, nên nó sinh công bao nhiêu thì nhận vào bấy nhiêu nhiệt:
$$ w = -nRT \ln\frac{V_2}{V_1} = -\qty{8.314}{} \times \qty{360}{} \times \ln 2 \;\mathrm{J} = \qty{-2075}{J}, \qquad q = \qty{+2075}{J}. $$

*Đường 2, nở ra trước.* Khí nở ra từ từ trong một bể ở 300 K. Cùng công thức ấy với 300 K cho $w = \qty{-1729}{J}$ và $q = \qty{+1729}{J}$. Rồi pit-tông được khoá, và khí được làm nóng bằng 748 J.

*Các tổng.* Trên đường 1, nhiệt là $748 + 2075 = \qty{2823}{J}$, còn trên đường 2 là $1729 + 748 = \qty{2477}{J}$. Hai số lệch nhau 346 J, và hai công cũng lệch nhau chừng ấy. Nhưng
$$ \qty{2823}{} - \qty{2075}{} = \qty{748}{J} \qquad \text{và} \qquad \qty{2477}{} - \qty{1729}{} = \qty{748}{J}. $$

*Nhìn lại.* Công thức của $U$ cho độ biến thiên mà không cần đường nào: $\frac{3}{2} \times 8{,}314 \times (360 - 300) = \qty{748}{J}$.
:::

::: figure fig:zer-two-ways-one-state {fig=p3-01-two-ways-one-state width=0.98 interactive=two-ways-one-state}
Hai đường của @ex:zer-two-ways-one-state trên bản đồ các trạng thái. Diện tích dưới đường đi là công mà khí sinh ra. Đường 1 nằm cao hơn, vì khí nóng trong lúc nở ra.
:::

Hãy đọc @fig:zer-two-ways-in-numbers từ phải sang trái. Cột cuối thì dễ: bạn chỉ cần hai điểm đầu và cuối. Hai cột kia thì bạn không điền được, chừng nào chưa có ai nói cho bạn biết đường đi. Đó là lí do các nhà hoá học yêu hàm trạng thái. Nếu bạn muốn có $\Delta U$ của một quá trình không ai theo dõi nổi, chẳng hạn một vụ nổ, hãy chọn một đường chậm và đơn giản giữa cùng hai trạng thái ấy, rồi tính trên đường này. Đường thật không quan trọng. Ở các Chương 3, 5 và 6, bạn sẽ làm thế nhiều lần.

::: figure fig:zer-two-ways-in-numbers {fig=p3-01-two-ways-in-numbers width=0.9}
Bảng tính sổ của cả hai đường, tính bằng jun. Dấu cộng đi vào khí, dấu trừ đi ra khỏi khí. Chỉ cột cuối không quan tâm đến đường đi.
:::

## Ba phép thử {#sec:zer-three-tests}

Bạn gặp một đại lượng mới. Làm sao biết nó có phải là hàm trạng thái không? Có ba phép thử, và chỉ cần hỏng một là đủ để loại.

**Câu hỏi.** Bạn có tìm được giá trị của nó từ hệ như hệ đang có bây giờ, không cần biết quá khứ, hay không? Thể tích thì được. Lượng nhiệt mà bếp đã cho thì không.

**Chuyến đi vòng.** Hãy rời một trạng thái rồi trở về đúng trạng thái ấy. Hàm trạng thái lại có giá trị cũ, nên trên mỗi vòng các độ biến thiên của nó cộng lại bằng không. Hãy đi ra theo đường 1 và về theo đường 2. Nhiệt độ, áp suất và năng lượng trở lại như cũ (@fig:zer-round-trip). Công thì không: khí đã cho 2075 J và nhận lại 1729 J. Mỗi vòng, 346 J nhiệt đi vào và 346 J công đi ra. Một cỗ máy làm đi làm lại việc này là một động cơ, và Chương 4 sẽ xem xét nó.

::: figure fig:zer-round-trip {fig=p3-01-round-trip width=0.96}
Một vòng, từng bước một: đi theo đường 1, về theo đường 2. Bên trái: những gì khí có. Bên phải: những gì đã đi qua ranh giới kể từ lúc đầu. Đường bên trái khép lại, các đường bên phải thì không.
:::

**Bước nhỏ.** Phép thử thứ ba dành cho công thức. Tập F1 có nó ở @eq:var-exact-test. Hãy viết một thay đổi nhỏ thành $a\,\mathrm{d}x + b\,\mathrm{d}y$. Nếu có một hàm đứng sau nó thì độ dốc của $a$ theo $y$ bằng độ dốc của $b$ theo $x$. Ta hãy dùng nó với $T$ và $V$ làm hai chiều của bản đồ. Nhiệt trả cho phần năng lượng và cho phần công mà khí sinh ra, và trong một bước chậm, công này là $p\,\mathrm{d}V$ (@der:var-heat-capacities, bước 3). Với $p = nRT/V$, chất khí gồm các nguyên tử riêng lẻ cho ta
$$ \mathrm{d}U = \tfrac{3}{2}nR\,\mathrm{d}T + 0\,\mathrm{d}V, \qquad \text{nhiệt} = \tfrac{3}{2}nR\,\mathrm{d}T + \frac{nRT}{V}\,\mathrm{d}V. $$ {#eq:zer-two-steps}

::: derivation der:zer-heat-not-exact (Không hàm nào có nhiệt làm độ biến thiên)
1. Với $U$, ta có $a = \frac{3}{2}nR$ và $b = 0$. Độ dốc của $a$ theo $V$ là 0, vì trong $a$ không có $V$. Độ dốc của $b$ theo $T$ là 0. Hai số bằng nhau, và $U = \frac{3}{2}nRT$ chính là hàm ấy.
2. Với nhiệt, $a$ vẫn như cũ, và độ dốc của nó theo $V$ là 0.
3. Nhưng bây giờ $b = nRT/V$, và độ dốc của nó theo $T$ là $nR/V$. Số này không bằng 0.
4. Vậy phép thử hỏng ở mọi trạng thái, và không có hàm nào của $T$ và $V$ nhận nhiệt làm độ biến thiên của mình.
:::

::: lean der:zer-heat-not-exact
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra nhiều hơn thế một chút. Nó không dùng phép thử ở trên. Nó giả sử rằng có ai đó có một hàm nhận nhiệt làm độ biến thiên, rồi đi từ đó đến một mâu thuẫn, với lượng khí bất kì. Cũng như với công ở F1, Chương 6, không thể có hàm ấy. Từ vật lí, Lean lấy $U = \frac{3}{2}nRT$ và $p = nRT/V$.
:::

::: figure fig:zer-small-steps {fig=p3-01-small-steps-and-exact width=0.96}
Phép thử cho năng lượng và cho nhiệt của một mol khí gồm các nguyên tử riêng lẻ. Hàng thứ hai không qua được.
:::

Trong hàng thứ hai có một điều bất ngờ, và bạn có thể thử bằng bút chì. Hãy chia nhiệt cho $T$. Khi ấy $a = \frac{3}{2}nR/T$ và $b = nR/V$. Độ dốc của $a$ theo $V$ là 0, và độ dốc của $b$ theo $T$ cũng là 0. Qua được phép thử! Đó mới chỉ là một gợi ý, nhưng ở đây ta viết được hẳn hàm ấy ra:
$$ \tfrac{3}{2}nR\ln T + nR\ln V. $$ {#eq:zer-heat-over-t}
Độ dốc của nó theo $T$ là $a$, và độ dốc của nó theo $V$ là $b$. Vậy *có* một hàm trạng thái đứng sau nhiệt, nếu ta chia mỗi phần nhiệt nhỏ cho nhiệt độ lúc nó đi vào. Trên cả hai đường của ví dụ, hàm ấy thay đổi $\frac{3}{2} \times 8{,}314 \times \ln\frac{360}{300} + 8{,}314 \times \ln 2 = 2{,}274 + 5{,}763$, tức là 8,04 J/K. Ta tạm để nó ở đây. Nó sẽ có tên ở Chương 4, và nó trả lời câu hỏi vì sao cà phê nguội đi.

::: pitfall pit:zer-delta-heat (Không viết Δ trước nhiệt và công)
Hãy viết $\Delta U$, $\Delta T$, $\Delta V$. Nhưng hãy viết $q$ và $w$, chứ không viết $\Delta q$ và $\Delta w$. Dấu Δ nói "giá trị lúc cuối trừ giá trị lúc đầu". Lúc đầu không có nhiệt nào, lúc cuối cũng không, nên chẳng có gì để trừ.
:::

::: check chk:the-path-forgets
1. @fig:zer-check-state-or-path có tám đại lượng. Những đại lượng nào là hàm trạng thái?
2. Một mol helium đi từ 300 K đến 360 K ở thể tích không đổi. Một mol khác đến đó bằng một đường lộn xộn, bị khuấy và bị nén nhiều lần, rồi kết thúc ở cùng thể tích ấy. Hãy so sánh $\Delta U$, $q$ và $w$.
3. Một chất khí đi ra theo đường 2 và về theo đường 1. Sau một vòng, bao nhiêu công đã đi qua ranh giới, và theo chiều nào?
4. "Trong cục pin này có 5 kJ công." Cục pin có cái gì, và người nói muốn nói điều gì?
5. Hãy thử bước nhỏ $V\,\mathrm{d}T + T\,\mathrm{d}V$. Có hàm nào không?
:::

::: figure fig:zer-check-state-or-path {fig=p3-01-check-state-or-path width=0.87}
Dùng cho câu 1. Trong tám đại lượng, bạn tìm ra được những đại lượng nào chỉ từ hệ như nó đang có bây giờ?
:::

Bây giờ bạn đã có các dụng cụ của chương này: một nhiệt độ mà mọi khí loãng đều đồng ý, một ranh giới, một bản đồ các trạng thái, và một phép thử cho các đại lượng trên bản đồ ấy. Chương sau mở cuốn sổ thu chi của năng lượng.
