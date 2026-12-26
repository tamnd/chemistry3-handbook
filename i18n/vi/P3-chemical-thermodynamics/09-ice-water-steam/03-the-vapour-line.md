---
title: Đường hơi
source: content/P3-chemical-thermodynamics/09-ice-water-steam/03-the-vapour-line.md
source_hash: 7ecfe19b
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho nước vào một cái chai, hút hết không khí ra rồi đóng lại. Nước không lấp đầy khoảng trống, mà khoảng trống cũng không ở yên là trống. Các phân tử rời khỏi nước cho đến khi số quay về bằng số ra đi. Lúc đó áp suất đứng yên. Ở 25 °C, nó là 0,0317 bar, trong chai nhỏ cũng như trong chai lớn, với một thìa nước cũng như với một lít.

Áp suất ấy là **áp suất hơi** $p^*$ của nước: áp suất của hơi khi hơi cân bằng với chất lỏng của nó. Dấu sao cho biết chất là tinh khiết. Áp suất hơi phụ thuộc vào nhiệt độ và không phụ thuộc vào gì khác, vì @eq:ice-equal cho đúng một áp suất ở mỗi nhiệt độ (@fig:ice-vapour-line).

::: figure fig:ice-vapour-line {fig=p3-09-vapour-line-of-water width=1}
Áp suất hơi của nước từ 0 đến 150 °C. Phía trên đường, bạn gặp chất lỏng, phía dưới là hơi, còn ngay trên đường là cả hai. Nơi đường này lên đến áp suất của không khí thì nước sôi. Dữ liệu: [@nistvapour2026].
:::

## Sôi là gì? {#sec:ice-boiling}

Nước trong một cái chảo để hở mất phân tử ở mọi nhiệt độ. Đó là sự bay hơi, và nó diễn ra ở bề mặt. Sôi là chuyện khác: bọt lớn lên ở *bên trong* chất lỏng. Một cái bọt cần gì để tồn tại?

Trong nó chỉ có hơi, và hơi này đẩy từ bên trong ra với áp suất $p^*$. Từ bên ngoài, không khí và một ít nước ở trên đẩy vào. Nếu $p^*$ nhỏ hơn áp suất bên ngoài, bọt bị ép bẹp trước khi kịp lớn. Nếu $p^*$ lớn bằng thế, bọt lớn lên và nổi lên trên.

Vậy **nước sôi ở nơi áp suất hơi của nó bằng áp suất bên ngoài.** Trong câu này không có số 100. Ở 1 atm, đường ấy lên đến áp suất của không khí tại 100 °C. Đó là một sự thật về không khí của chúng ta, cũng như về nước.

@fig:ice-flask-cold có một cảnh mới nhìn thì tưởng sai. Cái lạnh làm nước sôi. Nước lạnh lấy đi áp suất chứ không lấy nhiệt của chất lỏng, mà áp suất bên ngoài bọt là một nửa câu chuyện.

::: figure fig:ice-flask-cold {fig=p3-09-boil-by-cold width=1}
Một thí nghiệm biểu diễn dành cho người đã được đào tạo, đứng sau tấm chắn, và không dành cho bạn: một cái bình kín có thể vỡ sập vào trong, còn bình bị đun khi đang đóng kín thì có thể nổ. Nước đã sôi trong cái bình để hở cho đến khi hơi nước đẩy hết không khí ra. Người ta nhấc bình khỏi nguồn nhiệt trước, sau đó mới đóng bình. Nước lạnh dội lên trên làm hơi nước ở đó hoá lỏng, áp suất giảm, và nước lại sôi.
:::

## Từ một độ dốc đến một công thức {#sec:ice-cc}

Phương trình Clapeyron cho độ dốc của đường hơi ở một chỗ. Ta cần cả đường. Muốn thế thì còn thiếu hai điều. Dọc theo đường, thể tích của hơi nước thay đổi thế nào, và nhiệt thay đổi thế nào?

::: derivation der:ice-clausius-clapeyron (Phương trình Clausius-Clapeyron) {assume="ideal-gas"}
Bắt đầu từ $\mathrm{d}p/\mathrm{d}T = \Delta H/(T\,\Delta V)$, trong đó $\Delta_\mathrm{vap}H$ là nhiệt biến một mol chất lỏng thành hơi.

*Bước 1. Quên chất lỏng đi.* $\Delta V = V_\mathrm{gas} - V_\mathrm{liquid}$. Với nước ở 100 °C, đó là 30 117 cm³ trừ 19 cm³. Ta bỏ số thứ hai, và sai số là 0,06 phần trăm.

*Bước 2. Hơi gần như là khí lí tưởng.* Khi đó $V_\mathrm{gas} = RT/p$ (@eq:gas-ideal), và
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\Delta_\mathrm{vap}H}{T} \cdot \frac{p}{RT} = \frac{p\,\Delta_\mathrm{vap}H}{RT^2}. $$

*Bước 3. Đưa $p$ sang trái.* $\mathrm{d}p/p$ là $\mathrm{d}\ln p$, nên
$$ \frac{\mathrm{d}\ln p}{\mathrm{d}T} = \frac{\Delta_\mathrm{vap}H}{RT^2}. $$ {#eq:ice-cc-slope}

*Bước 4. Coi $\Delta_\mathrm{vap}H$ là hằng số rồi cộng lại.* Tích phân của $1/T^2$ từ $T_1$ đến $T_2$ là $1/T_1 - 1/T_2$. Từ đó
$$ \boxed{\ln\frac{p_2}{p_1} = -\frac{\Delta_\mathrm{vap}H}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)} $$ {#eq:ice-cc}

*Nhưng khoan.* Ta đã giả định ba điều, và không điều nào đúng một cách chính xác. Chất lỏng có thể tích, hơi nước không phải khí lí tưởng, và càng nóng thì nhiệt ấy càng nhỏ. @sec:ice-not-straight xem các giả định này gây sai bao nhiêu.

*Ba phép thử.* Đơn vị: J/mol chia cho J/(mol K) và cho K là một con số không có đơn vị. Chiều: nếu $T_2 > T_1$ thì dấu ngoặc âm và $\ln(p_2/p_1)$ dương, vậy áp suất tăng theo nhiệt độ. Một con số: từ 100 đến 120 °C, công thức cho áp suất tăng 1,95 lần, còn trong bảng là 1,96.
:::

::: lean der:ice-clausius-clapeyron
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra bước 4: từ độ dốc của đường đến @eq:ice-cc, cho hai nhiệt độ bất kì lớn hơn không. Ba giả định đã nằm sẵn trong độ dốc ấy. Đó là chất lỏng không có thể tích, khí lí tưởng và nhiệt không đổi. Mỗi giả định gây sai bao nhiêu, không chứng minh nào nói được.
:::

Vẽ $\ln p$ theo $1/T$, bạn được một đường thẳng, và độ dốc của nó là $-\Delta_\mathrm{vap}H/R$. Ở F1, bạn đã dùng đường này mà chưa biết vì sao (@eq:lgs-vapour). Bây giờ bạn biết nó từ đâu ra. @fig:ice-one-over-t có ba chất lỏng. Đường dốc là của chất lỏng có các phân tử giữ nhau chặt.

::: figure fig:ice-one-over-t {fig=p3-09-straight-in-one-over-t width=1}
Logarit của áp suất hơi theo $1/T$, cho nước, ethanol và ammonia. Phía ấm ở bên trái. Cả ba đều gần như thẳng. Nơi một đường cắt đường gạch gạch, chất lỏng ấy sôi ở 1 atm. Dữ liệu: [@nistvapour2026; @nistphase2026].
:::

Phương trình này mang hai cái tên. Clapeyron đã có độ dốc vào năm 1834, nhưng trong đó còn một hàm chưa biết của nhiệt độ. Năm 1850, Clausius tìm ra rằng hàm ấy chính là nhiệt độ tuyệt đối. Ông còn đưa vào định luật chất khí và một nhiệt không đổi, và ngay ở chỗ ấy ông báo trước rằng kết quả không thể đúng chặt chẽ [@clausius1867, pages 48 to 52].

## Everest và nồi áp suất {#sec:ice-boil-anywhere}

::: example ex:ice-everest (Nước sôi trên đỉnh Everest)
*Bên trong ranh giới:* nước và hơi của nó trong một cái bọt. *Đi qua ranh giới:* nhiệt từ bếp, và sức đẩy của không khí loãng.

Khí áp kế trên đỉnh chỉ 253 torr [@west1999]. Đó là 0,337 bar, hay 0,333 atm. Ta biết một điểm của đường, 1,013 bar ở 373,12 K, và biết nhiệt, 40,65 kJ/mol.

- *Giải @eq:ice-cc để tìm nhiệt độ.*
$$ \frac{1}{T_2} = \frac{1}{T_1} - \frac{R}{\Delta_\mathrm{vap}H}\ln\frac{p_2}{p_1} $$
- *Thay số vào.* $\ln(0{,}337/1{,}013) = -1{,}10$. Vậy
$$ \frac{1}{T_2} = \frac{1}{\qty{373.12}{K}} + \frac{\qty{8.314}{J/(mol K)} \times \qty{1.10}{}}{\qty{40650}{J/mol}} = \qty{2.905e-3}{1/K}. $$
- *Kết quả.* $T_2 = 344{,}2$ K, hay 71,1 °C.

Trong bảng của nước, áp suất 0,337 bar ứng với 71,8 °C [@nistvapour2026]. Vậy trên Everest nước sôi ở 72 °C, còn nửa trang giấy của ta nói 71. Nó sai 0,7 K, vì nhiệt hoá hơi không phải là hằng số từ 72 đến 100 °C.
:::

Vì sao khoai tây vẫn cứng? Khoai chín nhờ một biến đổi hoá học, và ở Chương 6 của P2 bạn đã thấy rằng một biến đổi như thế chậm lại khi lạnh đi. Ở 72 °C nó diễn ra chậm, mà bếp thì không thể làm nước nóng thêm khi nước đang sôi. @fig:ice-height đi từ mặt biển lên đến đỉnh.

::: figure fig:ice-height {fig=p3-09-boil-at-height width=1 interactive=p3-boil-at-height}
Áp suất không khí và nhiệt độ sôi của nước theo độ cao. Áp suất lấy từ một công thức dành cho núi cao [@west1999], nhiệt độ sôi suy ra từ bảng. Trong hình động, bạn chọn một độ cao và nhìn vào trong nồi.
:::

::: example ex:ice-pressure-pot (Bên trong nồi áp suất)
*Bên trong ranh giới:* nước và hơi nước trong cái nồi kín. *Đi qua ranh giới:* nhiệt từ bếp.

Nồi áp suất xả hơi ra khi áp suất bên trong là 2,0 bar. Nước nóng đến đâu?

Điểm bắt đầu vẫn là 1,013 bar ở 373,12 K. $\ln(2{,}0/1{,}013) = 0{,}680$, nên
$$ \frac{1}{T_2} = \frac{1}{\qty{373.12}{}} - \frac{\qty{8.314}{} \times \qty{0.680}{}}{\qty{40650}{}} = \qty{2.541e-3}{1/K}, $$
và $T_2 = 393{,}5$ K, hay 120,4 °C. Bảng cho 120,2 °C. @fig:ice-pot vẽ cái nồi này.
:::

::: figure fig:ice-pot {fig=p3-09-pressure-pot width=0.9}
Một nồi áp suất bổ đôi. Van giữ hơi nước lại cho đến 2,0 bar. Sau đó áp suất đứng yên, và nhiệt độ cũng đứng yên, ở 120 °C.
:::

Thêm hai mươi kelvin, và thức ăn chín trong một phần nhỏ thời gian. Cái nồi trong hình là một bình chịu áp suất, có van đã được kiểm định. Một cái vung buộc chặt lên nồi thường thì không phải là bình như thế, và nó có thể văng ra.

::: example ex:ice-syringe (Nước âm ấm trong ống tiêm)
*Bên trong ranh giới:* 5 mL nước trong một ống tiêm bịt kín đầu. *Đi qua ranh giới:* sức kéo lên pit-tông.

Nước ở 50 °C. Nó sôi ở áp suất nào, và bạn phải kéo mạnh bao nhiêu?

- *Áp suất.* Bảng cho 0,124 bar ở 50 °C. Tính từ 25 °C với 44,0 kJ/mol, @eq:ice-cc cho 0,125 bar.
- *Sức kéo.* Bên ngoài, không khí đẩy pit-tông với 1,00 bar, còn bên trong, hơi đẩy với 0,12 bar. Phần chênh lệch, 0,88 bar, là phần bạn phải giữ.
- *Lực.* Một pit-tông có bán kính 1,0 cm thì có diện tích 3,14 cm². Vậy $F = 0{,}88 \times 10^5 \times 3{,}14 \times 10^{-4} = 28$ N, bằng trọng lượng của 2,8 kg.

Bạn giữ được chừng ấy bằng một tay. Bài thực hành ở @sec:ice-lab-question.
:::

## Sương, quần áo phơi và phần không khí còn lại {#sec:ice-dew}

Trong một căn phòng, hơi nước không chỉ chịu áp suất của chính nó. Ở đó còn có không khí, và không khí ép thêm 1 bar lên nước. Điều đó có làm $p^*$ thay đổi không? Chỉ một chút xíu: @exr:ice-hundred-bar cho thấy 100 bar khí làm nó tăng 8 phần trăm, vậy 1 bar làm nó tăng chưa đến một phần mười của một phần trăm. Vì thế phần áp suất do nước gây ra, $p_\mathrm{w}$, có thể đem so với vẫn đường cũ.

*Độ ẩm tương đối* là $p_\mathrm{w}/p^*$ (@def:vap-relative-humidity). Nếu nó nhỏ hơn 1 thì nước bay hơi và quần áo khô, ở 20 °C cũng như ở 100. Nếu nó bằng 1 thì có cân bằng. Khi không khí lạnh đi, $p_\mathrm{w}$ giữ nguyên còn $p^*$ giảm. Nhiệt độ mà hai áp suất ấy gặp nhau là *điểm sương* (@fig:ice-dew; Tập T1 làm việc với nó ở @def:vap-dew-point). Dưới nhiệt độ đó, nước tách ra, thành sương, thành sương mù, hay đọng trên một cái chai lạnh.

::: figure fig:ice-dew {fig=p3-09-drying-air width=1}
Điểm sương là một cuộc đi bộ sang trái. Không khí ở 25 °C với độ ẩm 60 phần trăm có 0,0190 bar nước. Nó giữ giá trị ấy trong khi lạnh đi, cho đến khi gặp đường hơi ở 16,7 °C.
:::

## Nó thẳng đến đâu? {#sec:ice-not-straight}

Nhiệt hoá hơi giảm khi nóng lên: 45,05 kJ/mol ở 0 °C, 40,65 ở 100 °C, 34,8 ở 202 °C và chỉ còn 6,3 ở 372 °C. Tại điểm tới hạn, 374 °C và 221 bar, nó bằng không. Ở đó chất lỏng và hơi đã trở thành một, và Chương 8 đã cho thấy điều đó diễn ra thế nào. Vậy coi nhiệt là hằng số thì có vẻ là một ý tồi. Sao đường trong @fig:ice-one-over-t không cong hơn nhiều?

Hãy trở lại bước 1 và lần này không bỏ gì cả. Với các thể tích thật, độ dốc của $\ln p$ theo $1/T$ là
$$ \frac{\mathrm{d}\ln p}{\mathrm{d}(1/T)} = -\frac{\Delta_\mathrm{vap}H}{R\,Z}, \qquad Z = \frac{p\,(V_\mathrm{gas} - V_\mathrm{liquid})}{RT}. $$ {#eq:ice-true-slope}
Con số $Z$ bằng 1 trong bức tranh đơn giản của ta. Thật ra nó cũng giảm, vì hơi đặc chiếm ít chỗ hơn khí lí tưởng. Ở 202 °C nó là 0,90, và ở 372 °C là 0,15 (@fig:ice-not-quite).

::: figure fig:ice-not-quite {fig=p3-09-not-quite-straight width=1}
Nhiệt hoá hơi và con số $Z$ đều giảm đến không tại điểm tới hạn. Thương của chúng cho ra độ dốc, và nó vẫn ở trong khoảng từ 38 đến 45 kJ/mol. Tính từ [@nistvapour2026].
:::

Nhiệt giảm và $Z$ cũng giảm, mà đường ấy chỉ cần cái thương. Thương đi từ 45,1 xuống 38,4 rồi trở lên 41,5 kJ/mol. Hai sai số, và chúng gần như xoá nhau. Vậy đường thẳng tốt hơn nhiều so với những lí do ta đã đưa ra cho nó. Hãy nhớ điều này mỗi khi một công thức khớp: khớp tốt không có nghĩa là bước nào cũng đúng.

::: check chk:ice-boiling
@fig:ice-check-boiling có đường hơi của ba chất lỏng A, B và C.

1. Chất nào sôi ở nhiệt độ thấp nhất tại 1 bar?
2. Ở áp suất nào thì B sôi tại 60 °C?
3. Cả ba ở trong những cái chai kín tại 40 °C, và còn lại một ít chất lỏng. Áp suất trong chai nào cao nhất?
4. Bạn tăng gấp đôi lượng chất lỏng A trong chai của nó, và phía trên vẫn còn một khoảng trống. Áp suất thay đổi thế nào?
:::

::: figure fig:ice-check-boiling {fig=p3-09-check-boiling width=0.85}
Dùng cho @chk:ice-boiling. Ba chất lỏng tưởng tượng.
:::

Bây giờ ta có hai đường, một đường của sự nóng chảy và một đường của sự sôi. Cả hai đều là đường biên giữa hai vùng đất. Cả tấm bản đồ trông thế nào, và các góc của nó tuân theo định luật nào?
