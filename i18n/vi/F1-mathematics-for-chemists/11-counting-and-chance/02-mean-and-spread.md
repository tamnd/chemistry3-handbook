---
title: Trung bình và độ phân tán
source: content/F1-mathematics-for-chemists/11-counting-and-chance/02-mean-and-spread.md
source_hash: e18bafd6
translator: agent:vi-2026-12
reviewed_by: ""
---

Manchester, năm 1910. Một người ngồi trong bóng tối sau một kính hiển vi và nhìn vào một màn nhỏ. Thỉnh thoảng một điểm trên màn loé sáng. Mỗi chớp sáng là một hạt alpha từ một nguồn polonium, như bạn đã thấy trong @sec:the-small-heavy-centre. Cứ mỗi chớp sáng, người ấy lấy tay đóng một mạch điện, và nó để lại một dấu trên một băng giấy đang chạy. Sau đó băng giấy được cắt thành những đoạn 7,5 giây, và người ta đếm các dấu. @fig:cha-flashes cho thấy ba phút đầu của một ví dụ trong bài báo [@rutherford1910, p. 700].

::: figure fig:cha-flashes {fig=f1-11-flashes width=1}
Các chớp sáng trong 24 khoảng 7,5 s, mỗi hàng là một phút. Các chấm chỉ xếp chồng lên nhau: bài báo không in một chớp sáng đến vào lúc nào *trong* khoảng của nó.
:::

Bảy chớp sáng, rồi ít lâu sau chẳng có chớp nào. Nguồn có trục trặc không? Người kia có ngủ gật không? Hay một nguồn tốt vốn trông như thế?

Ernest Rutherford và Hans Geiger muốn biết điều đó. Nếu mỗi nguyên tử tự nó phân rã, thì ngẫu nhiên phải cai quản các số đếm, và khi ấy các số đếm phải tuân theo định luật của ngẫu nhiên. Để làm việc này ta cần hai con số. Một số nói các số đếm nằm ở đâu, số kia nói chúng lệch bao xa.

## Từ 100 đồng xu thì được bao nhiêu? {#sec:cha-hundred-coins}

Hãy lấy tờ giấy ghi dự đoán của bạn ra. Bạn tung 100 đồng xu mười lần, và bạn đã viết ra bao nhiêu lần sẽ thấy đúng 50 mặt ngửa.

Một đồng xu là một chỗ có hai kết quả, như một nguyên tử bromine. Vậy số mặt ngửa theo phân bố nhị thức với $N = 100$ và $p = \tfrac12$. @eq:cha-binomial cho $P(50) = 0{,}080$, tức là cột đỏ trong @fig:cha-hundred-coins. Đó là 0,8 trong mười lần tung. Con số của bạn có lớn hơn không? Cứ 100 loạt mười lần như thế thì 44 loạt không có lấy một lần ra 50.

::: figure fig:cha-hundred-coins {fig=f1-11-hundred-coins width=0.9}
Xác suất cho số mặt ngửa của 100 đồng xu. Số dễ gặp nhất, 50, đến trong 8 phần trăm số lần tung. Các cột sẫm từ 45 đến 55 cộng lại có 73 phần trăm.
:::

Dù vậy, 50 không phải là câu trả lời dở cho câu hỏi "bao nhiêu?". Nó nằm ở giữa, và không lần nào lệch xa khỏi nó. Không ai thấy 20 mặt ngửa. Trong 96,5 phần trăm số lần tung, con số nằm từ 40 đến 60. Vậy câu trả lời thành thật có hai phần: *khoảng 50, xê dịch chừng 5*.

Phần thứ nhất thì dễ. Nếu một phần $p$ của tất cả các chỗ có tính chất ấy, thì trung bình $N$ chỗ có

$$ \bar k = N\,p. $$ {#eq:cha-mean}

Đó là [trung bình]{.idx} của số đếm. Nó không cần phải là số nguyên. Bốn nguyên tử bromine trung bình có $4 \times 0{,}4935 = 1{,}97$ nguyên tử nặng, và không phân tử nào có 1,97.

Phần thứ hai tốn công hơn.

## Trước hết là một chỗ {#sec:cha-one-place}

Từ @def:sca-standard-deviation bạn đã biết cách đo một độ phân tán. Lấy khoảng cách từ mỗi kết quả đến trung bình, bình phương nó, lấy trung bình của các bình phương, rồi lấy căn. Ở đó danh sách kết quả là một mẫu, và dọc đường ta mất đi một lần đọc. Ở đây ta biết mọi xác suất, nên không mất gì. Ta viết $\sigma$ cho độ phân tán này, còn $s$ vẫn dành cho một mẫu.

::: derivation der:cha-spread (Độ phân tán của một số đếm)
Bắt đầu với một chỗ duy nhất, như trong @fig:cha-one-place. Số đếm của nó là 1 với xác suất $p$, và là 0 với xác suất $1-p$. Trung bình là $p$.

1. Số đếm 1 cao hơn trung bình $1-p$, và số đếm 0 thấp hơn trung bình $p$.
2. Bình phương cả hai, và cho mỗi bình phương trọng số bằng xác suất của nó:
$$ \sigma_1^2 = p\,(1-p)^2 + (1-p)\,p^2 = p\,(1-p)\,\bigl[(1-p) + p\bigr] = p\,(1-p). $$
3. Bây giờ lấy $N$ chỗ. Số đếm là tổng của $N$ số đếm đơn lẻ, và không số nào biết gì về các số khác. Khi đó bình phương của các độ phân tán cộng với nhau, như bạn đã thấy trong @der:sca-sum:
$$ \sigma^2 = N\,p\,(1-p). $$

*Thử với hai đồng xu.* Số mặt ngửa là 0, 1 và 2 với các xác suất ¼, ½ và ¼. Bình phương của các khoảng cách đến 1 là 1, 0 và 1. Trung bình của chúng là ½, và công thức cho $2 \times \tfrac12 \times \tfrac12 = \tfrac12$.
:::

$$ \sigma = \sqrt{N\,p\,(1-p)} $$ {#eq:cha-spread}

::: figure fig:cha-one-place {fig=f1-11-one-place width=1}
Một chỗ duy nhất. (a) Bốn lần thì ba lần số đếm là 0 và một lần là 1, nên trung bình là ¼. Hai diện tích bằng nhau, và chính vì thế nó là trung bình. (b) Bình phương của độ phân tán lớn nhất với một đồng xu cân đối. Nếu kết quả là chắc chắn thì không có độ phân tán.
:::

::: example ex:cha-coins (Hai mươi đồng xu)
Bạn tung 20 đồng xu. Trung bình là 10, và
$$ \sigma = \sqrt{20 \times \tfrac12 \times \tfrac12} = \sqrt5 = \qty{2.2}{}. $$
Vậy số mặt ngửa sẽ vào khoảng 10, xê dịch chừng 2. Hãy cộng các cột của @eq:cha-binomial để xem câu ấy đáng tin đến đâu. Trong 73,7 phần trăm số lần tung có từ 8 đến 12 mặt ngửa. Trong 4,1 phần trăm có từ năm trở xuống hoặc từ mười lăm trở lên.

@fig:cha-twenty-coins so các cột với 100 lần tung do một máy tính mô phỏng. Chúng không khớp nhau ở từng cột. Mà vì sao phải khớp? Mỗi cột cũng là một số đếm, và nó có độ phân tán của riêng nó.
:::

::: figure fig:cha-twenty-coins {fig=f1-11-twenty-coins width=1}
Hai mươi đồng xu. Các cột: xác suất chính xác, đổi ra số lần tung dự tính trong 100 lần. Các chấm: số mặt ngửa trong 100 lần tung, mô phỏng với số khởi đầu 7. Dải tô màu rộng một $\sigma$ về mỗi phía của trung bình.
:::

Với 100 đồng xu, $\sigma$ là 5. Hãy nhìn điều đã xảy ra giữa 20 và 100 đồng xu. Số đồng xu tăng gấp năm, còn độ phân tán chỉ tăng $\sqrt5$ lần. Mục tiếp theo sống nhờ điều này.

## Chuyện hiếm ở nhiều chỗ {#sec:cha-rare}

Một nguồn polonium có nhiều triệu nguyên tử, và trong 7,5 giây chừng bốn nguyên tử trong số đó gửi một hạt đến màn. Ở đây $N$ khổng lồ và $p$ bé tí. Bạn chẳng biết rõ số nào cả. Có cần biết không?

Nếu $p$ nhỏ, $1-p$ gần bằng 1. Khi đó @eq:cha-spread trở thành

$$ \sigma = \sqrt{N\,p} = \sqrt{\bar k}. $$ {#eq:cha-root}

*Độ phân tán của số đếm các chuyện hiếm là căn của số đếm.* Bạn không cần biết có bao nhiêu nguyên tử. @fig:cha-small-chance cho thấy điều đó. Khi trung bình giữ nguyên ở 4 và số chỗ tăng lên nhiều, các cột đi đến một hình dạng cố định.

::: figure fig:cha-small-chance {fig=f1-11-small-chance width=1}
Ba cách để có trung bình 4. Tám đồng xu không thể cho nhiều hơn 8. Với 40 chỗ, các cột đã gần với các cột cho vô số chỗ.
:::

Hình dạng cuối cùng ấy là gì? Nó suy ra từ một ý: so mỗi cột với cột bên trái nó.

::: derivation der:cha-rare (Định luật cho các chuyện hiếm)
Chia $P(k)$ của @eq:cha-binomial cho $P(k-1)$. Gần như mọi thừa số giản ước:
$$ \frac{P(k)}{P(k-1)} = \frac{N-k+1}{k}\,\frac{p}{1-p}. $$
Cho $N$ tăng lên và $p$ nhỏ đi, sao cho $Np = \bar k$ giữ nguyên. Khi đó $N-k+1$ coi như bằng $N$, và $1-p$ coi như bằng 1. Tỉ số trở thành
$$ \frac{P(k)}{P(k-1)} = \frac{\bar k}{k}. $$
Vậy từ một con số duy nhất $\bar k$, bạn viết ra được mọi cột, nếu có cột đầu tiên. Cột ấy là $P(0) = (1-p)^N$. Với $p$ nhỏ, $1-p$ là $\mathrm{e}^{-p}$ theo @eq:lgs-small-x, nên $P(0) = \mathrm{e}^{-pN} = \mathrm{e}^{-\bar k}$. Lần lượt đi tiếp,
$$ P(k) = \frac{\bar k^{\,k}}{k!}\,\mathrm{e}^{-\bar k}. $$ {#eq:cha-poisson}
:::

::: lean der:cha-spread
**Một máy tính đã kiểm tra điều này.** Lean đã cộng trên mọi số đếm từ 0 đến $N$, mỗi số với xác suất của nó lấy từ @eq:cha-binomial. Nó đã kiểm tra rằng trung bình là $Np$ và trung bình của bình phương các khoảng cách là $Np(1-p)$, với mọi số chỗ và mọi xác suất. Cho @der:cha-rare, nó để $N$ tăng và $p$ giảm sao cho $Np$ đi đến một trung bình cố định. Khi đó xác suất của mỗi số đếm đi đến @eq:cha-poisson. Đây là một phát biểu về giới hạn. Nó không nói định luật ngắn gọn ấy tốt đến đâu với một $N$ cho trước.
:::

Đó là [phân bố Poisson]{.idx}. Tỉ số cho bạn biết hình dạng của nó mà không phải tính gì. Chừng nào $k$ còn nhỏ hơn trung bình thì mỗi cột cao hơn cột trước. Qua khỏi trung bình thì các cột hạ xuống, và càng lúc càng nhanh.

## Phán quyết về băng giấy {#sec:cha-intervals}

::: experiment xp:cha-rutherford-geiger (2608 khoảng 7,5 giây)
Rutherford và Geiger đếm được 10 097 chớp sáng trong 2608 khoảng, trong năm ngày. Mỗi ngày polonium yếu đi một ít, và họ dịch nó lại gần màn thêm một chút để bù vào. Trung bình là $10\,097/2608 = 3{,}87$ chớp sáng trong mỗi khoảng [@rutherford1910, p. 701]. @fig:cha-flash-counts vẽ lại bảng.

| Số chớp sáng | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | hơn |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Số khoảng, đếm được | 57 | 203 | 383 | 525 | 532 | 408 | 273 | 139 | 45 | 27 | 10 | 6 |
| Số khoảng, @eq:cha-poisson | 54 | 210 | 407 | 525 | 508 | 394 | 254 | 141 | 68 | 29 | 11 | 6 |

Độ phân tán của các số đếm là 1,92. Căn của trung bình là 1,97.
:::

::: figure fig:cha-flash-counts {fig=f1-11-flash-counts width=1}
Mỗi số chớp sáng gặp trong bao nhiêu khoảng. Các cột: Rutherford và Geiger đếm. Các chấm: @eq:cha-poisson với trung bình 3,87, và không đưa vào gì khác.
:::

Một con số đi vào, và mọi chấm của @fig:cha-flash-counts đi ra. Theo dự tính, 48 khoảng thì có một khoảng không có chớp sáng nào, và trong 24 khoảng của @fig:cha-flashes có một. Nguồn vẫn tốt. Mỗi nguyên tử tự nó phân rã, và các nguyên tử khác không hay biết.

Sự khớp nhau có quá thô không? Ở 8 chớp sáng, dự tính là 68 khoảng, mà chỉ tìm thấy 45. Nhưng chính 68 cũng là số đếm của những chuyện hiếm, với độ phân tán $\sqrt{68} = 8$. Lệch đến gần ba độ phân tán thì hiếm. Các tác giả nêu một nguồn sai số chính: có thể bỏ sót một chớp sáng. Các cột khác lệch chừng bằng căn của chính chúng hoặc ít hơn.

::: pitfall pit:cha-root (Căn của cái gì?)
Một máy đếm chỉ 3100 chớp sáng trong 100 phút. Đó là 31 mỗi phút. Vậy độ phân tán có phải là $\sqrt{31} = 5{,}6$ mỗi phút không?

Không. Quy tắc nói về con số mà bạn *đã đếm*, và bạn đã đếm 3100. Căn của nó là 56. Vậy bạn biết con số ấy là $3100 \pm 56$, và tốc độ là $31{,}0 \pm 0{,}6$ mỗi phút. Nếu bạn dừng sau một phút thì 5,6 là đúng. 99 phút còn lại không uổng.

Đừng bao giờ lấy căn của một tốc độ, một phần trăm hay một khối lượng. Trước hết hãy quay về số đếm.
:::

## Tế bào có 29 ion {#sec:cha-cell}

Bây giờ trở lại với con vi khuẩn. Ta nói được gì về một ion mà chưa ai thấy? Ta có thể dựng một mô hình, và nói rõ nó bỏ qua điều gì.

::: model mod:cha-cell (Các ion tự do trong tế bào)
Tế bào đầy những nhóm có thể giữ một ion $\ce{H+}$, trên các protein và trên các phân tử nhỏ. Mỗi nhóm đang giữ một ion thì thỉnh thoảng thả nó ra trong một thời gian ngắn, rồi lại bắt lấy một ion. Ta giả thiết ba điều:

- số nhóm đang giữ ion thì nhiều;
- mỗi nhóm để ion của mình tự do với cùng một xác suất nhỏ $p$;
- không nhóm nào biết gì về các nhóm khác.
:::

::: example ex:cha-bacterium (Con số 29 lệch bao xa?)
Giả sử các nhóm có nồng độ 10 mmol/L giữ một ion. Trong 1,5 fL có $0{,}010\ \mathrm{mol/L} \times 1{,}5\times10^{-15}\ \mathrm{L} \times \const[4]{N_A} = 9\times10^6$ nhóm. Số ion tự do trung bình là 28,6, nên ở bất kì lúc nào cứ 320 000 nhóm thì một nhóm đã thả ion ra. Như thế đủ hiếm để dùng @eq:cha-root:
$$ \sigma = \sqrt{\qty{28.6}{}} = \qty{5.3}{}. $$
Ta có cần đến con số 10 mmol/L không? Không. Với 1 hay 100 mmol/L thì căn vẫn như thế.

Một tấm ảnh của tế bào cho thấy 29 ion, xê dịch chừng 5. Trong 94 phần trăm số ảnh, con số nằm từ 20 đến 40, như @fig:cha-cell-counts cho thấy. @fig:cha-snapshots có sáu tấm.
:::

::: figure fig:cha-cell-counts {fig=f1-11-cell-counts width=1}
Xác suất cho số ion tự do khi trung bình là 28,6. Các cột sẫm từ 20 đến 40 cộng lại có 94 phần trăm. Dù vậy, chính con số 29 chỉ đến trong một trên 14 tấm ảnh.
:::

::: figure fig:cha-snapshots {fig=f1-11-snapshots width=1}
Sáu tấm ảnh của cùng một tế bào, mô phỏng với số khởi đầu 2. Số ion tự do được rút theo @eq:cha-poisson, và chỗ của chúng được chọn ngẫu nhiên.
:::

Câu trả lời thứ hai đúng. Câu thứ ba sai, dù nghe có vẻ từng trải. Tế bào không có ion nào thì $10^{12}$ tấm ảnh chưa gặp được một lần, còn tế bào có vài trăm ion thì không bao giờ.

Còn câu thứ tư, "pH không phải là số ion đếm được"? Trong đó có nhiều điều đúng. Bạn có thể đưa 23 hay 34 ion vào công thức của pH và được 7,59 và 7,42, và @fig:cha-ph-snapshots cho thấy năm mươi con số như thế. Nhưng không chất chỉ thị nào và không enzyme nào chụp ảnh cả. Máy đo đọc nhiều tế bào trong một thời gian dài, và nó thấy trung bình. Vậy pH 7,5 là một phát biểu về *trung bình*, và như thế thì nó có nghĩa rõ ràng trong một tế bào 1,5 fL. Nó nói về lâu về dài một enzyme gặp ion tự do thường đến đâu. Nó không nói lúc này có bao nhiêu ion. @fig:cha-cell-three-views tách riêng hai điều ấy.

::: figure fig:cha-ph-snapshots {fig=f1-11-ph-snapshots width=1}
Năm mươi tấm ảnh nối tiếp nhau, mỗi tấm đổi ra một pH, mô phỏng với số khởi đầu 11. (a) Trong 1,5 fL, trung bình có 29 ion. (b) Trong một thể tích lớn gấp 100 lần, có 2860.
:::

::: figure fig:cha-cell-three-views {fig=f1-11-cell-three-views width=1}
Cùng một pH, ba lần. Nước nuôi cấy có vi khuẩn thì có pH ổn định, vì nó nhiều. Trong một tế bào, các ion tự do đến rồi đi. Các kí hiệu giữ lại trung bình và độ phân tán.
:::

Mô hình tốt đến đâu? Các ion mang điện tích, nên một ion được thả ra làm cho ion kế tiếp dễ hơn hoặc khó hơn một chút. Điều này ta đã bỏ qua. Trong nước nguyên chất, giả thiết thứ ba sai hoàn toàn: một $\ce{H+}$ tự do luôn đi cùng với một $\ce{OH-}$, và số đếm lệch ít hơn, chỉ bằng căn của nó chia cho $\sqrt2$. Và trên hết, chưa ai đếm các ion trong một tế bào. Bản thân định luật thì đã được thử trên những thứ đếm được, như các chớp sáng của polonium, hay các hạt nhỏ trong một giọt nước. Trong @fig:ato-lab-fifty-looks bạn thấy các hạt của Perrin theo đúng định luật này.

::: check chk:mean-and-spread
1. Một nhúm nhỏ có 400 nguyên tử bromine. Theo dự tính có bao nhiêu nguyên tử ⁸¹Br, và con số ấy lệch bao xa?
2. Trong một phút, bạn đếm được 900 giọt mưa trên một cái khay. Bạn biết con số ấy tốt đến đâu? Phải đếm bao lâu để biết tốc độ mưa chính xác đến 1 phần trăm?
3. Một người bạn cho bạn xem mười lần tung 100 đồng xu: 50, 49, 51, 50, 50, 51, 49, 50, 50, 50. Bạn nói gì với bạn ấy?
4. Trên băng giấy có trung bình 31 chớp sáng mỗi phút, có một phút được 42. Đó có phải là lí do để đi tìm chỗ hỏng không?
5. Một tế bào lớn hơn có 4,4 fL và pH 7,0. Nó có bao nhiêu ion tự do, và $\sigma$ là bao nhiêu? So *tỉ lệ* $\sigma/\bar k$ với tỉ lệ của tế bào nhỏ.
:::

Câu cuối có một gợi ý bên trong. Tế bào lớn hơn có nhiều ion hơn, số đếm của nó lệch xa hơn, vậy mà nó lại yên hơn. Nếu cứ thế mà đi tiếp thì một giọt nước phải yên không gì đo nổi. Yên đến đâu, và bắt đầu từ cỡ nào?
