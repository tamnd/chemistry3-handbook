---
title: Lớp màng chặn lại
source: content/P7-electrochemistry/12-rust-and-its-map/05-a-skin-that-stops.md
source_hash: 01c858d7
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một chậu rửa bằng thép không gỉ, sắt nhiều hơn mọi thứ khác. Ngày nào nó cũng ướt, và không khí tới được nó. Theo phép tính của mục trước, mỗi năm nó phải mất một phần tư milimét, và sau mười năm thì chẳng còn chậu nào. Vì sao cái chậu của bạn vẫn còn?

Tập P2 đã nói với bạn: nó có một lớp màng (@sec:cor-skin). Một chất rắn hiện ra ở chỗ trước đó là kim loại, bám vào kim loại và đóng cửa lại. Trong E1 đó là lớp thụ động (@def:pan-passive-layer). Ở đây ta hỏi lớp màng làm gì với hai đường.

## Ba nanômét {#sec:pou-three-nanometres}

Trước hết là một điều bất ngờ về kích thước. Cần bao nhiêu kim loại để làm một lớp màng?

::: example ex:pou-price-of-a-skin (Giá của một lớp màng)
Bao nhiêu điện tích đi vào một lớp $\ce{Fe2O3}$ dày 3 nm, trên một xentimét vuông? Dòng điện dưới nước đứng yên cần bao lâu?

*Lượng chất.* Một mol $\ce{Fe2O3}$ chiếm 30,27 cm³ [@robie1995]. Lớp ấy có $3\times10^{-7}$ cm³, nên nó là $9{,}9\times10^{-9}$ mol.

*Điện tích.* Mỗi đơn vị có hai nguyên tử sắt, mỗi nguyên tử đã mất ba electron, nên là sáu electron:
$$ Q = 6 \times \qty{96485}{} \times \qty{9.9}{}\times10^{-9} = \qty{5.7e-3}{C}. $$

*Thời gian.* Với 21,6 µA/cm², việc này mất 265 s, giữa bốn và năm phút.

*Kim loại.* $2{,}0\times10^{-8}$ mol sắt là một lớp dày 1,4 nm. Vậy lớp màng tốn chừng sáu hay bảy lớp nguyên tử.
:::

::: figure fig:pou-skin-of-oxide {fig=p7-12-skin-of-oxide width=1}
Một lớp màng oxide giữa kim loại và nước, dày vài nanômét. Ion nào muốn ra đi thì trước hết phải băng qua chất rắn. Chỗ của các nguyên tử được vẽ ngẫu nhiên, không phải kết quả đo.
:::

Khi lớp màng đã liền, một ion phải đi xuyên qua chất rắn mới ra được. Việc ấy chậm hơn đi trong nước đến mức không còn so sánh được nữa. Lớp màng không chấm dứt phản ứng. Nó vặn nhỏ dòng điện lại, một trăm lần hay một nghìn lần.

## Lên, xuống, rồi bằng {#sec:pou-up-down-flat}

Trên đồ thị của dòng điện và điện thế, điều ấy trông ra sao? Hãy lấy một kim loại có vùng màng trên bản đồ của nó, và nâng từ từ điện thế của nó.

::: figure fig:pou-current-that-falls {fig=p7-12-current-that-falls width=1}
Bên trái, một kim loại do chúng tôi đặt ra, có thể tạo màng: dòng điện tăng, giảm một trăm lần, rồi nằm bằng. Bên phải, một đường cong đo được của thép không gỉ trong nước có 0,005 mol/L muối, với 0,5 mV mỗi giây. Thép có màng ngay từ đầu, nên bạn không thấy cái mũi nào, chỉ thấy phần thấp và đoạn cuối. Số liệu từ [@amand2025].
:::

Thoạt đầu đó là đường mà bạn đã biết: điện thế cao hơn, mất nhiều hơn. Rồi kim loại đi vào vùng mà chất rắn bền. Một lớp màng lớn lên, và dòng điện *giảm*, dù bạn đẩy mạnh hơn. Điều này thật lạ, và không điện trở nào làm như vậy. Sau đó dòng điện gần như nằm bằng suốt nhiều phần mười vôn. Đẩy mạnh hơn làm lớp màng dày thêm một chút, còn dòng điện thì giữ nguyên.

Một kim loại đo thật không bằng phẳng như kim loại do ta đặt ra, và phía bên phải cho thấy điều đó. Dòng điện của nó bò lên, đầu tiên chậm, từ 0,7 V trở đi nhanh hơn, và vì sao thì ta để ngỏ. Nhưng hãy nhìn vào độ lớn. Ở +0,5 V thép cho 0,02 µA/cm². Đó là giá trị ở giữa của 84 đường cong như thế, và theo @ex:pou-year nó là 0,2 µm trong một năm. Cái chậu của bạn sẽ còn bền.

Kim loại ở trạng thái này được gọi là [thụ động]{.idx} (tiếng Anh: *passive*), và phần đường cong trước đó gọi là [hoạt động]{.idx} (*active*). Hai chữ này chỉ nói về tốc độ. Kim loại thụ động vẫn ở mức năng lượng cao như trước, và không có gì biến nó thành kim loại quý.

## Muối phá cửa vào {#sec:pou-salt}

Ở đầu bên phải của đường cong đo được, dòng điện lại vọt lên. Ở đó thép không tan đều. Lớp màng có một cái lỗ.

::: figure fig:pou-salt-breaks-in {fig=p7-12-salt-breaks-in width=1}
Một cái lỗ trên lớp màng. Ion kim loại ra đi ở một chỗ nhỏ, và ion chloride đi vào để cân bằng điện tích của chúng. Chất lỏng trong lỗ mặn hơn và acid hơn, nên cái lỗ cứ mở. Lớp màng rộng quanh nó đưa electron cho oxygen. Hình phác.
:::

Vì sao cái lỗ không lành lại, như một vết xước? Các ion sắt ra đi lấy hydroxide khỏi nước và làm nước thành acid, và chloride từ ngoài đi vào để giữ cân bằng điện tích. Thế là trong hố có một cốc nước muối acid tí hon. Trên bản đồ, đó là một bước sang *trái*, ra khỏi vùng màng và vào vùng "tan". Ở bên ngoài, cách đó một milimét, pH vẫn như trước.

Càng nhiều muối, chuyện ấy càng đến sớm. Trong bộ số liệu có 28 đường cong cho mỗi loại trong ba loại nước.

::: figure fig:pou-eighty-four-breaks {fig=p7-12-eighty-four-breaks width=1}
Điện thế mà ở đó dòng điện vượt hẳn 10 µA/cm², cho 83 trong 84 miếng của cùng một loại thép. Mỗi chấm là một miếng, và các vạch là giá trị ở giữa: 0,94; 0,92 và 0,84 V. Một miếng không lên tới giới hạn. Đọc từ các đường cong của [@amand2025], so với SHE.
:::

Muối nhiều gấp mười kéo giá trị ở giữa xuống 0,10 V. Nhưng hãy nhìn bề rộng của mỗi đám chấm. Cùng một loại thép trong cùng một loại nước, miếng này thủng ở 0,77 V còn miếng khác ở 1,19 V. Cái lỗ bắt đầu ở một chỗ yếu, và chỗ yếu ấy ở mỗi miếng mỗi khác. Vậy một lần thử nói được rất ít, và người làm bể chứa tính các khả năng chứ không tính số vôn.

## Nhiều oxygen hơn, hai kết cục {#sec:pou-more-oxygen}

Bây giờ hãy ghép hai nửa lại. Nhiều oxygen hơn có làm mọi thứ tệ hơn không?

::: figure fig:pou-more-oxygen-two-ends {fig=p7-12-more-oxygen-two-ends width=1}
Ít oxygen và nhiều gấp mười, ở hai kim loại. Bên trái, sắt không có lớp màng: phần mất lớn lên mười lần. Bên phải, một kim loại có thể tạo màng: khi ít oxygen, nó ngồi trước cái mũi và tan ra, còn khi nhiều oxygen, nó bị đẩy qua khỏi cái mũi và ẩn mình. Mọi đường đều do chúng tôi đặt ra.
:::

Với sắt trong nước muối bạn đã biết câu trả lời: oxygen gấp mười, mất gấp mười. Với kim loại bên phải, câu trả lời ngược lại. Cái mũi của nó ở 10 µA/cm². Với cái trần 5 µA/cm², oxygen không đưa nó qua được. Nó vẫn hoạt động và mất 58 µm trong một năm. Với cái trần 50 µA/cm², không có chỗ nào để dừng trước cái mũi. Điện thế leo lên cho tới khi có lớp màng, và khi ấy phần mất là phần mất của lớp màng, 0,1 µA/cm², tức là 1,2 µm trong một năm.

Vậy không khí che chở kim loại này và ăn mòn kim loại kia. Cũng vì thế mà thép không gỉ có thể hỏng trong một khe hẹp và tối, nơi oxygen không tới. Cái khe là chỗ lớp màng không tự vá lại được.

Trong hình bên phải có một cái bẫy. Hãy theo đường oxygen thấp sang phải. Nó cắt đường của kim loại lần nữa ở đoạn dốc đi xuống, và thêm một lần ở phần bằng. Trên đoạn dốc đi xuống, kim loại không ở lại được, vì một cú đẩy nhỏ về phía nào cũng cuốn nó đi. Vậy khi ít oxygen có *hai* trạng thái mà nó có thể dừng. Nếu trước đó đã có màng thì nó giữ màng. Nếu bạn làm xước, lớp màng có thể không bao giờ trở lại. Bây giờ kim loại làm gì là tuỳ trước đây nó đã làm gì.

::: check chk:a-skin-that-stops
1. Lớp của @ex:pou-price-of-a-skin sẽ dày bao nhiêu sau một năm, nếu dòng điện cứ giữ 21,6 µA/cm² và tất cả đều làm thành oxide? Câu trả lời của bạn nói gì về một lớp màng thật?
2. Một lá nhôm nằm dưới nước xốt mặn trong một cái đĩa thép, và hôm sau có những lỗ nhỏ. Bạn cần hai phần nào của mục này?
3. Trên bản đồ, một kim loại có lớp màng khi bạn đi lên hoặc đi sang phải. Hãy nêu cho mỗi hướng một việc làm.
4. Hai giá trị ở giữa của @fig:pou-eighty-four-breaks cho 0,005 và 0,01 mol/L chênh nhau 0,02 V. Bạn có nói rằng hai loại nước này khác nhau không?
:::

Một chiếc ống dưới đất không may mắn như thế. Nó là sắt thường, đất thì mặn, và không ai muốn đào nó lên. Nhưng bạn vẫn dời được điểm của nó trên bản đồ. Muốn vậy bạn cần một sợi dây.
