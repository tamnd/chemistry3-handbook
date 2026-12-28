---
title: Thuỷ tinh cảm nhận một loại ion
source: content/P7-electrochemistry/08-walls-that-choose/05-glass-that-feels-one-ion.md
source_hash: cc57c26f
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy đo pH có một đầu dò với một cái bầu nhỏ bằng thuỷ tinh mỏng ở cuối. Bạn đặt cái bầu vào chất lỏng rồi đọc một con số. Làm sao một mẩu thuỷ tinh biết được có bao nhiêu $\ce{H+}$? Thuỷ tinh ngăn nước. Nó là một trong những bức tường tốt nhất mà người ta biết.

## Cái bầu giữa hai acid {#sec:wal-bulb}

Trong bầu là một dung dịch không bao giờ thay đổi, và một điện cực yên tĩnh đứng trong đó (@sec:sit-stores). Một điện cực yên tĩnh thứ hai chạm vào chất lỏng bên ngoài. Vôn kế giữa hai điện cực chỉ thấy một thứ có thể thay đổi: điện áp từ mặt trong đến mặt ngoài của thuỷ tinh.

::: figure fig:wal-glass-between-two-acids {fig=p7-08-glass-between-two-acids width=1}
Một điện cực thuỷ tinh. Trong bầu, chất lỏng luôn như nhau. Bên ngoài là mẫu. Hai điện cực yên tĩnh đưa điện áp qua lớp thuỷ tinh đến đồng hồ. Thuỷ tinh trong hình vẽ dày quá mức rất nhiều.
:::

::: figure fig:wal-sodium-in-the-seat {fig=p7-08-sodium-in-the-seat-of-hydrogen width=1}
Lớp da của thuỷ tinh, một hình phác. Tấm lưới silicon và oxygen có những chỗ mang điện tích âm. Trong phần lớn chất lỏng, $\ce{H+}$ ngồi ở đó. Trong một base mạnh có nhiều ion sodium, $\ce{Na+}$ chiếm một số chỗ ngồi.
:::

Nơi thuỷ tinh chạm vào nước, lớp da của nó ngậm nước và thành gel. Lớp gel này chỉ dày chừng 10 nm. Mỗi mặt có một lớp, và ở giữa là thuỷ tinh khô [@wikipediaglasselectrode2026]. Nó có điện tích âm cố định, đó là những nguyên tử oxygen có một liên kết với silicon. Một $\ce{H+}$ từ nước có thể ngồi xuống chỗ như thế, rồi lại có thể rời đi. Vậy $\ce{H+}$ qua được ranh giới giữa nước và lớp da, và ở ranh giới ấy nó đến được chỗ nghỉ. Bạn đã biết điều gì theo sau: một điện áp, cho mỗi mặt trong hai mặt.

::: law law:wal-selectivity (Bức tường thích một loại ion hơn) {lean="none: cân bằng trao đổi của hai ion trên các chỗ ngồi của một lớp da"}
Một loại thuỷ tinh có lớp da với những chỗ ngồi cho $\ce{H+}$. $\ce{Na+}$ cũng ngồi được vào đó, nhưng khó hơn. Điện áp giữa thuỷ tinh và mẫu là
$$ \Delta\varphi = \text{const} + \frac{RT}{F}\ln\bigl(a_{\ce{H}} + k\,a_{\ce{Na}}\bigr), $$ {#eq:wal-selectivity}
trong đó $a$ là một hoạt độ trong mẫu, và $\Delta\varphi$ là điện thế bên trong thuỷ tinh trừ điện thế của mẫu. Con số $k$ là *độ chọn lọc* của thuỷ tinh cho ion sodium so với $\ce{H+}$. Trong các ví dụ của ta, nó là $10^{-11}$ hoặc $10^{-12}$.
:::

::: derivation der:wal-selectivity (Vì sao hai hoạt độ cộng lại) {lean="none: một cân bằng trao đổi và một cân bằng điện hoá"}
*Các chỗ ngồi.* Ở lớp da, hai ion đổi chỗ cho nhau: $\ce{H+(\text{thuỷ tinh}) + Na+(\text{nước}) <=> Na+(\text{thuỷ tinh}) + H+(\text{nước})}$. Gọi $\theta$ là phần chỗ ngồi mà $\ce{H+}$ giữ. Cân bằng của sự trao đổi này có hằng số
$$ k = \frac{(1-\theta)\,a_{\ce{H}}}{\theta\,a_{\ce{Na}}}, \qquad\text{vậy}\qquad \theta = \frac{a_{\ce{H}}}{a_{\ce{H}} + k\,a_{\ce{Na}}}. $$

*Điện áp.* $\ce{H+}$ nghỉ giữa nước và lớp da, nên $\tilde\mu$ của nó bằng nhau ở hai bên. Trong lớp da, nó đi theo $RT\ln\theta$, như trong một dung dịch có nhiều chỗ giống nhau:
$$ \mu^\circ_\text{nước} + RT\ln a_{\ce{H}} + F\varphi_\text{nước} = \mu^\circ_\text{thuỷ tinh} + RT\ln\theta + F\varphi_\text{thuỷ tinh}. $$

*Gộp lại.* $\varphi_\text{thuỷ tinh} - \varphi_\text{nước} = \text{const} + \frac{RT}{F}\ln\frac{a_{\ce{H}}}{\theta}$, và $a_{\ce{H}}/\theta$ chính là $a_{\ce{H}} + k\,a_{\ce{Na}}$.

*Ta đã giả thiết gì.* Mọi chỗ ngồi giống nhau và không quấy rầy nhau, và hai ion đi lại trong lớp da dễ như nhau. Thuỷ tinh thật chỉ theo kết quả này một cách thô. Người ta gọi nó là phương trình Nikolsky và coi nó như một quy tắc từ kinh nghiệm [@wikipediaglasselectrode2026].
:::

Hãy so sánh @eq:wal-selectivity với phương trình Goldman. Dạng thì giống nhau: một ion tốt, cộng một số nhỏ nhân với một ion tồi. Lí do thì khác. Ở kia số nhỏ là một *tốc độ*, còn ở đây nó là một *cân bằng*.

Chừng nào $k\,a_{\ce{Na}}$ còn nhỏ thì chỉ $\ce{H+}$ là đáng kể. Mặt trong không bao giờ thay đổi, nên điện áp của cái bầu giảm 59,16 mV khi pH ở ngoài tăng 1, ở 25 °C. Máy đo chia cho số này. Ở 5 °C số ấy là 55,19 mV, và ở 60 °C là 66,10. Một cái máy không biết nhiệt độ thì chia cho một số sai.

Bạn có thể hỏi: $\ce{H+}$ có đi xuyên qua cả lớp thuỷ tinh không? Không. Nó chỉ ngồi xuống lớp da rồi lại đứng lên. Trong lúc bạn đọc số, một dòng điện rất nhỏ chạy qua cái bầu, và các ion $\ce{Na+}$ của thuỷ tinh chở nó, từng bước từ chỗ này sang chỗ kế tiếp [@wikipediaglasselectrode2026]. Vậy một loại ion làm ra điện áp, còn một loại ion khác chở dòng điện.

## Nó sai ở đâu {#sec:wal-glass-errors}

::: example ex:wal-glass-in-base (Một base mạnh)
Một dung dịch có pH 13 và 0,1 mol/L $\ce{Na+}$. Máy đo chỉ bao nhiêu với loại thuỷ tinh có $k = 10^{-12}$, và bao nhiêu với loại có $10^{-11}$? Lấy hoạt độ bằng nồng độ.

*Loại thứ nhất.* $a_{\ce{H}} + k\,a_{\ce{Na}} = 10^{-13} + 10^{-13} = 2\times10^{-13}$. Máy đo tưởng đó là $\ce{H+}$ và chỉ $-\lg(2\times10^{-13}) = 12{,}70$.

*Loại thứ hai.* $10^{-13} + 10^{-12} = 1{,}1\times10^{-12}$, và máy đo chỉ 11,96. Nó trượt cả một đơn vị.

*Chính hai loại ấy ở pH 7.* Ion sodium thêm vào một phần triệu, hoặc một phần trăm nghìn. Không ai thấy được.
:::

::: figure fig:wal-error-in-strong-base {fig=p7-08-error-in-strong-base width=1}
Số mà máy đo chỉ, vẽ theo pH thật, cho hai loại thuỷ tinh trong 0,1 mol/L ion sodium. Cả hai đều đúng cho đến pH 10. Trong base mạnh, loại thứ hai đứng yên. Tính ở 25 °C.
:::

Ở tận bên phải của @fig:wal-error-in-strong-base, điện cực đã đổi nghề. Nó không còn cảm nhận $\ce{H+}$ nữa. Nó cảm nhận ion sodium, và số chỉ đứng yên vì lượng ion sodium đứng yên. Người ta có thể cố ý làm ra loại thuỷ tinh như vậy. Khi ấy "cái sai" chính là phép đo, và ta có một điện cực cho ion sodium. Tập A7 gom những điện cực như thế lại.

Cái sai tăng theo lượng ion sodium hay lithium, và người ta thường thấy nó ở trên pH 12, khi có từ 0,1 mol/L những ion này. Ion potassium quấy rầy ít hơn. Trong acid mạnh, dưới khoảng pH 1, có một cái sai khác mà phương trình này không có [@wikipediaglasselectrode2026].

## Một câu hỏi dành cho đồng hồ {#sec:wal-high-resistance}

Thuỷ tinh dẫn điện kém, kể cả khi mỏng. Một cái bầu có từ 50 đến 150 megaôm [@wikipediaglasselectrode2026]. Lấy 100, rồi nối vào một vôn kế rẻ tiền có 10 megaôm. Cả hai đứng trong cùng một mạch, và điện áp chia ra cho chúng (@sec:sit-voltmeter). Đồng hồ nhận $10/110 = 9$ phần trăm. Trong 100 mV, nó chỉ 9.

Vậy máy đo pH là một cái thang chia độ bình thường đứng sau một đầu vào đặc biệt. Đầu vào ấy phải cho qua ít dòng điện đến mức thuỷ tinh không mất gì.

::: figure fig:wal-check-which-error {fig=p7-08-check-which-error width=1}
Cho câu hỏi 1. Bốn phép đo với loại thuỷ tinh có $k = 10^{-12}$.
:::

::: check chk:glass-that-feels-one-ion
1. Ở những hàng nào của @fig:wal-check-which-error số chỉ sai hơn 0,1? Sai về phía nào?
2. pH tăng từ 4 lên 9 ở 25 °C. Điện áp của thuỷ tinh thay đổi bao nhiêu milivôn, và theo chiều nào?
3. Có người cất cái bầu ở chỗ khô suốt một năm, và nó chỉ rất tệ. Phần nào của điện cực đã bị hại? Hãy dùng bức tranh về lớp da.
4. Điện cực thuỷ tinh giống khối gel của @sec:wal-two-rules ở điểm nào, và giống dây thần kinh ở điểm nào?
:::
