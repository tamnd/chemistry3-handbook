---
title: Thứ tự ra đi
source: content/E4-geochemistry/09-weathering/03-the-order-of-going.md
source_hash: e41e3e13
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba hạt nằm trong cùng một thứ nước mưa. Một hạt hết sau hai tháng, một hạt thấy các thời kì băng hà đến rồi đi. Chưa ai ngồi chờ hạt thứ hai. Vậy làm sao có người biết được?

## Tốc độ cho mỗi mét vuông {#sec:wea-rate}

Bạn không chờ được đến lúc kết thúc, nhưng có thể nắm được lúc bắt đầu. Một nhà hoá học cho bột của một khoáng vật vào cốc có nhiều nước, pH đã biết, rồi khuấy. Chị biết bề mặt của bột là bao nhiêu mét vuông. Thỉnh thoảng chị đo xem trong nước đã có bao nhiêu khoáng vật ấy. Nước nhiều đến mức không bao giờ gần no, tức là gần bão hoà. Kết quả là một *tốc độ hoà tan* $k_\mathrm{r}$: số mol rời khỏi một mét vuông trong một giây.

Người ta đã đo như thế với nhiều khoáng vật, ở nhiều pH và nhiều nhiệt độ. Năm 2004, hai nhà địa hoá học gom các phép đo lại và viết cho mỗi khoáng vật một công thức [@palandri2004]:
$$ k_\mathrm{r} = k_\mathrm{a}\,\mathrm{e}^{-\frac{E_\mathrm{a}}{R}\left(\frac1T-\frac1{T_{25}}\right)}\,10^{-n\,\mathrm{pH}} + k_\mathrm{n}\,\mathrm{e}^{-\frac{E_\mathrm{n}}{R}\left(\frac1T-\frac1{T_{25}}\right)} . $$ {#eq:wea-rate}
Hai lối đi song song. Ở lối thứ nhất, *lối acid*, ion hydrogen tham gia, nên lối này nhanh lên khi pH giảm. Lối thứ hai, *lối trung tính*, chỉ cần nước. Ở 25 °C, khi $T = T_{25}$, cả hai hàm mũ đều bằng 1. Nhiều khoáng vật còn có lối thứ ba trong base mạnh, nhưng với mưa thì không cần đến nó. Với calcite, lối thứ ba lại đi cùng carbon dioxide. Với lượng carbon dioxide ít ỏi của không khí, nó chỉ thêm khoảng 5 phần trăm, nên ta bỏ qua.

| Khoáng vật | $\log k_\mathrm{a}$ | $n$ | $\log k_\mathrm{n}$ | $E_\mathrm{n}$, kJ/mol | $\log k_\mathrm{r}$ ở pH 5,6 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Calcite | −0,30 | 1,000 | −5,81 | 23,5 | −5,55 |
| Anorthite | −3,50 | 1,411 | −9,12 | 17,8 | −9,12 |
| Labradorite | −7,87 | 0,626 | −10,91 | 45,2 | −10,78 |
| Andesine | −8,88 | 0,541 | −11,47 | 57,4 | −11,34 |
| Oligoclase | −9,67 | 0,457 | −11,84 | 69,8 | −11,69 |
| Biotite | −9,84 | 0,525 | −12,55 | 22,0 | −12,35 |
| Feldspar kali | −10,06 | 0,500 | −12,41 | 38,0 | −12,28 |
| Albite | −10,16 | 0,457 | −12,56 | 69,8 | −12,33 |
| Muscovite | −11,85 | 0,370 | −13,55 | 22,0 | −13,40 |
| Thạch anh | | | −13,34 đến −13,99 | 88 đến 90 | −13,34 đến −13,99 |

Table: Tốc độ hoà tan trong phòng thí nghiệm, tính bằng mol/(m² s), ở 25 °C. Năm cột đầu lấy từ [@palandri2004], cột cuối tính bằng @eq:wea-rate. Labradorite, andesine và oligoclase nằm giữa anorthite, feldspar có calcium, và albite, feldspar có natri.

Hãy nhìn cột cuối. Từ calcite đến thạch anh, nó giảm khoảng tám đơn vị. Đó là một hệ số một trăm triệu.

## Đời của một hạt {#sec:wea-life-of-a-grain}

Tốc độ cho một mét vuông thì khó hình dung. Đời của một hạt dễ hình dung hơn, và chỉ một bước là đi từ điều này đến điều kia.

::: derivation der:wea-life (Một hạt tròn tồn tại bao lâu) {lean="none: một lớp mất đi với tốc độ đều và một phép chia, các bước có trong bài"}
Trong một khoảng thời gian ngắn $\Delta t$, một lượng $k_\mathrm{r}\,\Delta t$ rời khỏi mỗi mét vuông. Một mol có thể tích $V_\mathrm{m}$. Vậy bề mặt lùi vào trong một đoạn
$$ \Delta x = k_\mathrm{r}V_\mathrm{m}\,\Delta t . $$
Trong đó không có kích thước của hạt. Bề mặt của hạt to và bề mặt của hạt nhỏ lùi vào nhanh như nhau, tính bằng milimét cho mỗi nghìn năm. Hạt hết khi bề mặt đã đi từ ngoài vào đến tâm, qua quãng đường $d/2$:
$$ t = \frac{d}{2\,k_\mathrm{r}V_\mathrm{m}} . $$ {#eq:wea-life}
:::

::: example ex:wea-life-of-a-grain (Hai tháng và nhiều triệu năm)
*Câu hỏi.* Một hạt calcite và một hạt thạch anh, mỗi hạt có đường kính 1 mm, tồn tại bao lâu ở 25 °C và pH 5,6?

*Lời giải.* Calcite có $V_\mathrm{m} = \qty{36.9e-6}{m^3/mol}$ và $k_\mathrm{r} = 10^{-5{,}55} = \qty{2.81e-6}{mol/(m^2 s)}$:
$$ t = \frac{\qty{1e-3}{m}}{2\times\qty{2.81e-6}{mol/(m^2 s)}\times\qty{36.9e-6}{m^3/mol}} = \qty{4.8e6}{s} , $$
tức là 56 ngày. Thạch anh có $V_\mathrm{m} = \qty{22.7e-6}{m^3/mol}$ và, theo hai loạt thí nghiệm, $\log k_\mathrm{r} = -13{,}34$ hoặc $-13{,}99$. Cùng bước tính ấy cho $\qty{4.8e14}{s}$ hoặc $\qty{2.2e15}{s}$, tức là 15 hoặc 68 triệu năm.

*Kiểm tra.* Hai tốc độ khác nhau một hệ số từ $10^{7{,}8}$ đến $10^{8{,}4}$, và hai đời hạt phải khác nhau khoảng cùng hệ số ấy. Mười lăm triệu năm là $\qty{5.5e9}{d}$, chia cho 56 ngày được $10^{8{,}0}$. Thể tích mol nhỏ hơn của thạch anh giải thích chỗ lệch nhỏ.

*Điều này có nghĩa là:* hai loạt thí nghiệm cẩn thận về thạch anh khác nhau hơn bốn lần. Một con số như thế tốt nhất cũng chỉ đúng đến một chữ số. Bạn được phép nói "hàng chục triệu năm", và chỉ thế thôi.
:::

::: figure fig:wea-ladder {fig=e4-09-ladder-of-lives width=1}
Đời của mười một hạt cỡ 1 mm trong cốc nước có pH 5,6 ở 25 °C. Olivine được thêm vào từ cùng một nguồn. Đoạn gạch đứt ở cuối vạch của thạch anh cho thấy hai loạt thí nghiệm cách nhau bao xa. Mỗi bước của thang là gấp mười lần. Tính từ tốc độ đo trong phòng thí nghiệm [@palandri2004].
:::

Công thức này có một cách dùng đơn giản. Kích thước còn một nửa thì đời còn một nửa, và một hạt 0,1 mm tồn tại bằng một phần mười của hạt 1 mm. Đó là lí do băng giá giúp cho acid khi nó làm vỡ đá.

::: figure fig:wea-half-size {fig=e4-09-half-the-size-half-the-life width=1}
Đời của hạt theo kích thước, với ba khoáng vật trong cốc. Trên các trục chia theo luỹ thừa của mười, ba đường thẳng song song, vì trong @eq:wea-life kích thước có số mũ bằng một.
:::

*Đường kính* của hạt giảm đều. Thể tích thì không. Nó đi theo luỹ thừa bậc ba của đường kính, nên một nửa thể tích đã mất chỉ sau một phần năm đời hạt, còn mẩu cuối cùng thì cứ thong thả.

::: figure fig:wea-shrinks {fig=e4-09-a-grain-gets-smaller interactive=wea-a-grain-gets-smaller width=1}
Đường kính của ba hạt 1 mm theo thời gian, trong cốc ở pH 5,6 và 25 °C. Các đường đều thẳng, vì bề mặt lùi vào với cùng một tốc độ cho đến hết.
:::

## Một khối granite, ba thời điểm {#sec:wea-one-granite}

Hãy lấy các khoáng vật của một khối granite cùng một lúc. Khoáng vật nào còn đó sau một mùa, sau 10 000 năm, sau một triệu năm?

::: figure fig:wea-granite-over-time {fig=e4-09-granite-over-time interactive=wea-granite-over-time width=1}
Phần còn lại của mỗi khoáng vật khi các hạt 1 mm nằm trong cốc. Sau một mùa, chưa có gì xảy ra. Sau 10 000 năm, andesine còn một phần ba. Sau một triệu năm chỉ còn thạch anh và một ít muscovite. Đất sét sinh ra không được vẽ thành hạt. Kết quả tính.
:::

::: misconception mis:wea-stones-do-not-change (Đá không thay đổi)
*"Đá là thứ luôn giữ nguyên như cũ."* Trong một mùa bạn không thấy gì đổi khác, và trong một đời người cũng gần như không. Trong một triệu năm, chiếc cốc chỉ để lại của khối granite một ít thạch anh và một chút mica nhạt màu (@sec:wea-one-granite). Đời người quá ngắn để ngồi xem, nên ta gọi là "mãi mãi" điều chỉ là chậm.
:::

Bây giờ khe đá dưới bậc nhà thờ đã dễ hiểu. Feldspar của granite xù xì và yếu đi trước, rồi buông lỏng những gì nó giữ. Thạch anh rơi ra gần như nguyên vẹn. Bậc đá xù xì không phải vì thạch anh đã tan. Các hàng xóm của nó đã đi mất.

## Vì sao theo thứ tự này? {#sec:wea-why-this-order}

Hãy chỉ nhìn các feldspar. Từ anorthite qua labradorite, andesine, oligoclase đến albite, đời hạt tăng từ 200 lên 340 000 năm. Cả năm có cùng một bộ khung. Chúng khác nhau ở chỗ bao nhiêu silicon trong khung đã được thay bằng nhôm: một nửa ở anorthite, một phần tư ở albite.

Một hình dung đơn giản giải thích được nhiều. Acid mở các liên kết giữa *nhôm* và oxygen dễ hơn các liên kết giữa silicon và oxygen. Trong anorthite, hàng xóm của mỗi nguyên tử silicon chỉ toàn là nhóm nhôm. Khi các nhóm ấy bị lấy ra, silicon không còn gì để bám vào, và nó cũng đi. Trong albite, sau khi nhôm đi hết vẫn còn những chuỗi silicon và oxygen. Trong thạch anh không có chút nhôm nào, và mọi liên kết đều thuộc loại mạnh.

Năm 1938, S. S. Goldich tìm thấy cùng thứ tự ấy ngoài thực địa, từ các lớp đất và đá nằm bên dưới: trước hết là olivine và plagioclase nhiều calcium, rồi các khoáng vật sẫm màu và plagioclase nhiều natri, rồi feldspar kali, muscovite, và cuối cùng là thạch anh [@wikipediagoldich2026]. Ông nhận ra đó cũng là thứ tự các khoáng vật kết tinh trong một khối đá nóng chảy đang nguội. Thứ gì sinh ra ở nhiệt độ cao nhất thì xa lạ nhất với nước lạnh.

Cốc và thực địa cho cùng một thứ tự, với một ngoại lệ mà bạn tìm được trong bảng. Trong cốc, biotite, feldspar kali và albite sát nhau đến mức thứ tự của chúng tuỳ vào pH và vào mẫu. Không có định luật nào ẩn trong đó.

::: figure fig:wea-check-next {fig=e4-09-check-which-goes-next width=1}
Ba hạt với tốc độ và kích thước của chúng. Thể tích mol của cả ba là 100 cm³/mol. Hạt nào đi trước?
:::

::: check chk:wea-the-order-of-going
1. Hãy tính đời của ba hạt trong @fig:wea-check-next và cho biết thứ tự.
2. Trong 1000 năm, bề mặt của một hạt andesine lùi vào bao nhiêu micrômét? Với kích thước 1 mm, nó tồn tại 34 000 năm.
3. Một người bạn nói: "Hạt to được che chở ở bên trong, nên bề mặt của nó lùi vào chậm hơn." Dòng nào của @der:wea-life trả lời câu này?
4. Cát ở bãi biển thường gần như chỉ có thạch anh. Hãy nêu một lí do thuộc về lực và một lí do thuộc về phản ứng.
:::
