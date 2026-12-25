---
title: Một chất rắn đổi ý
source: content/I2-coordination-chemistry/06-high-spin-and-low-spin/05-a-solid-that-changes-its-mind.md
source_hash: d52ab906
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Mục 2, khe hoặc nhỏ hơn cái giá, hoặc lớn hơn, và thế là xong chuyện. Nhưng nếu hai bên gần bằng nhau thì sao? Khi đó một thứ nhỏ như hơi ấm trong phòng cũng quyết định được. Có những chất rắn mà chuyện ấy xảy ra, và ta nhìn thấy được.

## Ấm thì trắng, lạnh thì tía {#sec:spn-white-and-purple}

Một tinh thể của sắt(II) với sáu vòng propyltetrazole, bên cạnh có tetrafluoroborate, có màu trắng ở nhiệt độ phòng. Làm lạnh nó, đến khoảng 135 K, tức là $-138$ °C, nó chuyển sang đỏ tía. Làm ấm lên thì nó lại trắng, và cứ thế bao nhiêu lần cũng được [@gutlich2013]. Không có gì đi vào hay đi ra. Trước cũng như sau, quanh mỗi sắt vẫn là sáu nguyên tử nitơ.

Bạn đọc được chuyện ấy từ màu sắc. Dạng trắng chỉ có một dải yếu ở khoảng $\qty{12000}{cm^-1}$, trong vùng hồng ngoại, nên nó không lấy ánh sáng nhìn thấy. Dạng tía có hai dải, ở 18 000 và $\qty{26000}{cm^-1}$. Dải thứ nhất nằm ở vùng lục. Phối tử vẫn như cũ, nhưng khe đã rộng ra, và các electron ngồi theo cách khác.

Nam châm xác nhận điều đó. Dạng trắng bị kéo vào, mạnh đúng như sắt có bốn electron độc thân. Dạng tía thì không.

::: definition def:spn-crossover (Sự chuyển spin) {lean="none: tên của một hiện tượng quan sát được"}
Một chất có **sự chuyển spin** khi các ion trong nó đổi từ spin thấp sang spin cao, hoặc ngược lại, vì hơi ấm, vì áp suất hoặc vì ánh sáng, mà vẫn giữ nguyên các phối tử.
:::

## Sắt to ra {#sec:spn-swells}

Hai electron đi lên $\mathrm{e_g}$ đứng đúng ở phía có phối tử (@def:cfs-crystal-field-splitting). Chúng phải đẩy các phối tử ra xa. Có đúng thế không? Có thể đo được, từng nguyên tử một.

::: figure fig:spn-iron-swells {fig=i2-06-iron-swells width=1 interactive=iron-swells}
Phân tử $\ce{[Fe(phen)2(NCS)2]}$ trong tinh thể ở 15 K, khi spin thấp và khi spin cao, vẽ theo toạ độ trong hai bản ghi của Crystallography Open Database [@cod2300188; @cod2300187]. Màu xanh lam là nitơ, màu xám là carbon, màu nâu nhạt là lưu huỳnh, còn các nguyên tử hydrogen không vẽ. Trong hình động, bạn đi từ dạng này sang dạng kia và xoay phân tử. Các vòng tròn đứt nét cho biết chỗ của nitơ khi spin thấp.
:::

::: figure fig:spn-six-distances {fig=i2-06-six-distances-twice width=1}
Sáu khoảng cách từ sắt đến nitơ trong hai tinh thể của @fig:spn-iron-swells. Mỗi chấm là hai liên kết dài bằng nhau.
:::

Trong phân tử này, sắt giữ hai phối tử phẳng là phen, mỗi phen có hai nguyên tử nitơ, và hai ion thiocyanate. Khi spin thấp, sáu khoảng cách có trung bình là 197,0 pm. Khi spin cao là 216,7 pm. Dài thêm 20 pm, tức là một phần mười liên kết, và với một liên kết thì thế là nhiều lắm. Hai kệ ở @sec:spn-four-to-seven chỉ là những vạch trên giấy, còn đây là cây thước đặt lên nguyên tử thật, và cây thước ấy cho thấy đúng hai electron ấy.

Cả tinh thể cũng cảm thấy điều đó. Ô mạng của nó to thêm 2,8 %, tức là 15 ångström khối cho mỗi phân tử. Còn góc giữa hai nguyên tử nitơ của cùng một phen, đáng lẽ phải là 90° trong hình bát diện hoàn hảo, thì giảm từ 82,4° xuống 75,5°, vì phối tử cứng mà sắt thì đã lùi ra xa nó.

::: remark
**Giữa hai hình.** Kéo hình động đến giữa chừng thì khoảng cách là 207 pm. Không có sắt nào trong tinh thể có khoảng cách ấy. Có sắt với 197 và có sắt với 217, và một tinh thể đã đổi được một nửa thì cho tia X thấy số trung bình. Từng ion thì hoặc là spin thấp, hoặc là spin cao.
:::

::: example ex:spn-gap-from-distance (Vì sao khe cũng đổi theo)
*Câu hỏi.* Dạng tía của tinh thể tetrazole có dải thứ nhất ở 18 000, dạng trắng ở $\qty{12000}{cm^-1}$. Các liên kết dài hơn có giải thích được điều này không?

*Ý chính.* Theo cách nhìn bằng điện tích, phối tử lại gần thì khe rộng ra nhanh, tỉ lệ nghịch với luỹ thừa bậc năm của khoảng cách (@sec:cfs-fifth-power).

*Tính.* Lấy hai khoảng cách trung bình của hợp chất phen làm ví dụ. $(216{,}7 / 197{,}0)^5 = 1{,}10^5 = 1{,}61$.

*So sánh.* Hai dải cho $18\,000 / 12\,000 = 1{,}5$.

*Con số ấy nói gì.* Độ lớn thì đúng, và ta không thể đòi hơn. Khoảng cách lấy từ một hợp chất, còn các dải lấy từ hợp chất khác, và ở dạng spin thấp, dải thứ nhất hơi thấp hơn khe, Tập I6 sẽ giải thích. Nhưng ý chính vẫn đứng vững: electron đi lên thì đẩy phối tử ra, và phối tử ở xa hơn thì bước lên lại rẻ hơn. Mỗi trạng thái tự tạo ra những cái giá hợp với mình.
:::

## Nhảy một bước hay lên dốc {#sec:spn-jump}

::: figure fig:spn-jump {fig=i2-06-jump-with-temperature width=1}
Phần sắt có spin cao trong ba chất rắn. Xanh lam: $\ce{[Fe(phen)2(NCS)2]}$, nhảy ở 176 K [@senthilkumar2021]. Lục: một hợp chất đổi từ từ, tính ra từ nhiệt và entropy của nó [@de2018]. Đỏ: một hợp chất có triazole và iodide, khi làm ấm và khi làm lạnh, với hai nhiệt độ đọc từ ánh sáng nó phản xạ [@jureschi2015]. Hai đầu phẳng của đường xanh lam và đường đỏ là do chúng tôi vẽ thêm.
:::

Ba chất rắn, ba kiểu đổi. Chất màu lục đổi dần trong một khoảng nhiệt độ rộng, chỗ này một ion, chỗ kia một ion, như thể ion nào tự quyết cho ion ấy. Chất màu xanh lam nhảy chỉ trong một hai kelvin. Ở đó các ion ảnh hưởng đến nhau. Ion to ra thì đẩy các láng giềng, và ion kế tiếp dễ to ra hơn.

Chất màu đỏ là lạ nhất. Khi được làm ấm, nó đổi ở 292 K. Khi được làm lạnh, nó không đổi lại ở 292. Nó chờ đến 275 K. Ở khoảng giữa, chẳng hạn 285 K dễ chịu, chất rắn ấy có thể trắng, cũng có thể hồng, và trắng hay hồng là tuỳ nó vừa từ đâu đến. Nó *nhớ*. Người ta hi vọng làm được bộ nhớ và cảm biến từ những chất rắn như thế.

## Vì sao ấm lên thì spin cao có lợi thế {#sec:spn-why-warm}

Thoạt nghe thì lạ. Dạng spin thấp có liên kết mạnh hơn và năng lượng thấp hơn. Sao nó không ở yên như thế?

Vì năng lượng chỉ là một nửa của bản tính toán. Ở nhiệt độ nào cũng vậy, biến đổi đi về phía năng lượng Gibbs thấp hơn (@def:gib-gibbs-energy), và khi đi từ spin thấp sang spin cao thì
$$\Delta G = \Delta H - T\,\Delta S.$$

Nhiệt $\Delta H$ dương. Phải kéo dài các liên kết, và việc ấy phải trả giá. Nhưng entropy $\Delta S$ cũng dương. Dạng spin cao có *nhiều cách tồn tại hơn* [@reeves2021]. Có hai lí do.

*Nhiều hướng hơn.* Bốn electron độc thân có spin giống nhau thì như một nam châm có năm vị trí, như ở bước 4 của @der:spn-where-the-rule-comes-from. Dạng spin thấp chỉ có một vị trí. Năm cách thay cho một cách thì entropy tăng thêm $R \ln 5 = \qty{13.4}{J/(K.mol)}$.

*Liên kết mềm hơn.* Liên kết dài thì lỏng, và ở cùng một nhiệt độ, lò xo lỏng có nhiều cách dao động hơn lò xo cứng. Với $\ce{[Fe(phen)2(NCS)2]}$, phần này do tính toán mà ra, không phải đo: khoảng 33 J/(K mol), sai số 13 [@wolny2025]. Lấy cả con số thấp nhất thì nó vẫn lớn hơn phần của spin.

::: figure fig:spn-why-warm {fig=i2-06-why-warm-is-high width=1}
Hai phía của bản tính toán cho $\ce{[Fe(\text{Mebik})2(NCS)2]}$, trong đó Mebik là một phối tử có ba nguyên tử nitơ. Nhiệt không đổi, còn $T\Delta S$ tăng theo nhiệt độ. Tính ra từ nhiệt và entropy trong [@de2018].
:::

::: example ex:spn-half-and-half (Khi hai bên bằng nhau)
*Câu hỏi.* Với chất rắn trong @fig:spn-why-warm, nhiệt của biến đổi là 22,2 kJ/mol và entropy là 85,3 J/(K mol). Ở nhiệt độ nào thì một nửa số ion có spin cao?

*Ý chính.* Khi năng lượng Gibbs của biến đổi bằng không thì không bên nào thắng. Lúc đó $T = \Delta H / \Delta S$.

*Tính.* $22\,200 / 85{,}3 = 260$ K.

*Entropy ấy từ đâu ra.* Các spin góp 13,4 trong số 85,3. Phần còn lại, 72, đến từ những liên kết lỏng hơn, từ tinh thể lỏng lẻo hơn, và từ mọi thứ đã lọt vào con số này khi người ta khớp một công thức đơn giản với một chất rắn thật.

*Con số ấy nói gì.* Dưới 260 K thì nhiệt thắng, trên đó thì entropy thắng. Ở 150 K, hai nghìn ion mới có một ion spin cao, còn ở 400 K thì 100 ion có đến 97. Nam châm cũng nói vậy. Các tác giả đo được $\chi_\mathrm{m}T = 0{,}08$ ở 150 K và 3,25 ở 400 K, mà bốn electron độc thân, chỉ kể spin, thì cho 3,00.
:::

Không phải nguồn nào cũng cho cùng những con số ấy. Với $\ce{[Fe(phen)2(NCS)2]}$, một bài báo dẫn nhiệt 9 kJ/mol cùng entropy 49 J/(K mol) [@kreutzburg2017], còn một bài khác cho khoảng 11 [@matar2015]. Cặp số thứ nhất cho một nửa ở 184 K, còn bước nhảy thật thì ở 176. Với một định luật chỉ có hai con số, thế là khá gần, và nó cũng cho thấy nên tin định luật ấy đến đâu.

## Ánh sáng và áp suất {#sec:spn-light-and-pressure}

::: figure fig:spn-light-switches {fig=i2-06-light-switches-it width=1}
Tinh thể tetrazole của @sec:spn-white-and-purple ở nơi lạnh. Vẽ theo số liệu trong [@gutlich2013].
:::

Năm 1984, ở Mainz, người ta chiếu ánh sáng lục lên tinh thể tía ở khoảng 10 K, và nó hoá trắng. Ánh sáng nâng một electron lên, và trên đường trở xuống, một số ion rơi vào trạng thái spin cao. Rồi chúng ở lại đó. Spin thấp có năng lượng thấp hơn, nhưng muốn về đó thì ion phải kéo cả sáu phối tử lại gần, mà ở 10 K thì không có hơi ấm nào giúp nó vượt qua ngọn đồi. Dưới 20 K, trạng thái ấy sống được nhiều ngày. Làm ấm tinh thể thì nó lại tía. Với $\ce{[Fe(phen)2(NCS)2]}$, điều đó xảy ra ở 62 K [@senthilkumar2021]. Phân tử spin cao trong @fig:spn-iron-swells thuộc loại này: ánh sáng đã tạo ra nó ở 15 K, còn nếu chỉ nhờ hơi ấm thì ở đó nó không thể có mặt.

::: figure fig:spn-pressed {fig=i2-06-pressed-powder-turns-pink width=1}
Một lớp bột trắng có spin cao trên một đĩa sẫm màu, và chính lớp bột ấy sau khi một con dấu ấn lên sáu chỗ, với áp suất từ 25 đến 250 megapascal. Ảnh trong bài báo của Jureschi và cộng sự [@jureschi2015], CC BY 4.0, đã thu nhỏ.
:::

Còn áp suất? Bạn đoán trước được. Ion spin thấp nhỏ hơn. Ép chất rắn lại thì dạng nhỏ hơn có lợi thế. Bột trong @fig:spn-pressed chính là chất màu đỏ của @fig:spn-jump. Nó vốn trắng, và chỗ nào con dấu ấn lên thì hoá hồng, với spin thấp. Nhấc con dấu ra rồi, các đốm hồng vẫn còn, vì ở nhiệt độ này chất rắn biết nhớ. Làm ấm lên thì chúng mất.

::: figure fig:spn-check-cold {fig=i2-06-check-cold-or-warm width=1}
Một chất rắn của sắt(II) với sáu láng giềng nitơ, đo ở hai nhiệt độ. Cả hai con số đều là trung bình của sáu khoảng cách.
:::

::: check chk:spn-cold-or-warm
Hãy xem @fig:spn-check-cold.

1. Điền ba chỗ trống trên mỗi thẻ.
2. Một người bạn nói: "Chất rắn nào ấm lên cũng nở ra. Đây cũng chỉ là chuyện ấy." Bạn trả lời thế nào? Hãy so độ lớn của sự thay đổi.
3. Ở nhiệt độ cao hơn, người ta ép mạnh chất rắn. Nó đi về phía thẻ nào?
4. Một chất rắn của nickel(II) với sáu láng giềng có làm được như vậy không? Hãy nêu lí do.
:::
