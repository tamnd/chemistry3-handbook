---
title: Trong đó có bao nhiêu?
source: content/F3-measurement-and-statistics-for-chemists/02-the-units-of-chemistry/03-how-much-is-in-it.md
source_hash: 6576b477
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy khuấy 100 g đường vào 100 g nước cho đến khi chất lỏng trong suốt. Trong Tập P2 bạn đã làm phép tính này trên giấy và thấy lượng si-rô ấy chiếm 162 mL [@cra2018, p. 166]. Bây giờ hãy hỏi bốn người xem si-rô đậm đến mức nào.

- Người đầu bếp nói 100 phần trăm, vì đường nhiều bằng nước.
- Người bán hàng nói 50 phần trăm, vì một nửa của thứ trong chai là đường.
- Người dược sĩ nói 62 phần trăm, vì cứ 100 mL thì có 62 g.
- Nhà hoá học nói 5 phần trăm, vì cứ hai mươi phân tử thì có một phân tử đường.

Không ai tính sai, và cả bốn người đều nói về cùng một chai. Vậy ai đúng? Người nào cũng đã làm một phép chia. Ở trên, ai cũng đặt đường. Chỗ khác nhau nằm dưới gạch phân số. Ở đó mỗi người đặt một thứ khác, và không ai nói đó là thứ gì.

## Hãy nhìn xuống dưới gạch phân số {#sec:usi-below-the-line}

Hãy viết mỗi câu trả lời thành một phân số có đơn vị, và thế là hết cãi nhau. @fig:usi-below-the-line có sáu phân số cho cùng một si-rô: bốn phân số ở trên và thêm hai phân số mà các nhà hoá học hay dùng.

::: figure fig:usi-below-the-line {fig=f3-02-below-the-line width=1}
Một si-rô gồm 100 g đường và 100 g nước, và sáu câu trả lời đúng. Đường luôn ở trên, tính bằng gam hoặc bằng mol. Thứ nằm dưới gạch phân số chính là câu hỏi mà ai đó đã đặt ra.
:::

Câu trả lời của người bán hàng dễ làm nhất, vì chỉ cần một chiếc cân.

::: definition def:usi-mass-fraction (Phần khối lượng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một hỗn hợp có khối lượng $m$, trong đó chất B có khối lượng $m_{\mathrm{B}}$. **Phần khối lượng** của B là
$$ w_{\mathrm{B}} = \frac{m_{\mathrm{B}}}{m}. $$ {#eq:usi-mass-fraction}
Dưới gạch phân số là *toàn bộ* hỗn hợp, kể cả B.
:::

Phần khối lượng có gam ở trên và gam ở dưới, nên không còn đơn vị nào. Si-rô có $w = 100/200 = 0{,}500$, và 50,0 phần trăm là một cách viết khác của con số này. Phần trăm chỉ có nghĩa là "nhân với 0,01", không hơn gì nữa. Đó không phải là đơn vị của đường, và nó không nói cái gì đã chia cho cái gì.

Bây giờ hãy nhìn các ô khác. Người đầu bếp đã chia cho nước chứ không chia cho toàn bộ, và con số kiểu ấy có thể vượt quá 100 phần trăm. Người dược sĩ đã lấy gam chia cho mililít, nên ở đó thậm chí không được dùng dấu phần trăm. Vẫn còn lại một đơn vị, và câu trả lời trung thực là 62 g trong 100 mL, hay \qty{617}{g/L}. Đó là [nồng độ khối lượng]{.idx}. Thói quen cũ vẫn còn, và bạn vẫn gặp: một túi dịch truyền ghi "0,9 % sodium chloride" có 900 mg trong mỗi 100 mL [@dailymed2024]. Nhà hoá học thì đếm, với mol ở trên và mol ở dưới. Đó là [phần mol]{.idx}. Con số này nhỏ, vì một phân tử đường nặng gấp 19 lần một phân tử nước. Hai ô cuối cũng có mol ở trên. Một ô có một lít dung dịch ở dưới, và đó là nồng độ mol của Tập P2, @eq:sol-concentration. Ô kia có một kilôgam *nước*. Nó tên là [nồng độ molan]{.idx}, và bạn sẽ cần đến khi một dung dịch đông đặc hay sôi.

Trên chai rượu vang bạn thấy cách thứ năm: "12 % vol". Ba chữ cái ấy nói cái gì ở trên và cái gì ở dưới: 12 mL cồn, đo riêng, trong 100 mL rượu. Đó là [phần thể tích]{.idx}. Có ba chữ ấy rồi thì dấu phần trăm đã có đủ những gì nó cần.

## Từ cái này sang cái kia {#sec:usi-from-one-to-the-other}

Trong sáu cách, cách nào tốt nhất? Điều đó tuỳ bạn dùng để làm gì. Phần khối lượng làm bằng cân, còn nồng độ là thứ mà pipette cần. Vì vậy bạn hay có cái này mà lại cần cái kia. Không cần quy tắc mới nào. Giữa gam và lít của dung dịch là khối lượng riêng, giữa gam và mol là khối lượng mol, và cả hai đều là hệ số loại thứ hai trong @sec:usi-two-sorts.

::: derivation der:usi-fraction-to-concentration (Từ phần khối lượng đến nồng độ) {lean="none: ba hệ số trên một dòng, và các đơn vị triệt tiêu"}
Hãy lấy một lít dung dịch. Khối lượng riêng $\rho$ cho biết lít này nặng bao nhiêu. Phần khối lượng cho biết bao nhiêu trong đó là B. Khối lượng mol $M$ cho biết như thế là bao nhiêu mol. Viết thành một dòng, với tên của mỗi thứ bên cạnh đơn vị:
$$ \frac{\rho\ \text{g dung dịch}}{\text{1 L dung dịch}}\times\frac{w\ \text{g B}}{\text{1 g dung dịch}}\times\frac{\text{1 mol B}}{M\ \text{g B}} = \frac{w\rho}{M}\ \frac{\text{mol B}}{\text{L dung dịch}}. $$
Gam dung dịch rời đi, rồi gam B rời đi. Cái còn lại là đơn vị của nồng độ, vậy
$$ c = \frac{w\,\rho}{M}. $$ {#eq:usi-fraction-to-concentration}
:::

::: example ex:usi-syrup (Si-rô, từ cân đến pipette)
Si-rô nặng 200 g và chiếm 162 mL, vậy khối lượng riêng là $\qty{200}{g}/\qty{0.162}{L} = \qty{1235}{g/L}$. Đường có 342,3 g/mol. Do đó
$$ c = \frac{\qty{0.500}{}\times\qty{1235}{g/L}}{\qty{342.3}{g/mol}} = \qty{1.80}{mol/L}. $$
@fig:usi-one-litre-of-syrup đi cùng con đường ấy theo từng bước.

**Thử lại bằng cách tính thẳng.** 100 g đường là $100/342{,}3 = 0{,}292$ mol. Trong 0,162 L, lượng ấy cho $0{,}292/0{,}162 = 1{,}80$ mol/L.
:::

::: figure fig:usi-one-litre-of-syrup {fig=f3-02-one-litre-of-syrup width=1}
Một lít si-rô, từ thể tích đến số mol đường. Mỗi mũi tên là một hệ số. Đơn vị dưới gạch phân số của nó là đơn vị của ô đứng trước.
:::

Nếu đem chai ra nắng thì sao? Chất lỏng ấm lên và nở ra. Đường không đi đâu, nước cũng không đi đâu, nên phần khối lượng giữ nguyên. Nhưng một lít bây giờ chứa ít đường hơn một chút, và cả hai loại nồng độ đều giảm. Với dung dịch loãng, nước quyết định giảm bao nhiêu: từ 20 lên 40 °C, một lít nước thành 1,006 L [@nistfluid2026]. Một dung dịch pha với 1000 mg trong một lít thì khi ấm chỉ còn 994 mg trong một lít (@fig:usi-bottle-in-the-sun). Ai viết một nồng độ thì nên ghi thêm nhiệt độ, còn ai muốn khỏi phụ thuộc vào nhiệt độ thì dùng cân.

::: figure fig:usi-bottle-in-the-sun {fig=f3-02-bottle-in-the-sun width=0.8}
Cùng một dung dịch, lúc mát và lúc ấm. Không có gì ra khỏi bình, nhưng phần nằm dưới vạch một lít bây giờ có ít chất tan hơn. Độ nở vẽ lớn hơn thật 20 lần. Dữ liệu cho nước: [@nistfluid2026].
:::

## Bao nhiêu phần trong một triệu {#sec:usi-parts-in-a-million}

Một lượng vết trong nước mà viết thành phân số thì có rất nhiều số không. Vì vậy người ta nhân với một triệu thay vì nhân với một trăm, và viết [ppm]{.idx}, phần triệu. Với phần tỉ, họ viết [ppb]{.idx}. Ý tưởng cũng giống phần trăm, và điểm yếu cũng vậy: bao nhiêu phần của *cái gì* trong một triệu phần của *cái gì*?

Với nước chỉ chứa những lượng vết thì có một câu trả lời tiện lợi. Một lít nặng khoảng một kilôgam, và một kilôgam có một triệu miligam:
$$ \qty{1}{mg/L} \approx \frac{\qty{1}{mg}}{\qty{1}{kg}} = \frac{\qty{1}{mg}}{\qty{1000000}{mg}} = 1\ \text{ppm theo khối lượng}. $$
Vì vậy một báo cáo về nước uống có thể ghi "mg/L" hay "ppm", và con số như nhau. Hãy nhớ dấu ≈ từ đâu mà có. Với si-rô, một lít nặng 1235 g, và ở đó 1 mg/L chỉ là 0,81 ppm.

Như thế là ít đến mức nào? @fig:usi-ppm-ladder thả một viên đường vào những lượng nước ngày càng lớn.

::: figure fig:usi-ppm-ladder {fig=f3-02-ppm-ladder width=1 interactive=ppm-ladder}
Một viên đường 4 g trong năm lượng nước, và phần khối lượng thu được. Mỗi bước trên thước là gấp mười lần. Bể bơi dài 50 m, rộng 25 m, sâu 2 m.
:::

Một phần triệu là một viên đường trong một bể bốn tấn. Nghe như chẳng có gì. Nhưng một thìa canh nước ấy, 15 g, vẫn có 15 µg đường, và đó là $2{,}6\times10^{16}$ phân tử. Một ppm là ít hay nhiều thì tuỳ vào chất và vào câu hỏi, chứ không bao giờ tuỳ vào những số không.

Với không khí thì câu trả lời tiện lợi không dùng được nữa. Lượng carbon dioxide trong không khí được ghi là 420 ppm [@williams2024], và ở đây các phần là *phân tử*: 420 trong một triệu phân tử không khí khô, như ở Tập P2, @sec:eqp-per-meg. Phân tử $\ce{CO2}$ có 44,01 g/mol, còn trung bình của không khí là 28,97 g/mol. Vì vậy tính theo khối lượng thì phần ấy lớn hơn:
$$ 420\times\frac{\qty{44.01}{}}{\qty{28.97}{}} = 638\ \text{phần triệu của khối lượng}. $$
Với helium thì ngược lại, vì helium nhẹ. @fig:usi-ppm-in-two-directions có cả hai. Ai lẫn lộn hai loại ppm thì với khí này sai một nửa, với khí kia sai bảy lần.

::: figure fig:usi-ppm-in-two-directions {fig=f3-02-ppm-in-two-directions width=1}
Hai khí trong không khí tính theo phần triệu, một lần đếm phân tử và một lần theo khối lượng. (a) Carbon dioxide nặng hơn không khí. (b) Helium nhẹ hơn. Hai hình có thang đo khác nhau. Dữ liệu: [@williams2024].
:::

::: pitfall
Các chữ ppm, ppb và ppt tuỳ thuộc vào ngôn ngữ. "Billion" trong tiếng Anh là $10^9$, còn trong tiếng Đức hay tiếng Pháp thì cùng từ ấy là $10^{12}$. Và ppt thì người này đọc là phần nghìn tỉ, người khác đọc là phần nghìn. Vì lí do này, bản hướng dẫn của NIST không chấp nhận cả ba cách viết [@thompson2008, Section 7.10.3]. Nếu bạn viết µg/kg hay µmol/mol thì ai cũng biết cái gì ở trên và cái gì ở dưới.
:::

Bây giờ hãy trở lại với bốn người kia. "50 phần trăm" không sai, và ba câu còn lại cũng không sai. Chúng chưa xong. Một tỉ phần gồm ba thứ: một con số, cái ở trên và cái ở dưới. Khi đọc một tỉ phần, hãy hỏi thứ còn thiếu. Khi viết một tỉ phần, hãy ghi đủ, dù điều đó có vẻ hiển nhiên đến mức không cần nói.

::: check chk:how-much-is-in-it
1. Bạn khuấy 25 g muối vào 100 g nước. Phần khối lượng của muối là bao nhiêu? Nếu chia cho nước thì bạn được câu trả lời sai nào?
2. Trên chai ghi "giấm, 5 % acid". Hãy viết hai câu hỏi mà bạn sẽ hỏi người làm ra nó.
3. Một con sông có 12 mg/L chloride. Đó là bao nhiêu ppm theo khối lượng? Bạn có trả lời như thế cho nước biển không, khi mà một lít nước biển nặng 1,025 kg?
4. Rót si-rô từ một chai đầy ra hai chai, mỗi chai một nửa. Trong sáu con số ở @fig:usi-below-the-line, những con số nào thay đổi?
5. Bạn để chai mở nắp trên bàn một tuần, và một phần nước bay vào không khí. Bây giờ những con số nào trong sáu con số ấy thay đổi?
:::
