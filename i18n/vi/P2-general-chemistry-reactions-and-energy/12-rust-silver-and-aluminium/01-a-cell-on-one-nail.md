---
title: Một pin trên một chiếc đinh
source: content/P2-general-chemistry-reactions-and-energy/12-rust-silver-and-aluminium/01-a-cell-on-one-nail.md
source_hash: 8eaf320e
translator: agent:vi-2026-12
reviewed_by: ""
---

Gỉ là gì? Hãy hỏi câu này trước khi hỏi nó rơi xuống đâu. Cạo một ít gỉ từ chiếc đinh, bạn được một thứ bột màu nâu. Đó là sắt có số oxi hoá +3, cùng với oxygen và một ít nước. Nó không có một công thức duy nhất. Gỉ mới phần nhiều là $\ce{FeOOH}$, còn gỉ cũ và khô có nhiều $\ce{Fe2O3}$. Khi cần tính, ta chọn một trong hai và nói rõ là chọn chất nào.

::: example ex:cor-rust-mass (Đinh gỉ thì có nhẹ đi không?)
Một gam sắt biến hết thành gỉ. Chỗ gỉ ấy nặng bao nhiêu?

Một gam sắt là $\qty{1.00}{g} / \qty{55.845}{g/mol} = \qty{0.0179}{mol}$. Trong $\ce{Fe2O3}$, mỗi nguyên tử sắt đi cùng 1,5 nguyên tử oxygen. Chúng nặng $\qty{0.0179}{mol} \times 1{,}5 \times \qty{15.999}{g/mol} = \qty{0.43}{g}$. Vậy gỉ nặng \qty{1.43}{g}.

Nếu gỉ là $\ce{FeOOH}$ thì mỗi nguyên tử sắt kéo theo hai O và một H, và gỉ nặng $\qty{1.00}{g} \times 88{,}85 / 55{,}85 = \qty{1.59}{g}$.

Vậy một chiếc đinh còn nguyên lớp gỉ thì nặng hơn lúc trước. Chải sạch gỉ đi thì nó nhẹ hơn. Cái cân không nói được đinh đã gỉ bao nhiêu, nếu bạn không cho biết mình cân chiếc đinh nào trong hai chiếc ấy.
:::

## Hai nửa trên cùng một kim loại {#sec:cor-two-halves}

Sắt đi từ 0 lên +3 thì mất electron, và hai electron đầu tiên đi cùng nhau:

$$ \ce{Fe(s) -> Fe^2+(aq) + 2e-} $$

Ai lấy chúng? Trong Chương 11 đó là ion đồng. Trong một giọt nước muối không có đồng. Có các ion $\ce{Na+}$, nhưng trên cái thang của Chương 11 natri đứng cao hơn sắt rất nhiều, nên ion của nó không lấy được gì của sắt. Có $\ce{H+}$ của nước. Ở pH 7, nửa phản ứng của nó đứng ở −0,414 V, sát ngay với sắt, nên electron hầu như chẳng có chỗ nào để rơi. Và có oxygen từ không khí đã tan vào nước:

$$ \ce{O2(aq) + 2H2O(l) + 4e- -> 4OH-(aq)} $$

Ở pH 7 nửa này đứng ở 0,815 V. Từ sắt, electron rơi được $0{,}815 - (-0{,}409) = 1{,}22$ V. Gần bằng số vôn của một cục pin đèn. Vậy oxygen là bên nhận, và nước cũng tham gia phản ứng. Không có nước thì sắt và oxygen có thể ở cạnh nhau nhiều năm mà chẳng sao, như trong một chiếc tủ khô ráo.

Trong Chương 11, hai nửa nằm ở hai cốc. Có bắt buộc phải thế không? Electron cần một con đường đi từ nửa này sang nửa kia, mà sắt là kim loại, nên miếng sắt nào cũng là một sợi dây dẫn. Ion cũng cần đường đi, và nước muối là chiếc cầu. Thế là đủ cả. Hai nửa có thể nằm trên cùng một chiếc đinh, cách nhau vài milimét, như @fig:cor-three-views-rust cho thấy.

::: figure fig:cor-three-views-rust {fig=p2-12-three-views-rust width=1}
Giọt nước nhìn từ trên xuống, nhìn trong mặt cắt, và viết bằng kí hiệu. Mặt cắt cho thấy giọt nước từ giữa ra đến mép. Electron đi qua sắt, không bao giờ đi qua nước. Hình vẽ, không phải kết quả đo, và không theo tỉ lệ.
:::

Khi một kim loại bị phá huỷ do phản ứng với những thứ quanh nó, ta gọi đó là **ăn mòn**. Với sắt, dân gian đã có sẵn chữ "gỉ". Ở đây, ăn mòn là một pin không có đèn: electron rơi 1,22 V, và tất cả thành nhiệt.

## Vì sao chỗ giữa phải trả giá {#sec:cor-middle}

Lúc đầu, chỗ nào trong giọt nước cũng như nhau. Sắt có thể nhường electron ở bất cứ đâu và oxygen có thể nhận chúng ở bất cứ đâu. Vì sao hai nửa lại tách xa nhau?

Vì oxygen phải đi một quãng đường dài. Nó tan rất ít trong nước. Từ cái bảng của Chương 11 tính ra 0,28 mmol trong một lít, khi nước tiếp xúc với không khí ở 25 °C. Đo thì được 0,26 mmol [@usgs2011], còn trong nước muối thì ít hơn nữa. Kim loại nhanh chóng dùng hết phần ở gần nó. Oxygen mới phải đi từ mặt giọt nước xuống, mà trong nước không ai khuấy thì các phân tử chỉ lang thang đây đó.

Đi như thế mất bao lâu? Một phân tử lang thang cần chừng $h^2/2D$ để đi được quãng $h$. Với oxygen trong nước ở 25 °C, hằng số $D$ là $\qty{2.0e-9}{m^2/s}$ [@han1996]. Quãng 0,1 mm mất 2,5 giây, còn quãng 1 mm mất 250 giây. Quãng đường dài gấp mười thì thời gian gấp một trăm, vì kẻ lang thang đi lùi cũng nhiều như đi tới.

Giọt nước mỏng ở mép và dày ở giữa. @fig:cor-oxygen-in-drop cho thấy hệ quả của điều đó. Chúng tôi tính cho một giọt rộng 8 mm, và giả sử sắt dùng hết oxygen đi tới nơi. Các đường nối những chỗ có cùng nồng độ oxygen chụm lại ở mép. Một chỗ nằm ở chín phần mười quãng đường từ tâm ra mép nhận oxygen nhiều gấp 5,3 lần chỗ chính giữa.

::: figure fig:cor-oxygen-in-drop {fig=p2-12-oxygen-in-drop width=1 interactive=oxygen-under-drop}
Trên: oxygen trong giọt nước trên tấm sắt, tính theo phần của lượng oxygen ở mặt giọt. Dưới: lượng oxygen đến từng chỗ trên kim loại. Tính cho một giọt dài có mặt cắt là một cung tròn, rộng 8 mm và cao 1,7 mm, nước đứng yên. Chiều cao và chiều rộng vẽ cùng tỉ lệ.
:::

Vậy ở mép, việc nhận electron thật dễ. Mà cả miếng kim loại là một sợi dây, nên electron được nhường ở đâu thì cũng thế thôi. Mép giọt nước lấy electron của cả miếng sắt. Mỗi phân tử oxygen vào ở mép kéo đi bốn electron, và ở đâu đó dưới giọt nước hai nguyên tử sắt phải ra đi. Ngay tại mép thì có một thứ cản chúng. Việc nhận electron sinh ra $\ce{OH-}$ ở đó, nước trở thành base, mà trong nước có tính base thì trên sắt mọc một màng oxide mỏng làm việc nhường chậm lại. Điều này đã được đo với thép chôn trong đất ướt, khi người ta bắt nó nhận electron [@martinelliorlando2024]. Ở chỗ giữa không có $\ce{OH-}$ sinh ra và hầu như không có oxygen đến. Sắt ra đi ở đó.

::: model mod:cor-drop-cell (Giọt nước là một pin) {lean="none: một danh sách giả thiết về một giọt nước thật, không có gì để chứng minh"}
1. Miếng sắt dưới giọt nước là một sợi dây dẫn tốt. Electron nhường ở chỗ này có thể được nhận ở bất cứ chỗ nào khác.
2. Oxygen chỉ đến được kim loại qua nước, và đến nhanh hơn ở nơi nước mỏng.
3. Electron được nhận chủ yếu ở nơi oxygen đi vào, tức là ở mép. Sắt nhường electron chủ yếu ở nơi ít oxygen đến, tức là ở giữa.
4. Điện tích không dồn lại ở đâu. Cứ một $\ce{O2}$ nhận bốn electron thì hai Fe ra đi dưới dạng $\ce{Fe^2+}$.

Mô hình bỏ qua việc nước chuyển động khi khô dần hay nguội đi, việc giọt nước loang ra, và việc gỉ cản đường. Nó không nói chính xác sự nhường bắt đầu ở điểm nào. Trong một giọt nước thật, nó bắt đầu ở một vài điểm riêng lẻ.
:::

Bạn có thể thử mô hình này bằng suy luận. Nếu nó đúng thì hố phải sâu nhanh nhất ở những nơi bạn không nhìn thấy: dưới một chiếc bu lông, trong một khe nứt, dưới một lớp bùn khô, ở mọi nơi ẩm ướt mà không có không khí. Quy tắc đơn giản "càng nhiều oxygen càng nhiều gỉ" thì nói ngược lại. Lần tới đi ngang một hàng rào cũ, hãy nhìn những chỗ hai thanh sắt chồng lên nhau. Hàng rào nghe theo quy tắc nào?

::: pitfall pit:cor-two-oxygens (Nơi nhiều oxygen nhất là nơi bị phá nhiều nhất)
Câu này trộn lẫn hai chuyện. Cả chiếc đinh được nhiều oxygen hơn thì đúng là bị phá nhiều hơn. Nhưng trên cùng một chiếc đinh, những chỗ có *ít* oxygen nhất lại bị phá, vì electron đi lại được. Oxygen quyết định pin làm việc nhanh đến đâu. Chỗ thiếu oxygen là chỗ phải trả giá.
:::

## Gỉ rơi xuống ở đâu {#sec:cor-where-rust-falls}

$\ce{Fe^2+}$ gần như không màu và tan trong nước. Vì thế chỗ giữa sạch. Các ion ấy lang thang ra phía ngoài. Từ mép, các ion $\ce{OH-}$ lang thang vào phía trong. Ở một nơi nào đó giữa đường, hai bên gặp nhau, như trong @fig:cor-drop-section, và một chất rắn kết tủa:

$$ \ce{Fe^2+(aq) + 2OH-(aq) -> Fe(OH)2(s)} $$

Ở chỗ này còn đủ oxygen để lấy thêm một electron của mỗi nguyên tử sắt, và chất rắn chuyển sang màu nâu:

$$ \ce{4Fe(OH)2(s) + O2(aq) -> 4FeOOH(s) + 2H2O(l)} $$

::: figure fig:cor-drop-section {fig=p2-12-drop-section width=1}
Toàn bộ chiếc pin. Ion sắt và ion hydroxide đi từ hai nơi, gặp nhau ở khoảng giữa, và gỉ rơi xuống ở đó. Giọt nước được vẽ cao quá, và cái hố được vẽ to quá.
:::

Bây giờ hãy cộng tất cả các giai đoạn. $\ce{OH-}$ và $\ce{Fe^2+}$ triệt tiêu, và còn lại

$$ \ce{4Fe(s) + 3O2(aq) + 2H2O(l) -> 4FeOOH(s)}. $$

Thử đếm xem: bốn sắt, tám oxygen và bốn hydrogen ở mỗi vế, và mười hai electron đã đi từ sắt sang oxygen. Phương trình tổng không còn dấu vết gì của mép, của chỗ giữa và của vòng gỉ. Nó cho biết bao nhiêu, còn ở đâu thì chỉ hai nửa phản ứng mới nói được.

Mà chỗ gỉ rơi xuống thì rất quan trọng. Hãy nhìn miếng sắt sau khi giọt nước đã khô, trong @fig:cor-where-the-metal-goes. Nếu gỉ rơi đúng chỗ sắt ra đi thì nó có thể bịt cái hố lại và chặn phản ứng. Có những kim loại làm được như thế, rồi bạn sẽ thấy. Nhưng gỉ của sắt rơi bên cạnh hố, thành những vụn rời. Nó che chỗ chẳng cần che.

::: figure fig:cor-where-the-metal-goes {fig=p2-12-where-the-metal-goes width=0.8}
Mặt cắt của miếng sắt sau khi giọt nước đã khô. Đường đứt nét là bề mặt cũ. Độ sâu được vẽ lớn hơn thật rất nhiều.
:::

::: simulation sim:cor-rust-drop (Một giọt nước trong máy tính) {sim=rust-drop}
Chương trình đặt một giọt nước lên sắt và theo dõi oxygen, hai dòng điện và các ion của nó trong sáu giờ. Nó in ra sắt mất ở đâu và phần lớn gỉ rơi xuống ở đâu. Màng oxide trong nước có tính base là một con số do bạn chọn.

- Bỏ màng ấy đi bằng `-film 1`. Trong nước muối, bây giờ sắt mất ở mọi nơi với tốc độ gần như nhau. Vậy phải có đủ hai điều mới thành hố: nước mỏng ở mép, và một thứ bảo vệ mép.
- Thay nước muối bằng nước máy với `-salt 0.003`. Bao nhiêu phần sắt mất đi vẫn từ chỗ giữa mà ra?
- Làm giọt nước rộng gấp đôi với `-radius 8 -height 2`. Trước khi chạy, hãy đoán xem vòng gỉ sẽ nằm ở đâu.
:::

::: estimate est:cor-how-fast (Một tấm sắt ướt gỉ nhanh đến mức nào?)
Cho một tấm thép nằm dưới một lớp nước đứng yên dày 1 mm, và cho sắt dùng hết oxygen đi qua được. Nồng độ oxygen giảm từ $\qty{0.28}{mol/m^3}$ xuống không trên quãng $\qty{1.0e-3}{m}$, vậy dòng oxygen đi tới kim loại là
$$ \frac{\qty{2.0e-9}{m^2/s} \times \qty{0.28}{mol/m^3}}{\qty{1.0e-3}{m}} = \qty{5.6e-7}{mol/(m^2 s)}. $$
Mỗi $\ce{O2}$ đưa hai Fe vào nước. Trên một mét vuông, mỗi giây mất \qty{1.12e-6}{mol} hay \qty{6.3e-5}{g} sắt, và trong một năm có $\qty{3.16e7}{s}$ thì mất \qty{2.0}{kg}. Một mét khối sắt nặng \qty{7870}{kg}, nên lớp sắt rộng một mét vuông có khối lượng ấy dày \qty{0.25}{mm}.

Ở đây sắt chỉ đi đến $\ce{Fe^2+}$. Nếu tất cả thành $\ce{FeOOH}$ ngay trong lớp nước thì ba $\ce{O2}$ chỉ phục vụ được bốn nguyên tử sắt chứ không phải sáu. Khi đó lớp sắt mất đi dày \qty{0.17}{mm}.
:::

Một phần tư milimét mỗi năm có đúng không? Trong không khí thành phố, mỗi năm thép mất từ 25 đến 50 phần nghìn milimét, còn trong không khí khắc nghiệt ở bờ biển hay ở khu công nghiệp nặng thì mất 80 đến 200 [@galvanizers2026]. Vậy con số 250 của chúng ta gấp năm đến mười lần mức của thành phố, và cao hơn mức của bờ biển một chút. Dễ thấy hai lí do. Đường phố không ướt quanh năm, và lớp gỉ cũ làm oxygen đi chậm lại.

## Bốn chiếc lọ {#sec:cor-four-jars}

Bây giờ trở lại những chiếc lọ ở đầu chương. @fig:cor-four-nails cho thấy điều mà hai nửa phản ứng cho phép ta dự đoán.

::: figure fig:cor-four-nails {fig=p2-12-four-nails width=1}
Bốn chiếc đinh sau một tuần, theo dự đoán từ hai nửa phản ứng. Vẽ theo lập luận trong bài, không phải theo một thí nghiệm.
:::

Đinh trong nước muối nhiều gỉ nhất. Muối không ăn sắt, và trong phương trình không có $\ce{Na+}$ mà cũng không có $\ce{Cl-}$. Nhưng pin thì cần chiếc cầu của nó. Trong nước máy có ít ion mang dòng điện, nên bên nhường và bên nhận phải ở sát nhau và pin làm việc chậm. Nước muối cho phép cả chiếc đinh làm việc như một pin lớn.

Đun sôi thì không khí tan trong nước bị đuổi ra, và lớp dầu làm nó quay lại chậm. Chiếc đinh ở đó có nước mà hầu như không có bên nhận. Nó gần như vẫn nguyên như cũ. Dầu không chặn được oxygen hoàn toàn, nên cứ để lọ này một tháng thì sẽ thấy vài chỗ nâu.

Còn giấm? Ở đây chính acid là bên nhận. Giấm có pH chừng 2,4, và ở đó nửa phản ứng của $\ce{H+}$ đứng ở −0,14 V, thấp hơn sắt khá xa. Sắt đi vào nước và hydrogen sủi bọt bay ra:

$$ \ce{Fe(s) + 2H+(aq) -> Fe^2+(aq) + H2(g)} $$

Trong acid không có $\ce{OH-}$ thừa, nên ta đoán sẽ không có lớp gỉ nâu trên đinh. Nó cứ mỏng dần đi. Lọ không đậy, và oxygen của không khí có thể lấy electron thứ ba của sắt đã tan, nên sau vài ngày chất lỏng có thể ngả vàng hoặc nâu. Chúng tôi chưa thử điều này. Nếu bạn đã viết "giấm: không gỉ, vậy là an toàn", thì bạn đã gặp cái bẫy của câu hỏi. Gỉ là thứ bạn nhìn thấy. Cái bị phá là chỗ sắt đã mất.

Gỉ cần bao nhiêu nước? Một màng ẩm mỏng đến mức mắt không thấy cũng đủ. Nhà hoá học W. H. J. Vernon treo thép trong không khí có độ ẩm cố định và cho thêm một ít sulfur dioxide, như khí thoát ra từ ống khói của một bếp than. Một luận án ở Maryland thuật lại kết quả của ông [@park2004], và chúng có trong @fig:cor-rust-against-humidity. Trong không khí sạch, khi độ ẩm tương đối dưới 100 phần trăm thì thép bị ăn mòn rất ít. Khi có một phần trăm của một phần trăm sulfur dioxide, sự ăn mòn bắt đầu từ 60 phần trăm.

::: figure fig:cor-rust-against-humidity {fig=p2-12-rust-against-humidity width=0.9}
Lượng thép mất đi trong không khí ẩm có 0,01% sulfur dioxide, so với lượng mất trong không khí sạch có độ ẩm 100%, coi là 1. Các phép thử của Vernon, ba giá trị theo [@park2004]. Ngưỡng của muối lấy từ [@greenspan1977].
:::

Muối cũng làm như vậy. Trong không khí khô, một hạt muối ăn vẫn khô. Khi độ ẩm tương đối vượt 75 phần trăm, nó hút nước từ không khí và biến thành một giọt nước muối đặc [@greenspan1977]. Vào một đêm ẩm ở gần biển, một hạt muối trên cửa xe có thể trở thành giọt nước của chương này mà chẳng cần mưa.

::: check chk:a-cell-on-one-nail
1. Trong giọt nước, chỗ nào là anode và chỗ nào là cathode? Dây dẫn và chiếc cầu ở đâu?
2. Một giọt nước nằm trên sắt trong một chiếc hộp chứa đầy khí nitơ, và trong nước không có oxygen. Điều gì xảy ra?
3. Một người bạn lau sạch vòng gỉ rồi nói rằng thế là sửa xong. Người bạn ấy đã không thấy điều gì?
4. Hai chiếc đinh nằm trong nước muối. Một lọ được sục không khí và khuấy, lọ kia đứng yên. Đinh nào mất nhiều sắt hơn, và vì sao?
:::

Vậy gỉ là việc của một pin có bốn phần: bên nhường, bên nhận, dây dẫn và chiếc cầu. Lấy đi một phần thì nó dừng. Mục sau đi qua từng phần và hỏi phần nào rẻ nhất để lấy đi.
