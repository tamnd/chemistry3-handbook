---
title: Cái gì đã đi qua được
source: content/A1-quantitative-analysis/02-from-the-sample-to-the-clear-solution/04-what-came-through.md
source_hash: 9e32581f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã sấy, mở, lọc và rửa. Thiết bị hiện ra một con số. Nhưng bao nhiêu chất phân tích đã đến được thiết bị? Bạn không nhìn thấy cái đang thiếu. Bạn cần một nhân chứng đã đi cùng con đường ấy.

## Một chuỗi những mất mát nhỏ {#sec:sep-chain}

Chẳng ai làm mất nửa mẫu. Người ta mất 2 phần trăm ở đây, 5 phần trăm ở kia, và lần nào cũng nghĩ là không sao. @fig:sep-chain đi theo một trăm hạt qua bốn bước, mỗi bước cho 95 trong một trăm hạt đi qua.

::: figure fig:sep-chain {fig=a1-02-chain-of-shares width=1}
Một trăm hạt lên đường, và khoảng 81 hạt đến nơi. Riêng từng bước thì không bước nào trông tệ. Các ô gạch chéo là những hạt đã ở lại trong mỗi bước.
:::

::: example ex:sep-chain-of-steps (Bốn bước, hay năm bước)
Một phương pháp có bốn bước, mỗi bước cho 95 phần trăm đi qua. Một phương pháp khác có năm bước, mỗi bước 98 phần trăm. Bao nhiêu đến được nơi?

Tỉ lệ của tỉ lệ thì nhân với nhau:
$$ \qty{0.95}{}^4 = \qty{0.815}{}, \qquad \qty{0.98}{}^5 = \qty{0.904}{} . $$
Vậy với phương pháp thứ nhất, 81,5 phần trăm đến nơi, và với phương pháp thứ hai là 90,4 phần trăm.
:::

Phương pháp thứ hai có thêm một bước mà vẫn mang về được nhiều hơn. Và hãy để ý hướng. Độ phân tán đi lên và đi xuống, nên nó nhỏ lại khi bạn lấy trung bình. Mất mát thì chỉ đi xuống. Lặp lại phương pháp thứ nhất mười lần thật cẩn thận, bạn được một trung bình rất ổn định, thấp hơn thật gần một phần năm.

@fig:sep-loss-builder để một bước tệ đi trong khi các bước khác giữ nguyên.

::: figure fig:sep-loss-builder {fig=a1-02-loss-builder interactive=loss-builder width=1}
Ba phương pháp, mỗi phương pháp bốn bước. Các thanh cho thấy còn lại bao nhiêu sau mỗi bước. Chỉ một bước tồi là đủ, và sau nó không bước tốt nào mang được gì trở lại. Ở bản web bạn tự đặt được từng bước.
:::

## Một lượng đã biết đi cùng {#sec:sep-recovery}

Bạn đã biết nhân chứng này từ Tập F3: một lượng thêm đã biết (@sec:tru-known-addition). Ở đó nó là phép thử cho việc đo. Ở đây nó đi cả con đường. Nhà hoá học cân hai phần bằng nhau của mẫu. Một phần được thêm một lượng đã biết của chất phân tích, *trước bước đầu tiên*. Từ đó trở đi, hai phần được xử lí như nhau (@fig:sep-twin).

::: figure fig:sep-twin {fig=a1-02-known-addition-twin width=1}
Hai phần mẫu bằng nhau trên cùng một con đường. Một phần nhận lượng thêm đã biết ngay từ đầu. Chỗ khác nhau ở cuối đường chỉ có thể do lượng thêm ấy.
:::

::: definition def:sep-recovery (Độ thu hồi) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ thu hồi** $R$ của một phương pháp là tỉ lệ tìm lại được ở cuối đường của một lượng chất phân tích đã biết, khi lượng ấy đã đi qua mọi bước:
$$ R = \frac{\text{tìm được khi có thêm} - \text{tìm được khi không thêm}}{\text{lượng đã thêm}} \times 100\,\%. $$ {#eq:sep-recovery}
:::

Ở @eq:qst-relative, chữ $R$ là một độ phân tán tương đối. Từ đây trở đi nó là độ thu hồi.

::: example ex:sep-spike (Bao nhiêu của lượng thêm trở về?)
Một phần mẫu cho 4,10 mg. Một phần bằng như thế, có thêm 5,00 mg, cho 8,60 mg. (Các con số do chúng tôi đặt ra.) Độ thu hồi là bao nhiêu, và trong phần mẫu có bao nhiêu?

Lượng thêm đã làm kết quả tăng $8{,}60 - 4{,}10 = \qty{4.50}{mg}$, vậy
$$ R = \frac{\qty{4.50}{}}{\qty{5.00}{}} = 90\,\%. $$
Nếu chất phân tích của chính mẫu cũng bị mất theo cách ấy thì 4,10 mg là 90 phần trăm của lượng đã có, và phần mẫu chứa
$$ \frac{\qty{4.10}{mg}}{\qty{0.90}{}} = \qty{4.56}{mg}. $$
:::

Một lần thêm cho một con số, và một con số thì không có độ phân tán nào để bạn nhìn thấy. Thêm nhiều lượng khác nhau thì bạn được một đường thẳng (@fig:sep-recovery-line). *Độ dốc* của nó là độ thu hồi, vì nó cho biết thấy lại được bao nhiêu của mỗi miligam thêm vào. Độ cao của nó ở chỗ số không là lượng tìm được trong mẫu, trước mọi hiệu chỉnh.

::: figure fig:sep-recovery-line {fig=a1-02-recovery-on-a-line width=1}
Lượng tìm được theo lượng thêm vào, với các con số do chúng tôi đặt ra. Vạch đứt là một phương pháp không mất gì. Đường thật tăng 0,90 cho mỗi miligam và bắt đầu ở 4,10 mg.
:::

Trong tập này còn có một kiểu thêm thứ hai. Ở Chương 11, lượng đã biết đi vào dung dịch *đã làm xong*, và nó chữa cho một thiết bị bị nền mẫu quấy rầy. Nó không nói gì về những mất mát, vì khi chúng xảy ra thì nó chưa có mặt.

## Nhân chứng cũng có thể sai {#sec:sep-witness}

Ở @ex:sep-spike có một chữ "nếu". Đó là chỗ yếu nhất của cả ý tưởng. Sắt thêm vào đến dưới dạng dung dịch. Nó là những giọt ở bên ngoài chiếc lá. Sắt của chính chiếc lá thì nằm bên trong, trong các phân tử, sau những bức vách (@fig:sep-added).

::: figure fig:sep-added {fig=a1-02-added-is-not-grown width=1}
Chất phân tích thêm vào nằm trên hạt, còn chất vốn có thì nằm bên trong. Một lần rửa ngắn lấy thứ thứ nhất và để lại thứ thứ hai. Độ thu hồi nói 100 phần trăm, mà phần lớn mẫu vẫn còn trên giấy lọc.
:::

Vậy độ thu hồi của một lượng thêm là phép thử một chiều. *Nếu nó xấu thì phương pháp xấu. Nếu nó tốt thì phương pháp có thể tốt.* Bản hướng dẫn của châu Âu về thuốc trừ sâu trong thực phẩm nói cùng điều ấy bằng lời của nghề này: dư lượng mà cây đã nhận ở ngoài đồng có thể khó ra hơn dư lượng được thêm vào mẫu [@sante2021]. Nhân chứng tốt hơn là một mẫu thật có hàm lượng đã biết, tức là một mẫu chuẩn (@def:man-reference-material). Khi đó chất phân tích nằm đúng chỗ mà thiên nhiên đã đặt nó. Phòng thí nghiệm với thức ăn cho mèo (@sec:sep-cat-food) có thể biết được chính theo cách này.

## Một cái bình không đi cùng {#sec:sep-blank}

Mất mát mới là nửa câu chuyện. Nửa kia tự đi vào. Sắt có trong bụi, trong acid, trong thép của máy nghiền và trên ngón tay bạn. Nhân chứng cho điều này là mẫu trắng, và nó phải đi *cả* con đường: một cái bình không cũng nhận cùng acid ấy, cùng nước ấy, cùng loại giấy lọc ấy, cùng số giờ trong cùng cái tủ sấy ấy (@fig:sep-blank-walks).

::: figure fig:sep-blank-walks {fig=a1-02-blank-walks-along width=1}
Một cái bình không đi qua từng bước và gom lấy lượng sắt của riêng nó, với các con số do chúng tôi đặt ra. Mẫu trắng nào chỉ bắt đầu ở thiết bị thì chỉ thấy 0,1 µg cuối cùng trong số 1,6 µg.
:::

::: example ex:sep-blank (Trừ đi phần đã đi vào)
Một phần 0,50 g của một thứ bột cho 12,4 µg sắt. Mẫu trắng của tất cả các bước cho 1,6 µg. (Các con số do chúng tôi đặt ra.) Hàm lượng là bao nhiêu?

$$ \frac{\qty{12.4}{µg} - \qty{1.6}{µg}}{\qty{0.50}{g}} = \qty{21.6}{µg/g}. $$
Không có mẫu trắng thì kết quả là 24,8 µg/g, thừa 15 phần trăm.
:::

Cái nào trước, mẫu trắng hay độ thu hồi? Hãy nghĩ xem hai thứ ấy nghĩa là gì. Lượng tìm được là phần của mẫu đã đi qua, cộng với phần đã đi vào. Vậy trước hết trừ phần đã đi vào, rồi chia cho tỉ lệ đã đi qua:
$$ \text{hàm lượng} = \frac{\text{tìm được} - \text{mẫu trắng}}{R \times \text{khối lượng phần mẫu}} . $$ {#eq:sep-correct}
Ở @eq:sep-recovery thì không phải nghĩ đến mẫu trắng. Nó có trong cả hai phần, và mất đi trong hiệu.

## Hiệu chỉnh có thật thà không? {#sec:sep-honest}

Kết quả là 4,10, mà bản báo cáo ghi 4,56. Đó là khoa học hay là tô vẽ?

Còn tuỳ ba điều. Độ thu hồi có thật sự *được biết* không, từ nhiều lần thêm hay chỉ từ một? Nó có *ổn định* không, thứ Hai cũng gần như thứ Sáu, trong rau cũng gần như trong phô mai? Và người đọc có *nhìn thấy* nó không? Một kết quả đã hiệu chỉnh, kèm dòng chữ "đã hiệu chỉnh theo độ thu hồi 90 phần trăm", nói được nhiều hơn một kết quả chưa hiệu chỉnh, vì người đọc nào cũng tính ngược lại được. Một kết quả đã hiệu chỉnh mà không có dòng chữ ấy là một lời nói dối nhỏ.

Độ thu hồi được phép thấp đến đâu? Không con số nào đúng cho mọi trường hợp, vì điều đó tuỳ vào việc người ta sẽ quyết định gì. Với lượng vết thuốc trừ sâu trong thực phẩm, ở Liên minh châu Âu một phương pháp được phép dùng khi độ thu hồi trung bình của nó nằm giữa 70 và 120 phần trăm, và kết quả không phải hiệu chỉnh khi độ chệch dưới 20 phần trăm và độ không đảm bảo đo vẫn trong mức 50 phần trăm mà bản hướng dẫn cho phép [@sante2021]. Nghe thì rộng rãi. Nhưng câu hỏi ở đó là người nông dân có ở thấp hơn giới hạn rất nhiều hay không. Với một viên thuốc, 80 phần trăm sẽ là tai hoạ: một viên tốt bị vứt đi, hoặc một viên xấu được đem bán.

Còn độ thu hồi *trên* 100 phần trăm? Có thứ gì đã đi vào, hoặc có thứ khác trả lời. Phương pháp không trở nên tốt hơn mức hoàn hảo. Nhưng phân tán vài phần trăm quanh 100 là bình thường, vậy đừng đi tìm con ma đứng sau số 101.

::: check chk:sep-correct-it
1. @fig:sep-check-correct có hai phần mẫu và một mẫu trắng. Hãy tìm độ thu hồi, và điều mà bản báo cáo nên ghi cho phần mẫu.
2. Trong cả hai phần đều có mẫu trắng 0,6 µg như nhau. Nếu bạn quên nó thì độ thu hồi có thay đổi không? Còn hàm lượng?
3. Một phương pháp cho 99 phần trăm với sắt được thêm vào bột mì. Bạn biết gì về lượng sắt đã lớn lên cùng hạt lúa mì?
:::

::: figure fig:sep-check-correct {fig=a1-02-check-correct-it width=1}
Cho phần tự kiểm tra. Ba thanh từ một buổi chiều. Các con số do chúng tôi đặt ra.
:::
