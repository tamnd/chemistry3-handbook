---
title: Tám nguyên tử trong một khối lập phương
source: content/P1-general-chemistry-the-structure-of-matter/02-counting-by-weighing/06-eight-atoms-in-a-cube.md
source_hash: 0fe42b7b
translator: agent:vi-2026-12
reviewed_by: ""
---

Nền một gian bếp rộng có bao nhiêu viên gạch? Bạn không phải đếm. Đo một viên gạch, đo nền bếp, rồi chia.

Viên pin đã cho số hạt trong một mol chính xác đến 3 phần trăm. Cách tốt nhất mà người ta tìm được lại chính là cách đếm gạch. Nền nhà là một tinh thể silicon. Còn viên gạch là một khối lập phương nhỏ đến mức 1,8 triệu khối xếp cạnh nhau mới được một milimét.

Trước khi đọc tiếp, bạn hãy chọn. Muốn chắc chắn tám chữ số thì phải đo cái gì chính xác nhất: tinh thể nặng bao nhiêu, tinh thể to bao nhiêu, hay một khối nhỏ to bao nhiêu?

## Viên gạch làm bằng nguyên tử

Trong chất khí, các phân tử bay lung tung, và bạn chỉ nói được trung bình có bao nhiêu. Trong tinh thể, các nguyên tử đứng có trật tự, và trật tự ấy lặp lại. Vậy có một khối nhỏ nhất mà khi xếp chồng nhiều bản của nó thì được cả tinh thể. Khối ấy gọi là [ô mạng cơ sở]{.idx}, nói gọn là ô mạng. Với silicon, ô mạng là một khối lập phương.

@fig:mol-silicon-cell vẽ ô mạng ấy. Trong hình bạn chỉ ra được 18 nguyên tử. Nhưng phần lớn không thuộc riêng khối này. Nguyên tử ở đỉnh là của chung tám khối gặp nhau tại đó, nên chỉ một phần tám thuộc về khối của ta. Nguyên tử trên mặt thì một nửa nằm ở khối bên cạnh. Bốn nguyên tử bên trong hoàn toàn là của ta. Bên phải là phép cộng: một ô mạng có *tám* nguyên tử.

::: figure fig:mol-silicon-cell {fig=p1-02-silicon-cell width=1}
Ô mạng của silicon. (a) 18 nguyên tử chạm vào khối lập phương. Chúng được vẽ nhỏ để bạn nhìn thấy khoảng giữa. Những thanh xám nối các nguyên tử kề nhau. (b) Phần thuộc về khối này, khi mỗi nguyên tử chung được chia cho các khối cùng giữ nó.
:::

Nếu bạn không tin mấy phần tám, hãy dịch khối lập phương đi một chút: lên trên, sang phải và về phía sau. Bây giờ các đỉnh nằm ở chỗ trống, và không nguyên tử nào nằm trên biên. Bên trong có tám nguyên tử nguyên vẹn. Bạn đếm được chúng trong @fig:mol-slide-the-cube.

::: figure fig:mol-slide-the-cube {fig=p1-02-slide-the-cube width=1}
Cùng một tinh thể, cắt theo hai cách. (a) Khối lập phương của @fig:mol-silicon-cell. (b) Khối đã dịch đi một phần tám cạnh theo cả ba hướng. Trong số các nguyên tử ở ngoài, hình chỉ vẽ những nguyên tử của ô cũ.
:::

Cạnh của khối lập phương là $a = 0{,}5431$ nm. Người ta đo nó bằng tia X. Bước sóng của tia X ngắn chừng bằng khoảng cách giữa hai lớp nguyên tử, nên với chúng, tinh thể là một cây thước có vạch đủ sít.

## Từ khối lập phương đến mol

Bây giờ làm như với gạch. Nền nhà là một mol silicon, và ta cần thể tích của nó. Cân và thước cho khối lượng riêng $\rho$, tức khối lượng của mỗi xentimét khối. Khối lượng của một mol là $M$. Vậy một mol chất rắn chiếm thể tích $M/\rho$. Trong đó xếp được bao nhiêu khối lập phương?

::: derivation der:mol-silicon (Số hạt trong một mol, từ một tinh thể) {lean="none: thương của hai thể tích đo được"}
Một mol chất rắn có thể tích
$$ V_\mathrm{m} = \frac{M}{\rho}. $$
Một ô mạng có thể tích $a^3$. Vậy một mol có $V_\mathrm{m}/a^3$ ô mạng, và vì mỗi ô có tám nguyên tử nên
$$ N_\mathrm{A} = \frac{8\,V_\mathrm{m}}{a^3} = \frac{8\,M}{\rho\,a^3}. $$ {#eq:mol-silicon}
:::

Có phải ta đang đi vòng tròn không? Muốn tìm số hạt trong một mol thì cần khối lượng của một mol. Nhưng bạn biết được $M$ mà không cần con số ấy. Máy đo phổ khối lượng so khối lượng nguyên tử silicon với nguyên tử carbon, và cho khối lượng của nó tính bằng u. Một mol có đúng những chữ số ấy, tính bằng gam.

::: example ex:mol-silicon (Với các con số trong bảng của sách giáo khoa)
Silicon có khối lượng riêng \qty{2.33}{g/cm^3} [@pubchem2026] và khối lượng mol 28,085 g/mol. Cạnh ô mạng là \qty{5.431e-8}{cm}, nên một ô có thể tích
$$ a^3 = (\qty{5.431e-8}{cm})^3 = \qty{1.602e-22}{cm^3}. $$
Một mol silicon chiếm
$$ V_\mathrm{m} = \frac{\qty{28.085}{g/mol}}{\qty{2.33}{g/cm^3}} = \qty{12.05}{cm^3/mol}, $$
tức một khối lập phương cạnh 2,3 cm. Số nguyên tử trong đó là
$$ N_\mathrm{A} = \frac{8 \times \qty{28.085}{g/mol}}{\qty{2.33}{g/cm^3} \times (\qty{5.431e-8}{cm})^3} = \qty{6.02e23}{mol^{-1}}. $$
:::

Bốn con số và một dòng tính, thế mà hơn hẳn viên pin của ta. Cách dùng pin phải nhờ một chất khí thay đổi theo thời tiết và có thể sủi bọt đi mất. Tinh thể thì đứng yên. Vì thế khi cần những chữ số cuối cùng, người ta tìm đến nó.

## Vật tròn nhất

Muốn có tám chữ số thì cần gì? Cần một khối silicon mà bạn tìm được thể tích đến tám chữ số. Khối lập phương không hợp, vì cạnh của nó dễ mẻ. Quả cầu không có cạnh. Nếu nó tròn thật thì chỉ một độ dài, là đường kính, đã cho ra thể tích.

Vậy là các viện ở Nhật Bản, Đức, Italia và Hoa Kì, cùng viện quốc tế gần Paris, đã làm chung với hai quả cầu silicon. Mỗi quả nặng chừng bằng một lít nước [@azuma2015]. Cả hai được cắt từ cùng một tinh thể rồi đánh bóng nhiều lần. Cuối cùng, đường kính của quả thứ nhất đo theo mọi hướng chỉ chênh nhau không quá 70 nm. Hãy phóng quả cầu ấy to bằng Trái Đất. Khi đó đường kính theo hướng này và theo hướng kia chênh nhau chưa đến 10 m. @fig:mol-silicon-ball cho thấy người ta đã hỏi quả cầu những gì.

::: figure fig:mol-silicon-ball {fig=p1-02-silicon-ball width=1}
Bốn câu hỏi cho một quả cầu, và bốn câu trả lời. Các con số là của quả thứ nhất, đã làm tròn [@azuma2015, Table 12]. Lớp vỏ oxide được vẽ dày hơn thật rất nhiều.
:::

Câu nào trong bốn câu cũng có một chỗ khó mà bảng trong sách giáo khoa không cho thấy.

- *Đường kính.* Ánh sáng laser đo nó. Với quả thứ nhất, người ta đo theo 1450 hướng.
- *Lớp vỏ.* Để trong không khí, silicon tự phủ một lớp oxide, và trên đó còn một màng nước và chất bẩn. Lớp vỏ này chỉ dày chừng 2 nm, nhưng nó cũng có khối lượng. Đó là 78 phần triệu gam, và người ta biết nó chính xác đến 10 phần triệu gam. Với quả cầu 1 kg, sai số ấy là một phần trăm triệu, nên nó đụng đến chữ số thứ tám.
- *Ô mạng.* Không tinh thể nào hoàn hảo. Chỗ này thiếu một nguyên tử, chỗ kia một nguyên tử carbon ngồi vào chỗ của silicon. Mỗi khuyết tật làm khối lượng hay kích thước ô mạng quanh nó thay đổi một chút. Người ta đã đếm các khuyết tật và hiệu chỉnh kết quả theo chúng.
- *Nguyên tử.* Silicon trong tự nhiên có nguyên tử với ba khối lượng, chừng 28, 29 và 30 u. Chương 4 nói vì sao. Tỉ lệ pha trộn ở mỗi hòn đá một khác, nên các bảng chỉ nói được rằng $M$ nằm giữa 28,084 và 28,086 g/mol. Với hai quả cầu này, người ta đã lấy đi gần hết các nguyên tử nặng từ trước. Silicon như thế có $M = 27{,}976\,970\,09$ g/mol.

Bạn có thấy ý cuối nói gì không? Với silicon thường thì cái cân tốt nhất thế giới cũng không giúp được. Giới hạn nằm ở vật liệu.

::: check chk:eight-atoms-in-a-cube
1. Có người đếm 18 nguyên tử cho mỗi ô mạng, vì trong hình có 18. Với các con số trong sách giáo khoa, số hạt trong một mol sẽ ra bao nhiêu?
2. Ô mạng của sắt có một nguyên tử ở mỗi đỉnh và một nguyên tử ở giữa. Bao nhiêu nguyên tử thuộc về ô mạng?
3. Một khối lập phương silicon có cạnh 1,00 cm. Nó có bao nhiêu ô mạng, và bao nhiêu nguyên tử?
4. Vì sao quả cầu và tinh thể đặt trong tia X phải có cùng nhiệt độ?
:::

## Hãy tự đếm

**Một bài thực hành trên giấy.** Bạn cần các bảng dưới đây và một máy tính hiện được ít nhất mười chữ số, hoặc một bảng tính. Máy tính trong điện thoại là đủ. Một chương trình đã lấy các con số từ những bài báo, và chưa có người nào làm bài này.

Câu hỏi rất đơn giản. Số hạt trong một mol là bao nhiêu, và bạn tin được mấy chữ số của nó?

::: lab lab:mol-silicon (Đếm nguyên tử trong một quả cầu) {kind=data data=silicon-cell}

**Hai quả cầu.** Lớp vỏ oxide đã được trừ đi, và mọi giá trị đều ứng với 20 °C và chân không [@azuma2015, Table 12]. Số trong ngoặc là độ không đảm bảo của những chữ số cuối, vậy 359(11) nghĩa là ở chỗ ấy có $359 \pm 11$.

| Đại lượng | Quả thứ nhất | Quả thứ hai |
| --- | --- | --- |
| Khối lượng $m$, g | 999,698 359(11) | 999,401 250(16) |
| Thể tích $V$, cm³ | 430,891 2891(69) | 430,763 2225(65) |
| Cạnh $a$, $10^{-8}$ cm | 5,430 996 219(10) | 5,430 996 168(11) |
| Khối lượng mol $M$, g/mol | 27,976 970 09(15) | 27,976 970 09(15) |

**Các sai số.** Những phần này là của quả thứ nhất, tính bằng phần tỉ của kết quả [@azuma2015, Table 13].

| Phần | Sai số | Phần | Sai số |
| --- | --- | --- | --- |
| khối lượng mol | 5 | thể tích | 16 |
| ô mạng | 5 | khối lượng | 4 |
| lớp vỏ | 10 | khuyết tật trong tinh thể | 3 |

**Việc của bạn.**

1. **Quả thứ nhất.** Tính $\rho = m/V$, rồi tính $N_\mathrm{A}$ từ @eq:mol-silicon. Giữ lại mọi chữ số bạn có.
2. **Quả thứ hai.** Làm y như vậy. Hai kết quả khác nhau từ chữ số nào?
3. **Trung bình.** So trung bình của hai kết quả với con số được ấn định năm 2018, và với $5{,}99\times10^{23}$ của @sec:electrons-that-count-for-us.
4. **Silicon thường.** Lấy $a = 5{,}431\,020\,511\times10^{-8}$ cm, giá trị của silicon tự nhiên [@codata2022]. Khối lượng riêng là 2,33 g/cm³, nên nó có thể nằm bất cứ đâu từ 2,325 đến 2,335. Mấy chữ số của $N_\mathrm{A}$ là chắc? Sau đó giả sử có người cho bạn khối lượng riêng hoàn hảo. Khối lượng mol, với khoảng từ 28,084 đến 28,086 g/mol, làm hỏng chữ số nào?
5. **Một phần triệu.** Kéo dài cạnh ô mạng của quả thứ nhất thêm một phần triệu rồi tính lại. $N_\mathrm{A}$ xê dịch bao nhiêu? Hãy nói vì sao trước khi xem phần dưới.
6. **Bảng kê.** Cộng bình phương của sáu sai số rồi lấy căn, như trong @eq:mol-budget. Phần nào chiếm hơn một nửa tổng các bình phương? Nếu phần ấy giảm một nửa thì sai số chung còn bao nhiêu?
7. **Đây có phải là phép thử không?** Một bảng hằng số cho thể tích một mol silicon tự nhiên là $V_\mathrm{m} = 12{,}058\,831\,99(60)$ cm³/mol [@codata2022]. Thay nó vào @eq:mol-silicon cùng với cạnh ở bước 4. Kết quả đáng kinh ngạc. Có nên tin nó không? Hãy tìm câu trả lời bằng cách nghĩ xem người ta lấy đâu ra $V_\mathrm{m}$ ấy.
8. **Trong quả cầu có bao nhiêu?** Tìm số nguyên tử trong quả thứ nhất. Rồi tìm xem có bao nhiêu ô mạng xếp cạnh nhau dọc theo đường kính, từ bên này sang bên kia.

:::

## So sánh

Hãy làm xong phần của mình trước. Đây là kết quả của chúng tôi, do một chương trình nhỏ tính từ bảng.

- **Bước 1 và 2.** Hai khối lượng riêng là 2,320 070 94 và 2,320 070 98 g/cm³. Quả thứ nhất cho $6{,}022\,140\,72\times10^{23}$, quả thứ hai cho $6{,}022\,140\,80\times10^{23}$. Chúng khớp nhau ở bảy chữ số, và lệch nhau 14 phần tỉ.
- **Bước 3.** Trung bình là $6{,}022\,140\,76\times10^{23}$. Đó là đúng những chữ số được ấn định năm 2018. Các tác giả cho trung bình một sai số là 12 ở hai chữ số cuối, nên khớp ở *mọi* chữ số thì cũng có phần may. Viên pin cho kết quả thấp hơn 0,5 phần trăm, và sai số của nó là 3,3 phần trăm, gấp 1,6 triệu lần sai số của quả cầu (@fig:mol-silicon-budget).
- **Bước 4.** Khối lượng riêng từ 2,325 đến 2,335 thì kết quả nằm giữa 6,007 và 6,033. Vậy hai chữ số đầu, 6,0, là chắc, chữ số thứ ba thì không. Khối lượng mol gây hại muộn hơn, ở chữ số thứ tư sau dấu phẩy: hai đầu khoảng của nó cho hai kết quả lệch nhau $0{,}0004\times10^{23}$. Đó là bức tường người ta gặp phải trước khi silicon được làm tinh khiết.
- **Bước 5.** $N_\mathrm{A}$ giảm ba phần triệu, còn $6{,}022\,122\,65\times10^{23}$. Cạnh có mặt ba lần, mỗi hướng một lần.
- **Bước 6.** Căn của 431 là 20,8. Thể tích chiếm 256 trong 431, tức 59 phần trăm. Nếu sai số của nó giảm một nửa thì sai số chung giảm từ 20,8 xuống 15,5. Lớp vỏ, thứ chẳng ai nhìn thấy, đứng thứ hai.
- **Bước 7.** Bạn được $6{,}022\,140\,76\times10^{23}$, đúng đến chữ số cuối cùng. Nhưng bảng này là của năm 2022, mà từ năm 2019 con số đã được ấn định. Vậy không ai cân để có $V_\mathrm{m}$. Nó được tính ra từ $N_\mathrm{A}\,a^3/8$. Bạn vừa làm ngược lại phép nhân của người khác. Nhìn các sai số cũng thấy điều đó. Sai số của $V_\mathrm{m}$ gấp ba lần sai số của $a$, và chẳng có gì cộng thêm cho cái cân.
- **Bước 8.** Quả cầu có 35,73 mol, tức $2{,}15\times10^{25}$ nguyên tử. Đường kính của nó là 93,71 mm, và 173 triệu ô mạng xếp dọc theo đó.

::: figure fig:mol-silicon-budget {fig=p1-02-silicon-budget width=1}
Sai số từ đâu ra. Mỗi thanh là tổng các bình phương, cắt thành từng phần. Với viên pin cũng như với quả cầu, thể tích chiếm phần lớn nhất. Nhưng sai số chung của quả cầu nhỏ hơn 1,6 triệu lần [@azuma2015, Table 13].
:::

Thế còn câu hỏi bạn đã chọn ở đầu mục? Đáp án là kích thước của tinh thể. Hãy xem điều đó nghĩa là gì ở bước 8. Sai số 16 phần tỉ ở thể tích ứng với sai số 5 phần tỉ ở đường kính, tức 0,5 nm. Người ta biết đường kính quả cầu chính xác đến *một ô mạng*, trên 173 triệu ô.

**Khi nào tin được một con số?** Bước trông đẹp nhất, bước 7, chẳng đáng gì. Nó trả lại điều mà người khác đã bỏ vào. Hai quả cầu đáng tin hơn nhiều. Nhưng ngay cả chúng cũng không hoàn toàn độc lập, vì chúng ra từ cùng một tinh thể, và một phép đo ô mạng dùng cho cả hai. Vậy hãy nhìn thêm những người đã làm theo cách khác hẳn. @fig:mol-number-through-time có các giá trị của hơn một trăm năm.

::: figure fig:mol-number-through-time {fig=p1-02-number-through-time width=1}
Số hạt trong một mol. Trên: giá trị năm 1910 của Perrin, tìm từ những hạt nhỏ trong nước [@perrin1910], và viên pin của ta. Dưới: một mẩu rất ngắn của chính cây thước ấy. "Mọi cách" là các giá trị mà một uỷ ban rút ra từ tất cả những phép đo tốt thời đó [@codata2022]. Các thanh là sai số được công bố [@azuma2015; @andreas2011]. Đường nét đứt là con số ngày nay.
:::

Hãy nhìn các thanh của năm 1998, 2006, 2010 và 2014. Chúng không chạm đến đường nét đứt, và cả bốn đều lệch về cùng một phía. Những người ấy rất cẩn thận, vậy mà giá trị thật vẫn nằm ngoài sai số của họ. Sai số công bố theo kiểu này vốn chỉ hứa đúng trong khoảng hai trên ba trường hợp. Hơn nữa, nó chỉ gồm những gì mà tác giả đã nghĩ tới.

Con số đã được ấn định rồi thì quả cầu silicon còn dùng làm gì? Bây giờ người ta dùng nó theo chiều ngược lại. Hãy đếm nguyên tử của nó bằng thước và tia X, nhân với khối lượng một nguyên tử, và bạn biết khối lượng của nó mà không cần một quả cân nào khác để so. Trong chương này bạn đếm bằng cách cân. Quả cầu này thì được cân bằng cách đếm.

## Thay đổi một điều

- Muối ăn có bốn cặp ion trong mỗi ô mạng, và ô mạng là một khối lập phương. Khối lượng riêng của nó là 2,17 g/cm³ [@pubchem2026]. Hãy đảo @eq:mol-silicon để tìm cạnh của ô mạng. Kết quả phải ra chừng 0,56 nm. Bạn vừa đo một thứ mà không kính hiển vi quang học nào cho thấy được.
- Giả sử cứ một trăm triệu nguyên tử thì tinh thể thiếu một. Nếu không ai hiệu chỉnh, chữ số nào của $N_\mathrm{A}$ nhận ra điều đó?
- Giả sử quả cầu được cân cả lớp vỏ, 78 phần triệu gam, nhưng thể tích lại lấy không có vỏ. Kết quả xê dịch về phía nào, và bao nhiêu?
