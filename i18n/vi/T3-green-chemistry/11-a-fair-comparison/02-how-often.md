---
title: Bao nhiêu lần?
source: content/T3-green-chemistry/11-a-fair-comparison/02-how-often.md
source_hash: 9a751df0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một thứ bền bắt đầu đời mình bằng một món nợ. Người ta đã tốn nhiều cho nó trước lần dùng đầu tiên. Mỗi lần dùng trả lại một chút của món nợ, vì một thứ dùng một lần được để lại trong cửa hàng. Khi nào thì trả hết nợ?

## Hai đường thẳng cắt nhau {#sec:fpr-two-lines}

Hãy vẽ tổng số đã tốn theo số lần dùng. Với những thứ dùng xong thì bỏ, đường thẳng bắt đầu từ số 0 và cứ thêm một lần dùng thì lên thêm một chiếc. Với thứ bền, đường ấy bắt đầu ở trên cao, và chỉ lên thêm bằng cái giá của một lần dùng: một lần rửa, một lần sạc, một lưỡi dao mới.

::: figure fig:fpr-two-lines {fig=t3-11-two-lines-cross width=1}
Một chiếc cốc sứ so với những chiếc cốc giấy, với các số tròn của chúng tôi. Bậc ở bên trái là việc làm ra cốc sứ. Độ dốc là việc rửa.
:::

::: definition def:fpr-break-even (Số lần dùng hoà vốn) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hai thứ làm cùng một công việc. Một thứ dùng được lâu, còn thứ kia thì mỗi lần dùng lại làm mới. **Số lần dùng hoà vốn** $n^*$ là số lần dùng mà ở đó cả hai có tác động như nhau. Dùng nhiều hơn thế thì thứ bền có tác động nhỏ hơn.
:::

::: theorem thm:fpr-break-even-uses (Khi nào trả hết nợ) {lean="none: hai đường thẳng và một phép chia, bài đã trình bày đầy đủ"}
Thứ bền tính $I_0$ một lần, cho việc làm ra và kết thúc nó, và $I_\mathrm{w}$ cho mỗi lần dùng. Thứ kia tính $I_1$ cho mỗi lần dùng. Nếu $I_1 > I_\mathrm{w}$ thì

$$n^* = \frac{I_0}{I_1 - I_\mathrm{w}} .$$ {#eq:fpr-tie}

Nếu $I_1 \le I_\mathrm{w}$ thì thứ bền không bao giờ đuổi kịp.
:::

*Vì sao.* Sau $n$ lần dùng, hai tổng là $I_0 + n\,I_\mathrm{w}$ và $n\,I_1$. Tổng thứ nhất trừ tổng thứ hai là $I_0 - n\,(I_1 - I_\mathrm{w})$. Lúc đầu hiệu này là $I_0$. Mỗi lần dùng làm nó nhỏ đi $I_1 - I_\mathrm{w}$, và nó bằng 0 sau $I_0/(I_1 - I_\mathrm{w})$ lần dùng. Nếu một lần dùng thứ bền tính bằng một chiếc mới hoặc hơn thế thì hiệu không bao giờ nhỏ đi, và không có gì để trả nợ.

Tử số là món nợ, còn mẫu số là khoản trả mỗi lần. Đoạn kết thúc cũng thuộc về $I_0$, vì một thứ bền thì chỉ bị bỏ đi một lần.

::: example ex:fpr-cup (Cốc sứ và cốc giấy)
Làm ra một chiếc cốc sứ tính 0,30 kg CO₂e, một chiếc cốc giấy tính 0,030 kg cho cả đời nó, và một lần rửa tính 0,020 kg. (Đây là các số tròn của chúng tôi.) Sau bao nhiêu lần dùng thì hai bên hoà nhau?

*Khoản trả mỗi lần.* $0{,}030 - 0{,}020 = 0{,}010$ kg cho mỗi lần dùng.

*Chỗ hoà.* $n^* = 0{,}30/0{,}010 = 30$. Vậy câu trả lời thứ ba của phần dự đoán là đúng. Ai quên việc rửa sẽ tìm ra $0{,}30/0{,}030 = 10$, tức là câu trả lời thứ nhất.

*Nhìn lại.* Sau 30 lần dùng, cả hai cùng ở mức 0,90 kg. Sau 300 lần dùng, cốc sứ ở mức 6,3 kg còn cốc giấy ở mức 9,0 kg. Như vậy là ít hơn 30 phần trăm chứ không phải ít hơn 99 phần trăm, vì đến lúc ấy gần như tất cả là việc rửa.
:::

Một lần rửa có thể tính nhiều đến thế không? Bốn nhà nghiên cứu ở Hàn Quốc đưa ra 30,9 oát giờ và 0,35 L nước cho một chiếc cốc trong máy rửa [@lee2025cups]. Với điện của Vương quốc Anh thì đó là 5,5 g CO₂e [@ukfactors2025]. Ở Puerto Rico, nơi một kilôoát giờ tính 0,70 kg, đó là 22 g [@egrid2023]. Vậy 20 g của chúng tôi thuộc về một lưới điện đốt nhiều dầu và than. Với 5,5 g thì chính chiếc cốc sứ ấy hoà sau 13 lần dùng.

## Chỗ hoà chạy mất {#sec:fpr-runs-away}

::: figure fig:fpr-when {fig=t3-11-fpr-when-they-tie interactive=fpr-when-they-tie width=1}
Hai đường thẳng và chỗ chúng cắt nhau. Hai con trượt thay đổi việc làm ra chiếc cốc bền và việc rửa nó. Cốc giấy đứng yên ở 0,030 kg.
:::

Hãy nhìn việc rửa chứ đừng nhìn việc làm ra. Nếu việc làm ra lớn gấp đôi thì chỗ hoà đến sau số lần dùng gấp đôi. Thế là công bằng và dễ thấy trước. Nhưng nếu việc rửa tăng từ 0,020 lên 0,028 kg thì chỗ hoà dời từ 30 lên 150 lần dùng. Ở 0,029 nó nằm ở 300. Ở 0,030 nó không tồn tại.

::: figure fig:fpr-runs {fig=t3-11-tie-runs-away width=1}
Số lần dùng hoà vốn theo việc rửa. Ở bên trái nó hầu như không nhúc nhích. Gần mức của cốc giấy, nó leo lên mãi không dừng.
:::

Lí do nằm ở mẫu số. Một thay đổi nhỏ $\Delta I_\mathrm{w}$ của việc rửa làm chỗ hoà dời đi

$$\frac{\Delta n^*}{n^*} \approx \frac{\Delta I_\mathrm{w}}{I_1 - I_\mathrm{w}} .$$ {#eq:fpr-runs}

Bạn so sánh sự thay đổi với *hiệu* của hai con số, và hiệu này có thể bé xíu. Khi khoản trả mỗi lần chỉ bằng một phần mười của việc rửa thì con số cho việc rửa sai một phần trăm làm chỗ hoà sai mười phần trăm. Vậy một số lần dùng in ra mà không có việc rửa đứng bên cạnh thì chẳng đáng giá bao nhiêu.

## Một báo cáo, bốn con số {#sec:fpr-four}

Giờ hãy quay lại với Mai và Nam. Chiếc túi vải bông có món nợ của nó, 271,5 kg CO₂e cho đống túi của một tháng. Báo cáo không tính gì cho việc dùng nó, nên $I_\mathrm{w} = 0$. Các tác giả đặt bốn câu hỏi, và thứ thay đổi từ câu này sang câu kia là đời của chiếc túi *mỏng* [@ukbags2011].

::: example ex:fpr-one-report-four-numbers (131, 173, 327 và 393)
Một tháng túi mỏng tính 2,08 kg CO₂e. Nếu cứ 100 chiếc có 40,3 chiếc làm việc thêm một lần nữa, làm túi lót thùng rác, thì cả tháng tính 1,578 kg, vì ngần ấy túi lót không phải làm ra. Hãy tìm bốn con số.

1. *Mỗi chiếc túi mỏng vào thùng rác sau một chuyến.* $271{,}5/2{,}08 = 130{,}5$, vậy 131 lần dùng.
2. *Cứ 100 chiếc thì 40,3 chiếc lót thùng rác.* $271{,}5/1{,}578 = 172{,}1$, vậy 173 lần dùng.
3. *Chiếc túi nào cũng lót thùng rác.* 40,3 phần trăm bớt được $2{,}08 - 1{,}578 = 0{,}502$ kg. Tất cả thì bớt được $0{,}502/0{,}403 = 1{,}25$ kg, và còn lại 0,83 kg. Vậy $271{,}5/0{,}834 = 325{,}4$, tức 326 lần dùng.
4. *Mỗi chiếc túi mỏng đi ba chuyến.* $2{,}08/3 = 0{,}693$ kg, và $271{,}5/0{,}693 = 391{,}6$, vậy 392 lần dùng.

*Nhìn lại.* Báo cáo in 327 và 393 cho hai con số cuối, vì dọc đường nó được tính với các số đã làm tròn. Hơn kém một lần dùng ở đây không là gì cả. Bước từ 131 lên 393 là gấp ba lần, mà không một gam vải bông nào thay đổi.
:::

::: figure fig:fpr-four {fig=t3-11-one-report-four-numbers width=1}
Bốn câu hỏi và bốn câu trả lời đúng. Số năm tính cho mỗi tuần một chuyến.
:::

Vậy bốn con số không cãi nhau. Mỗi con số trả lời câu hỏi của riêng nó. Số 131 dành cho Nam nếu về đến nhà là anh bỏ túi đi. Số 327 dành cho một căn bếp mà chiếc túi nào cũng kết thúc trong thùng rác với vỏ khoai tây ở trong.

::: figure fig:fpr-liner {fig=t3-11-second-life-as-a-liner width=1}
Đời thứ hai. Chiếc túi mỏng thế chỗ cho một chiếc túi lót mà lẽ ra người ta phải mua.
:::

Đời thứ hai đáng giá đến thế vì nó thay cho một thứ gì đó. Một chiếc túi lót trong báo cáo nặng 9,3 g, hơn chiếc túi mỏng một chút. Nếu vốn chẳng ai định mua túi lót thì chẳng bớt được gì.

## Chỗ hoà phải nằm gọn trong một đời {#sec:fpr-fits}

Hoà sau 173 lần dùng thì chưa nói gì về chiếc túi của bạn. Con số ấy có ích khi bạn hỏi 173 lần dùng kéo dài bao lâu. Với mỗi tuần một chuyến, đó là 3,3 năm, còn 393 lần là 7,6 năm. Một trong các chuyên gia kiểm tra bản báo cáo đã viết rằng 173 lần có vẻ là nhiều tham vọng.

Bức tranh còn thiếu hai con số nữa. Con số thứ nhất là cái máy giặt của bạn. Giả sử chiếc túi vải bông được giặt sau *mỗi* chuyến, với 0,12 kWh cho mỗi kilôgam, như ở Chương 10. Đó là 3,9 g CO₂e cho mỗi chuyến. Những chiếc túi mỏng chở phần đồ của một chiếc túi vải bông tính 45,6 g. Chỗ hoà dời từ 131 lên 143 lần dùng. Nếu lần nào chiếc túi cũng còn vào máy sấy thì nó dời lên 234. Báo cáo không nói gì về việc giặt.

Con số thứ hai là số cột. Báo cáo tính chín loại tác hại. Ngay cả sau 173 lần dùng, chiếc túi vải bông vẫn có con số lớn hơn ở bảy trong chín cột. Hoà về khí hậu không phải là hoà về mọi thứ.

Vậy Mai nên dùng chiếc túi nào? Chiếc mà bạn ấy đang có. Phần làm ra nó thì đã tốn rồi, dù Mai làm gì đi nữa. Một chiếc túi treo sẵn ở cửa không tính thêm gì cho chuyến đi tới, còn một chiếc túi mới, loại nào cũng vậy, thì có. Các tác giả cũng nói như thế bằng lời của họ: hãy dùng lại chiếc túi, dù là loại nào, càng nhiều lần càng tốt.

::: figure fig:fpr-check-tie {fig=t3-11-check-does-it-tie width=1}
Ba cặp đường thẳng. Ở cặp nào thì thứ bền đuổi kịp?
:::

::: check chk:fpr-tie (Tự kiểm tra)
1. Ở cặp nào của @fig:fpr-check-tie hai đường cắt nhau, và sau bao nhiêu lần dùng? Bạn biết gì về $I_1$ và $I_\mathrm{w}$ ở hai cặp còn lại?
2. Một cái chai thép tính 2,4 kg. Một cái chai dùng một lần tính 0,080 kg, và một lần tráng bằng nước lạnh gần như không tính gì. Sau bao nhiêu lần dùng thì hai bên hoà nhau? Bao nhiêu lần nếu tráng bằng nước nóng và mỗi lần tính 0,050 kg?
3. Một chiếc túi vải hoà sau 131 lần dùng. Chủ của nó làm mất nó sau 50 lần. Câu ghi trên túi lẽ ra phải nói gì?
:::
