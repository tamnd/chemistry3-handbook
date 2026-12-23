---
title: Đếm electron
source: content/P2-general-chemistry-reactions-and-energy/12-rust-silver-and-aluminium/04-counting-electrons.md
source_hash: 85f9ffb2
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một xưởng thợ, một chiếc thìa và một tấm bạc treo trong một dung dịch có ion bạc. Cả hai nối với một bộ pin, chiếc thìa ở phía cực âm. Sau một giờ, chiếc thìa có một lớp bạc, như trong @fig:cor-plating-section. Lớp ấy nặng bao nhiêu? Người thợ bạc có thể vớt thìa ra mà cân. Còn chúng ta muốn biết trước.

::: figure fig:cor-plating-section {fig=p2-12-plating-section width=0.85}
Một chiếc thìa được mạ. Bạc rời tấm bạc ở anode và bám lên thìa ở cathode, nên dung dịch vẫn giữ nguyên lượng bạc của nó. Lớp mạ được vẽ dày hơn thật rất nhiều.
:::

Hãy lại gần chiếc thìa, như trong @fig:cor-plating-particles. Một ion bạc từ trong nước đi ra. Trước đó nó đã mất một electron, mà ở đây là một miếng kim loại đầy electron. Nó lấy một electron và ở lại, thành nguyên tử. Ion tiếp theo lấy electron tiếp theo.

::: figure fig:cor-plating-particles {fig=p2-12-plating-particles width=1}
Một ion bạc, một electron, một nguyên tử bạc. Bề mặt của một kim loại thật không ngay ngắn như thế này.
:::

Ở đây chẳng có gì là may rủi hay khéo tay. Một electron làm ra một nguyên tử bạc. Ion đồng có điện tích 2+ nên nó cần hai electron, còn nhôm cần ba. Không ai chẻ đôi được electron, mà cũng không ai cho nợ electron. Vậy nếu biết có bao nhiêu electron đã đi qua dây thì bạn biết có bao nhiêu nguyên tử bám trên thìa.

## Từ ampe ra gam {#sec:cor-faraday-law}

Bạn không đếm được từng electron một. Nhưng bạn đo được cường độ dòng điện bằng ampe và thời gian bằng giây, mà một ampe là một culông mỗi giây. Thế là đủ.

::: derivation der:cor-faraday (Từ điện tích ra khối lượng) {lean="none: một phép đếm electron cùng với định nghĩa của mol và của ampe"}
Một dòng điện không đổi $I$ chạy trong thời gian $t$. Mỗi ion của một kim loại có khối lượng mol $M$ nhận $z$ electron.

*Bước 1. Điện tích.* $Q = It$.

*Bước 2. Electron.* Một mol electron mang điện tích $F$, vậy lượng electron là $Q/F$.

*Bước 3. Nguyên tử.* Mỗi nguyên tử cần $z$ electron, vậy lượng kim loại là $n = Q/(zF)$.

*Bước 4. Khối lượng.* Với $m = nM$:
$$ m = \frac{M\,I\,t}{z\,F}. $$ {#eq:cor-faraday}
Ở đây ta đã dùng điều kiện là electron nào cũng gặp một ion của kim loại này. Nếu một phần dòng điện làm ra hydrogen thì khối lượng nhỏ hơn.
:::

::: law law:cor-faraday (Định luật Faraday về điện phân) {evidence=xp:cor-tin-1834 lean="none: một định luật của tự nhiên; bằng chứng của nó là thí nghiệm"}
Khối lượng của một chất thoát ra ở một điện cực tỉ lệ thuận với điện tích đã đi qua. Với một culông, khối lượng ấy là $M/(zF)$.
:::

Nguồn điện mạnh hay yếu, thìa to hay nhỏ, nước ấm hay lạnh, những điều ấy có ảnh hưởng gì không? Trong phương trình không có điều nào cả. Điện áp lớn hơn có thể làm dòng điện lớn hơn, và khi đó bạn chờ ít lâu hơn. Nhưng culông nào cũng là culông, và nó mang lại cùng một khối lượng.

::: example ex:cor-copper (Một giờ với một phần mười ampe)
Dòng điện \qty{0.100}{A} chạy trong một giờ. Nó mang lại bao nhiêu đồng, và nếu là bạc thì được bao nhiêu?

Điện tích là $\qty{0.100}{A} \times \qty{3600}{s} = \qty{360}{C}$. Đổi ra mol electron thì được
$$ \frac{\qty{360}{C}}{\const[5]{F}} = \qty{3.73e-3}{mol}. $$
Đồng cần hai electron cho mỗi nguyên tử:
$$ m = \frac{\qty{3.73e-3}{mol}}{2} \times \qty{63.55}{g/mol} = \qty{0.119}{g}. $$
Bạc cần một electron, nên số nguyên tử nhiều gấp đôi, mà mỗi nguyên tử lại nặng hơn. Kết quả là $\qty{3.73e-3}{mol} \times \qty{107.87}{g/mol} = \qty{0.402}{g}$.

*Chừng ấy có nhiều không?* Cả một giờ trôi qua mà chỗ đồng chỉ nặng một phần mười gam. Muốn có một lớp kim loại thì cần dòng điện lớn, hoặc cần kiên nhẫn.
:::

@fig:cor-mass-against-charge cho thấy chính phép đếm này với mọi điện tích cho đến 1000 C, và với một kim loại thứ ba.

::: figure fig:cor-mass-against-charge {fig=p2-12-mass-against-charge width=0.85 interactive=amperes-to-grams}
Khối lượng của ba kim loại theo điện tích. Ở 360 C, các đường cho đúng lượng đồng và bạc của @ex:cor-copper, 0,119 g và 0,402 g. Độ dốc là $M/(zF)$.
:::

Đường của nhôm thoải nhất, vì hai lí do. Nguyên tử của nó nhẹ, mà mỗi nguyên tử lại tốn ba electron. Hãy nhớ điều này cho mục sau, ở đó phải có người trả tiền cho chúng.

::: pitfall pit:cor-forget-z (Quên điện tích của ion)
"0,100 A trong một giờ là 3,73 mmol electron, vậy là 3,73 mmol đồng, 0,237 g." Nửa đầu của câu này đúng. Nửa sau đếm một electron cho mỗi nguyên tử, mà $\ce{Cu^2+}$ thì nhận hai. Lỗi này làm khối lượng lớn gấp đôi, còn với nhôm thì lớn gấp ba. Hãy viết nửa phản ứng cùng với electron của nó rồi mới tính.
:::

## Thiếc của Faraday {#sec:cor-tin}

Michael Faraday không biết electron là gì. Khi ấy chưa ai biết. Ông chỉ biết rằng dòng điện từ bộ pin của ông tách được các chất, và ông hỏi nó có làm việc ấy theo một mức cố định hay không. Trong những tuần đầu của năm 1834, ông báo với Hội Hoàng gia những gì đã tìm thấy. Ông còn cần những từ mới cho việc này, nhờ hai người bạn giúp, và để lại cho chúng ta các từ *electrode* (điện cực), *anode*, *cathode*, *electrolyte* (chất điện li) và *ion* [@faraday1849, paragraphs 662 to 665].

::: experiment xp:cor-tin-1834 (Một dòng điện đi qua thiếc và qua nước)
Faraday nung chảy tin(II) chloride (thiếc(II) chloride) trong một ống thuỷ tinh, ở đáy có một đoạn dây platinum đầu tròn như cái núm. Ông cho một dòng điện đi qua chất nóng chảy ấy, và cho *chính* dòng điện đó đi qua nước, nơi ông hứng lấy khí. Đoạn dây lúc trước nặng 20 grain và lúc sau nặng 23,2 grain, vậy có 3,2 grain thiếc đã bám vào. Khí có thể tích 3,85 inch khối, ứng với 0,49742 grain nước [@faraday1849, paragraphs 789 to 791].

Ông so hai con số. Nếu 0,49742 đi với 3,2 thì 9 phần nước đi với
$$ 9 \times \frac{\qty{3.2}{}}{\qty{0.49742}{}} = \qty{57.9}{} $$
phần thiếc. Sách hoá học thời ấy ghi cho thiếc 58 hoặc 57,9. Trung bình của bốn thí nghiệm như thế là 58,53.
:::

Vì sao lại là 9 mà không phải 18? Vì ông so các khối lượng ứng với một electron mà không biết là mình đang làm thế. Một phân tử nước nhường hai electron, và một nửa của 18 là 9. Ion trong tin(II) chloride nóng chảy là $\ce{Sn^2+}$, và một nửa của 118,7 là 59,4. Con số trong sách thời ông hơi thấp, và trung bình bốn thí nghiệm của ông gần với giá trị của ta hơn là sách.

::: example ex:cor-tin (Thiếc của Faraday với các con số của ta)
Một grain là \qty{0.0648}{g}. Từ lượng nước của Faraday, ta tính ra bao nhiêu thiếc?

Lượng nước là $0{,}49742 \times \qty{0.0648}{g} = \qty{0.0322}{g}$, tức \qty{1.79e-3}{mol}. Mỗi phân tử nhường hai electron, vậy điện tích là
$$ Q = 2 \times \qty{1.79e-3}{mol} \times \const[5]{F} = \qty{345}{C}. $$
Cũng điện tích ấy mang lại
$$ m = \frac{\qty{118.7}{g/mol} \times \qty{345}{C}}{2 \times \const[5]{F}} = \qty{0.212}{g} $$
thiếc. Ông tìm được 3,2 grain, tức \qty{0.207}{g}. Chênh nhau hai phần trăm. Riêng chữ số cuối của con số 3,2 đã có thể che một khoảng gần bằng thế.
:::

Sau đó ông làm cả cực dương bằng thiếc. Bây giờ kim loại tan ra ở đầu này và hiện ra ở đầu kia, và anode đã mất "đúng bằng" chỗ mà cathode nhận thêm [@faraday1849, paragraph 819]. Đó chính là tấm bạc và chiếc thìa.

## Cái cân đo điện tích của một mol electron {#sec:cor-coulometer}

Hãy lật ngược phương trình. Nếu biết khối lượng, cường độ dòng điện và thời gian thì
$$ F = \frac{M\,I\,t}{z\,m}. $$ {#eq:cor-f-from-mass}
Bạn chỉ cần một miếng bạc, một chiếc đồng hồ, một dòng điện không thay đổi và một cái cân tốt. Kết quả có thể tốt đến mức nào?

Trong những năm 1950, bốn người ở Cục Tiêu chuẩn Quốc gia Mỹ tại Washington đã thử tìm câu trả lời. Họ không cân lớp mạ, vì trong lớp mạ có thể kẹt lại những giọt dung dịch. Họ cân *tấm bạc*. Trong @fig:cor-coulometer-1960, bạc là anode. Nó đi vào dung dịch perchloric acid loãng, và chỗ thiếu hụt lúc cuối là chỗ đã bị dòng điện mang đi [@craig1960].

::: figure fig:cor-coulometer-1960 {fig=p2-12-coulometer-1960 width=1}
Bình đo năm 1960, vẽ theo các kích thước ghi trong bài báo. Hai ống uốn cong giữ cho ion bạc không đến gần platinum. Chiều cao của các ống và mức chất lỏng là do chúng tôi chọn.
:::

::: example ex:cor-faraday-1960 (Một ngày tháng 6 năm 1958)
Ngày 18 tháng 6 năm 1958, một dòng điện \qty{0.2036390}{A} chạy trong \qty{17999.998}{s}, tức năm giờ. Sau những hiệu chỉnh nhỏ, các tác giả cho điện tích là \qty{3665.4962}{C}. Tấm kim loại đã mất \qty{4.097935}{g} bạc. $F$ bằng bao nhiêu?

Lượng bạc là
$$ n = \frac{\qty{4.097935}{g}}{\qty{107.8682}{g/mol}} = \qty{0.03799020}{mol}, $$
và mỗi nguyên tử đã nhường một electron. Vậy
<!-- chb:allow U008 the number is the result of this measurement and not the constant -->
$$ F = \frac{\qty{3665.4962}{C}}{\qty{0.03799020}{mol}} = \qty{96485.3}{C/mol}. $$
:::

Bảng trong bài báo của họ có 31 lần đo trong 19 tháng, và @fig:cor-faraday-runs có đủ cả. Các điểm nhảy lên nhảy xuống vài culông quanh 96 486. Độ phân tán ấy là 2 phần trong 100 000. Các tác giả đã đi tìm mọi thứ có thể sai ở quả cân, đồng hồ và các mẫu chuẩn của mình. Họ hiệu chỉnh những lần đo mà trong bạc còn một chút hydrogen, rồi công bố giá trị cuối cùng kèm theo sai số. Với khối lượng mol của bạc ngày nay, giá trị ấy là $96\,485{,}6 \pm 1{,}6$ C/mol. Trong @lab:cor-silver-1960, chính bạn sẽ quyết định phải làm gì với các lần đo này.

::: figure fig:cor-faraday-runs {fig=p2-12-faraday-runs width=1}
Hằng số Faraday từ mỗi lần đo trong 31 lần, tính từ số liệu của [@craig1960] với 107,8682 g/mol cho bạc. Chấm tô kín: bạc của Xưởng đúc tiền Mỹ. Chấm rỗng: bạc do chính các tác giả tinh chế. Đường kẻ là giá trị ngày nay.
:::

Nếu mở bài báo ra, bạn sẽ gặp một con số khác, 96 490,0 theo thang này và 96 516,5 theo thang kia. Không có gì sai cả. Năm 1960, nhà hoá học và nhà vật lí dùng hai thang khác nhau cho khối lượng nguyên tử, và ngày nay ta không dùng thang nào trong hai thang ấy. Một con số như thế chỉ đáng tin bằng khối lượng mol đứng bên cạnh nó.

Người ta không còn đo $F$ bằng bạc nữa. Các giá trị về sau đến từ nhiều thí nghiệm khác nhau được khớp chung với nhau, và @fig:cor-faraday-through-time cho thấy độ không đảm bảo của chúng [@nist2026f]. Nó nhỏ dần, nhưng không phải lần nào cũng nhỏ đi: giá trị năm 2002 có độ không đảm bảo gấp đôi năm 1998. Năm 2019 nó thành không. Từ đó, điện tích của một electron và số hạt trong một mol có giá trị cố định theo thoả thuận. Tích của chúng cũng cố định: $F = \const[10]{F}$, còn các chữ số tiếp theo thì suy ra từ hai số kia [@codata2022].

::: figure fig:cor-faraday-through-time {fig=p2-12-faraday-through-time width=0.8}
Hằng số Faraday đã được biết chính xác đến đâu. Mỗi nấc của thang là mười lần. Điểm năm 1960 ứng với ±2,4 C/mol, độ không đảm bảo mà các tác giả đã in. Nó tính cả việc khối lượng mol của bạc hồi đó được biết chính xác đến đâu, còn ±1,6 của chúng ta thì không. Sau năm 2019 không còn gì để vẽ.
:::

Vậy là thí nghiệm năm 1960 đã đổi ý nghĩa. Nếu hôm nay có người làm lại, thí nghiệm không còn kiểm tra $F$ nữa. Nó kiểm tra cái cân, chiếc đồng hồ, cái ampe kế và độ tinh khiết của bạc. @lab:cor-copper-plates tìm ra một ampe kế hỏng bằng chính cách này, với hai lá đồng.

::: check chk:counting-electrons
1. Cùng một dòng điện đi qua dung dịch $\ce{Ag+}$ rồi qua dung dịch $\ce{Cu^2+}$. Lúc kết thúc có 1,08 g bạc. Có chừng bao nhiêu đồng?
2. Bạn tăng điện áp của nguồn lên gấp đôi và dòng điện lớn gấp ba. Khối lượng mà một culông mang lại thay đổi ra sao?
3. Trên một chiếc thìa có ít bạc hơn @eq:cor-faraday nói. Hãy nêu hai lí do mà không vi phạm định luật.
4. Trong bình đo năm 1960, những hạt bạc nhỏ rơi khỏi tấm bạc và nằm ở đáy. Các tác giả đã gom chúng lại và cân. Nếu họ quên chúng thì $F$ của họ sẽ lớn quá hay nhỏ quá?
:::

Bây giờ bạn định giá được cho một kim loại. Mỗi mol nhôm cần ba mol electron, mà một mol nhôm chỉ có 27 g: nhiều điện tích mà được ít kim loại. Bậc của nhôm đứng cao trên thang, nên mỗi culông phải được nâng lên rất cao. Vì thế nhôm từng đắt ngang bạc. Mục sau đi đến nơi nó trở thành thứ kim loại dùng làm vỏ lon.
