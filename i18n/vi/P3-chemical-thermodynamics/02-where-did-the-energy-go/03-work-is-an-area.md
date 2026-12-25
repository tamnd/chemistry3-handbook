---
title: Công là một diện tích
source: content/P3-chemical-thermodynamics/02-where-did-the-energy-go/03-work-is-an-area.md
source_hash: 985fc768
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà hoá học thả một viên sủi vào nước, và nó sinh ra 5 lít khí. Chất khí cần chỗ. Nhưng căn phòng có trống đâu: không khí đã ở đó từ trước, và nó ép lên mỗi xentimét vuông như một vật nặng một kilôgam đặt trên đó. Vậy khí mới phải đẩy không khí cũ ra. Việc ấy tốn năng lượng, dù chẳng ai thấy pit-tông nào.

## Đẩy không khí ra {#sec:acc-pushing-back}

Để tính cái giá ấy, ta cho khí vào một xi lanh có pit-tông (@fig:acc-piston). Từ bên ngoài, một áp suất không đổi $p_\mathrm{ext}$ ép vào. Pit-tông có diện tích $A$, nên lực tác dụng lên nó là $p_\mathrm{ext}A$. Bây giờ khí đẩy pit-tông ra một đoạn dài $\Delta x$.

::: figure fig:acc-piston {fig=p3-02-piston-lifts-weight width=0.98}
Một chất khí đẩy pit-tông chống lại áp suất bên ngoài. Lực nhân với quãng đường chính là áp suất nhân với độ biến thiên thể tích.
:::

Công là lực nhân với quãng đường, và thể tích đã tăng thêm $\Delta V = A\,\Delta x$. Khí là bên đẩy, nên năng lượng đã rời khỏi khí, và dấu là dấu trừ:
$$ w = -p_\mathrm{ext}\,A\,\Delta x = -p_\mathrm{ext}\,\Delta V. $$ {#eq:acc-work}

Với 5 lít khí trong không khí ở 1 bar, ta được
$$ w = -\qty{100\,000}{Pa} \times \qty{0.0050}{m^3} = \qty{-500}{J}. $$

Có một lối tính nhanh đáng nhớ: 1 L nhân với 1 bar là 100 J. Theo chiều ngược lại, cũng công thức ấy dùng được. Khi không khí ép một chất khí co lại, $\Delta V$ âm và $w$ dương.

Có hai câu hỏi cứ trở đi trở lại. *Vì sao lấy áp suất bên ngoài mà không lấy áp suất của khí?* Vì công là phần đến được bên ngoài. Nếu khí ép mạnh hơn mức cần thiết, pit-tông chạy nhanh dần, rồi đập vào chốt chặn hoặc dao động cho đến khi ma sát làm nó đứng lại. Phần năng lượng thừa ấy ở lại trong khí và trong pit-tông, làm chúng nóng lên. Nó chưa bao giờ ra ngoài. *Thế khi viên sủi sinh khí trong một cốc nước thì pit-tông ở đâu?* Không khí chính là pit-tông. Chỉ có điều mặt của nó khó thấy hơn.

## Một bước, hai bước, nhiều bước {#sec:acc-many-steps}

Lấy 1 mol khí lí tưởng ở 300 K và 3 bar. Nó chiếm 8,31 L. Bên ngoài là 1 bar, và lúc cuối khí có 1 bar và 24,9 L. Cả xi lanh đứng trong một bể lớn ở 300 K, nên lúc đầu và lúc cuối nhiệt độ đều là 300 K. Chất khí cho được bao nhiêu công?

**Một bước.** Ta để pit-tông chạy chống lại 1 bar. Khí cho $\qty{1}{bar} \times \qty{16.6}{L} = \qty{1.66}{kJ}$. Trên đồ thị áp suất bên ngoài theo thể tích, đó là một hình chữ nhật (@fig:acc-steps). Nó thấp, vì khí chẳng có mấy thứ để đẩy.

**Hai bước.** Trước tiên ta đặt thêm vật nặng lên pit-tông để nó chịu 2 bar. Khí nở đến 12,5 L. Rồi ta bỏ vật nặng ra, và khí nở tiếp chống lại 1 bar cho đến hết. Hai hình chữ nhật cộng lại là 2,08 kJ. Vẫn chất khí ấy, vẫn đi giữa hai trạng thái ấy, mà cho nhiều hơn một phần tư.

**Nhiều bước.** Cứ thêm một bước, chiếc cầu thang lại đến gần đường $p = nRT/V$ của chính chất khí. Nó không bao giờ vượt qua đường ấy, vì khí không đẩy nổi một pit-tông ép mạnh hơn nó. Vậy là có một giới hạn, và giới hạn ấy là diện tích dưới đường cong.

::: figure fig:acc-steps {fig=p3-02-one-step-two-steps-many width=1}
Công của một mol khí nở từ 3 bar xuống 1 bar ở 300 K, trong một bước, trong hai bước và trong rất nhiều bước. Phần diện tích tô màu là công mà khí cho.
:::

::: derivation der:acc-slow-work (Công trên đường chậm nhất của một khí lí tưởng)
1. Trong một bước rất nhỏ, áp suất bên ngoài chỉ thấp hơn áp suất của khí một chút xíu. Vậy ta đặt $p_\mathrm{ext} = p$, và công của bước ấy là $-p\,\mathrm{d}V$.
2. Tất cả các bước cộng lại là diện tích dưới đường cong:
$$ w = -\int_{V_1}^{V_2} p\,\mathrm{d}V. $$ {#eq:acc-area}
3. Với khí lí tưởng, $p = nRT/V$. Bể giữ $T$ không đổi, nên $nRT$ đứng ra trước dấu tích phân, và tích phân của $1/V$ là logarit:
$$ w = -nRT\,\ln\frac{V_2}{V_1}. $$ {#eq:acc-w-isothermal}
:::

::: lean der:acc-slow-work
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:acc-w-isothermal cho một khí lí tưởng ở một nhiệt độ, kể cả khi khí bị nén lại. Nó cũng so đường chậm nhất với một bước duy nhất chống lại áp suất lúc cuối. Khí nào nở ra thì bước duy nhất ấy cũng cho ít công hơn. Việc áp suất bên ngoài đi theo khí trên cả đường được đưa vào nguyên như thế. Trong một xi lanh thật, pít tông cần một chênh lệch nhỏ mới chuyển động.
:::

Với chất khí của ta, logarit của 3 là 1,0986, và công là $-\qty{8.314}{} \times 300 \times 1{,}0986\;\mathrm{J} = \qty{-2.74}{kJ}$. Trên đường đi giữa hai trạng thái này, trong một bể ở 300 K, không ai lấy được từ chất khí nhiều hơn thế.

Bây giờ hãy đẩy khí trở về. Nếu làm trong một bước, bạn phải ép với 3 bar suốt cả quãng, và việc ấy tốn 4,99 kJ. Càng nhiều bước thì càng rẻ, cho đến cùng con số 2,74 kJ kia:

| Số bước, các áp suất theo tỉ lệ bằng nhau | 1 | 2 | 3 | 5 | 10 | 100 | giới hạn |
| ------------------------- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| lượt đi, khí cho, kJ | 1,66 | 2,11 | 2,29 | 2,46 | 2,60 | 2,73 | 2,74 |
| đẩy trở về tốn, kJ | 4,99 | 3,65 | 3,31 | 3,06 | 2,90 | 2,76 | 2,74 |

(Với tỉ lệ bằng nhau, hai bước đi qua 1,73 bar chứ không qua 2 bar như lúc nãy. Như thế tốt hơn một chút.) Hãy nhìn hai dòng từ trái sang phải. Người vội vàng thu được ít và phải trả nhiều cho lượt về. Người kiên nhẫn hầu như không mất gì. Chỉ trên đường chậm nhất hai con số mới gặp nhau, và ở đó ta có thể đi tới đi lui mà không có gì trên đời thay đổi. Không chiếc máy thật nào đi được đường này, vì nó sẽ mất vô tận thời gian. Nhưng bạn sẽ gặp nó trên nhiều trang, vì nó là ranh giới của những gì có thể. Chương 4 khởi hành từ đây.

@fig:acc-area-under-push là bảng này dưới dạng hình động. Hãy nhìn khe trắng giữa chiếc cầu thang và đường cong.

::: figure fig:acc-area-under-push {fig=p3-02-area-under-push width=0.98 interactive=area-under-push}
Lượt đi, chống lại một áp suất bên ngoài giảm theo bậc thang. Ở đây có bốn bước với tỉ lệ bằng nhau, và khí cho 2,40 kJ.
:::

Với khí lí tưởng trong một bể, năng lượng không thay đổi (@sec:state-or-path), nên toàn bộ công đều vào dưới dạng nhiệt: $q = -w$. Trong một bước, bể cho 1,66 kJ, còn trên đường chậm nhất bể cho 2,74 kJ. Công phụ thuộc vào đường đi, nhiệt cũng thế, và cả hai lần tổng của chúng đều bằng không.

## Không đẩy thì không có công {#sec:acc-no-push}

Công nhỏ nhất là bao nhiêu? Hãy để bên ngoài trống rỗng. Khi ấy $p_\mathrm{ext} = 0$, và @eq:acc-work cho $w = 0$ (@fig:acc-empty-room). Khí ùa sang nửa trống, và không ai bị đẩy.

::: figure fig:acc-empty-room {fig=p3-02-empty-room-no-work width=0.96}
Hai bình cầu nối nhau bằng một ống có van, một bình rỗng. Mở van ra, khí chiếm cả hai. Bên ngoài không có gì xê dịch.
:::

Nếu bọc hai bình lại để nhiệt không đi qua, thì $q$ cũng bằng không, và định luật thứ nhất nói $\Delta U = 0$. Năng lượng của khí lí tưởng chỉ phụ thuộc vào nhiệt độ của nó, nên nhiệt độ không đổi. Nhiều người ngạc nhiên về điều này. Họ nghe nói rằng khí nở ra thì lạnh đi. Đúng, nhưng chỉ khi nó đẩy một thứ gì đó. Nở ra không thôi thì chẳng tốn gì.

Bạn cũng thấy điều ấy qua các phân tử. Phân tử nào bay qua chiếc van đang mở thì giữ nguyên tốc độ. Phân tử nào đập vào một pit-tông đang lùi ra thì bật lại chậm hơn. Ở @sec:no-heat-gets-in ta sẽ tính chuyện này.

Với khí thật thì có một thay đổi nhỏ. Các phân tử của nó hút nhau, và muốn tách chúng ra xa nhau thì phải lấy bớt chuyển động của chúng. Chương 8 trở lại với điều này.

## Hai đường đến cùng một đích {#sec:acc-slow-and-fast}

@fig:acc-slow-and-fast vẽ hai lối đi ra từ một trạng thái. Trên lối chậm, nhiệt từ bể đi vào, và áp suất giảm vì thể tích tăng. Trên lối nhanh, nhiệt không kịp vào. Khí lấy từ kho của mình ra để trả công, nên nó lạnh đi, và vì thế áp suất giảm nhanh hơn. Đường cong dốc hơn, và diện tích phía dưới nhỏ hơn.

::: figure fig:acc-slow-and-fast {fig=p3-02-slow-and-fast width=0.98}
Một mol nitơ, xem như khí lí tưởng, nở từ 8,31 L đến 24,9 L. Đường trên: chậm, trong một bể ở 300 K. Đường dưới: không có nhiệt. Hai diện tích là 2,74 kJ và 2,22 kJ.
:::

Đường dưới cần một công thức mà bạn chưa có. Bạn sẽ thấy nó ở @der:acc-adiabat.

Áp suất và thể tích không phải là cặp duy nhất cho ra công. Loại công nào cũng là một sức đẩy nhân với một quãng đi, và mỗi loại có hai chữ riêng của nó.

| Cái bị đẩy | Sức đẩy | Quãng đi | Công lên hệ |
| -------------------- | ------------------------ | ---------------------- | ------------------ |
| một thể tích | áp suất $p$ | độ biến thiên thể tích | $-p\,\mathrm{d}V$ |
| một lò xo hoặc một sợi dây | lực $F$ | độ biến thiên chiều dài | $F\,\mathrm{d}l$ |
| bề mặt của một giọt nước | sức căng bề mặt $\gamma_\mathrm{s}$ | độ biến thiên diện tích | $\gamma_\mathrm{s}\,\mathrm{d}A$ |
| điện tích trong dây dẫn | điện áp $E$ | điện tích đi qua | $E\,\mathrm{d}Q$ |
| một vật nặng | $mg$ | độ biến thiên độ cao | $mg\,\mathrm{d}h$ |

Từ đây đến hết chương chỉ dòng đầu được tính. Khi muốn nói như vậy, chúng tôi viết "chỉ có công thể tích".

::: check chk:work-is-an-area
1. @fig:acc-check-area vẽ ba đường từ A đến B. Trên đường nào khí cho nhiều công nhất, và trên đường nào ít nhất?
2. Một chất khí nở thêm 2,0 L chống lại 1,0 bar. Bao nhiêu jun rời khỏi nó dưới dạng công?
3. Trên Mặt Trăng không có không khí. Ở đó người ta mở van một bình khí. Khí sinh bao nhiêu công lên môi trường?
4. Vì sao với mọi số bước, dòng "đẩy trở về tốn" trong bảng luôn lớn hơn dòng "khí cho"?
5. Một viên nước đá chảy trong không khí của căn bếp. Nước chiếm ít chỗ hơn nước đá. Với viên đá, $w$ có dấu gì?
:::

::: figure fig:acc-check-area {fig=p3-02-check-which-area width=0.79}
Dùng cho câu 1. Ba đường giữa cùng hai trạng thái.
:::

Công là diện tích nằm dưới áp suất mà khí phải thắng. Tiếp theo, ta làm nóng một chất khí, và diện tích ấy hiện ra trên hoá đơn.
